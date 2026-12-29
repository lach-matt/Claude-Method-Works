#!/usr/bin/env python3
"""SEEMSPRINT-920: own sums and counts for the literature page. --selftest, --mutants (each check has a broken copy).
--spectra rebuilds seemsprint_920.npz: the open sky code CAMB 2.0.5 (pip install --no-deps --target ./site camb
packaging)."""
import sys, os, csv, re
from math import sqrt, exp, log, pi
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); NPZ = os.path.join(HERE, 'data', 'seemsprint_920.npz')
MUT = None
def m(tag, good, bad): return bad if MUT == tag else good

GEV = 2.4357e18                                   # Planck mass, 8 pi G = 1/M^2, in GeV
TP, H0S = 5.391247e-44, 68.2e3/3.0856775814913673e22
WG, WB, WC, WNU = 2.473e-5, 0.02237, 0.1177, 0.06/93.14        # weights of light, atoms, dark matter, neutrinos
LIGHT = lambda n: WG*(1 + 7/8*(4/11)**(4/3)*n)
HINT, DH, Z1 = 0.9920, 0.0025, 1090.0

# ---------- the sharing term of hep-th/0611223, eq 4.2, 4.3 (M = 1) ----------
def F_share(b, V, m2):
    return 1.5*(2 + m2/V)*log(b*b/V) - 0.5*(1 + m2/b**2)*exp(-min(3*b*b/V, 700))
def f_over_V(b, V, m2): return V/18*F_share(b, V, m2)*m('q1', 1, -1)
def star(phi, V0=2.25e-10):                       # Starobinsky's hill and its bend
    e = exp(-sqrt(2/3)*phi); return V0*(1-e)**2, abs(4/3*V0*e*(2*e-1))
def h_red(): return H0S*TP*sqrt(8*pi)            # H0 in units of the reduced Planck mass

def q1():                                         # while the sky first grew: a lack, 0.2 to 0.6 of the push
    b = 1.5e7/GEV; r = [f_over_V(b, *star(p)) for p in (5.4, 6.2)]
    return -0.65 < r[0] < -0.5 and -0.35 < r[1] < -0.25, r
def q2():                                         # by the same law today and at first light: plus, and nothing
    b = 1.5e7/GEV; h2 = h_red()**2
    now, then = 3*h2, 3*h2*(0.31*Z1**3 + 9.1e-5*Z1**4)
    a, c = [f_over_V(b, m('q2', v, 1e-9), 0.0) for v in (now, then)]
    turn = sqrt(b)*GEV                            # push^(1/4) at which the sign turns, in GeV
    return 0 < a < 1e-117 and 0 < c < 1e-107 and 3e12 < turn < 1e13, (a, c, turn)
def q3():                                         # interacting universes: size^-6, capped by helium at 5 in 100 of light
    zb = 1.16e10/2.7255; w = LIGHT(3.044)
    late = 0.05*(w*zb**4)*(Z1/zb)**m('q3', 6, 4)/((WB+WC+WNU)*Z1**3 + w*Z1**4)
    return 1e-16 < late < 1e-14, late
def q4():                                         # quantum push of one sky, Q/a^4 = c/(16 a^6), a sky of our width
    l10 = np.log10(H0S*TP)*(m('q4', 6, 2) - 2) - np.log10(16)
    return -247 < l10 < -243, l10
def baby(gsign=1.0, om=0.31):
    """2308.10924, 2605.15045: f(p) = 3/4 (-p-al) sqrt((p-al)^2 + 2g/al), no constant: al^3 = g; 3H^2 = f'^2/3."""
    al = 1.0; f = lambda x: 0.75*(x-al)*sqrt((x+al)**2 + 2*al*al)          # x = -p > al
    df = lambda x: 0.75*(sqrt((x+al)**2+2*al*al) + (x-al)*(x+al)/sqrt((x+al)**2+2*al*al))
    share = lambda x: 1 - 3*f(x)/df(x)**2          # part of the sky's pace that isn't matter's
    lo, hi = 1.0+1e-9, 50.0
    for _ in range(200):
        x = (lo+hi)/2
        lo, hi = (x, hi) if share(x) > 1-om else (lo, x)
    f0 = f(x); lo, hi = 1.0, 1e8
    t = f0*(1+Z1)**3
    for _ in range(300):
        y = (lo+hi)/2; lo, hi = (y, hi) if f(y) < t else (lo, y)
    # exact small part, free of rounding: df^2/3 - f = al^3 * series; take it by high precision
    import mpmath as mp
    mp.mp.dps = 60; Y = mp.mpf(y); A = mp.mpf(1)
    ff = lambda q: mp.mpf(3)/4*(q-A)*mp.sqrt((q+A)**2+2*A*A)
    d = mp.diff(ff, Y); part = d*d/3 - ff(Y)
    return float(share(x)), float(part/ff(Y)), y
def q5():
    now, then, y = baby(); then *= m('q5', 1, -1)
    fade = then/((1-0.31)/0.31)
    return abs(now-0.69) < 1e-6 and 0 < then < 1e-12, (now, then, log(fade)/log(1+Z1))
def q6():                                         # gravity's own unrest: then and now
    infl = 1.6e-10*m('q6', 3.1, 3.1e6); now = (H0S*TP)**2
    return 4e-10 < infl < 6e-10 and 1e-122 < now < 2e-122, (infl, now)
def q7():                                         # mean pace at one clock reading: 1 - 15/4 (1+w) <dC^2>
    need = sqrt((1-sqrt(HINT))/(15/4*m('q7', 1, 100))); light = sqrt((1-sqrt(HINT))/5)
    have = 1e-5
    return abs(need-0.0327) < 3e-4 and 0.027 < light < 0.029 and 3e3 < need/have < 3.5e3, (need, light, need/have,
        15/4*have**2)
def q8():                                         # too little early light, as part of all weight at first light
    r = lambda n: LIGHT(n)*Z1**4 + (WB+WC+WNU)*Z1**3
    d = r(m('q8', 2.82, 3.5))/r(3.044) - 1
    return -0.0085 < d < -0.0065, d

# ---------- own fit, straight-line answer: what is a left-out thing read as? ----------
P = ['ob', 'oc', 'H0', 'lA', 'ns', 'tau', 'Og']
BASE = dict(ob=WB, oc=WC, H0=68.2, lA=log(21.), ns=0.970, tau=0.060); LM = 3000
ZB = [.51, .706, .934, 1.321, 1.484, 2.33]        # READ, 2503.14738, table IV
BAO = [(13.588, .167, 21.863, .425, -.459), (17.351, .177, 19.455, .330, -.404), (21.576, .152, 17.641, .193, -.416),
       (27.601, .318, 14.176, .221, -.434), (30.512, .760, 12.817, .516, -.5), (38.988, .531, 8.632, .101, -.431)]
def spectra():
    sys.path.insert(0, os.path.join(HERE, 'site')); import camb
    uk = (2.7255e6)**2
    def run(ob, oc, H0, lA, ns, tau, Og=0., nnu=3.044, omk=0., mnu=0.06, Al=1., A=0., kc=0.002):
        p = camb.CAMBparams(); h = H0/100
        p.set_cosmology(H0=H0, ombh2=ob, omch2=oc, mnu=mnu, tau=tau, nnu=nnu, omk=omk, Alens=Al)
        if Og:                                    # the hint's own law: 2609.40176, eq S1 to S3
            a = np.logspace(-9, 0, 3000); onu = mnu/93.14/h**2; og = WG/h**2; onl = og*(7/8)*(4/11)**(4/3)*nnu
            rn = onl*2/3 + og; am = onl/3; nu = np.sqrt(am**2*a**-8 + onu**2*a**-6)
            non = (ob+oc)/h**2*a**-3 + rn*a**-4 + nu; pn = rn*a**-4/3 + (am*a**-4)**2/nu/3
            OL = 1 - Og - non[-1]; r = Og*non + OL
            p.DarkEnergy = camb.dark_energy.DarkEnergyPPF(); p.DarkEnergy.set_w_a_table(a, (Og*pn - OL)/r)
        As = exp(lA)*1e-10
        if A:
            k = np.logspace(-6, 1.5, 4000)
            p.set_initial_power_table(k, As*(k/0.05)**(ns-1)*(1 - A*np.exp(-(k/kc)**2)), effective_ns_for_nonlinear=ns)
        else: p.InitPower.set_params(As=As, ns=ns)
        p.set_for_lmax(LM, lens_potential_accuracy=1); p.set_matter_power(redshifts=[0.],
            kmax=2.0); r = camb.get_results(p)
        c = r.get_cmb_power_spectra(p, spectra=['lensed_scalar'], raw_cl=True)['lensed_scalar'][:LM+1]*uk
        rd = r.get_derived_params()['rdrag']; D = lambda x: r.angular_diameter_distance(x)*(1+x)/rd
        R = lambda x: 299792.458/r.hubble_parameter(x)/rd
        b = [(.295*D(.295)**2*R(.295))**(1/3)] + [v for x in ZB for v in (D(x), R(x))]
        return np.concatenate([c[:, 0], c[:, 1], c[:, 3], b, [r.get_sigma8_0(), r.hubble_parameter(1090)]])
    out = {'f0': run(**BASE)}; f0 = out['f0']
    for k, s in dict(ob=2e-4, oc=1.5e-3, H0=.8, lA=.03, ns=.008, tau=.008).items():
        u, d = dict(BASE), dict(BASE); u[k] += s; d[k] -= s; out['D_'+k] = (run(**u)-run(**d))/(2*s)
    out['D_Og'] = (-3*f0 + 4*run(**BASE, Og=.004) - run(**BASE, Og=.008))/.008
    for k, v, s in (('nnu', 2.944, -.1), ('omk', .002, .002), ('mnu', .10, .04), ('Al', 1.05, .05)):
        out['X_'+k] = (run(**BASE, **{k: v}) - f0)/s
    for kc in (.0007, .002): out['X_A%d' % round(kc*1e4)] = (run(**BASE, A=.2, kc=kc) - f0)/.2
    np.savez_compressed(NPZ, **{k: v.astype('f8') for k, v in out.items()}); print('written', NPZ)

_c = {}
def data():
    if 'd' not in _c: _c['d'] = dict(np.load(NPZ))
    return _c['d']
def fit(bao=True, ne=1.193e-3):
    """Error table of the seven numbers, and the answer to each left-out thing. Maps: 33/70 uK' at 7', and 10/14 uK' at
    1.4' above 1000; widest polarised waves (2 to 10) with noise ne, set so that tau is known to 0.0062, as in print."""
    if (bao, ne) in _c: return _c[(bao, ne)]
    z = data(); L = np.arange(LM+1); n = 3*(LM+1); f0 = z['f0'][:n].reshape(3, -1); ex = [k for k in z if k[:2] == 'X_']
    al = ['D_'+k for k in P] + ex; J = np.array([z[k][:n].reshape(3, -1) for k in al])
    nl = lambda w, t: (w/60*pi/180)**2*np.exp(L*(L+1)*(t/60*pi/180/2.3548)**2)
    wide = L <= 1000; T = f0[0] + np.where(wide, nl(33, 7), nl(10, 1.4)); C = f0[2]
    E = f0[1] + np.where(wide, nl(70, 7), nl(14, 1.4)); g = (2*L+1)*np.where(L < 30, .86, np.where(wide, .7, .3))
    cov = np.array([[2*T*T, 2*C*C, 2*T*C], [2*C*C, 2*E*E, 2*E*C], [2*T*C, 2*E*C, T*E+C*C]])/np.where(g > 0, g, 1)
    s = slice(30, LM+1); ci = np.linalg.inv(np.moveaxis(cov[:, :, s], 2, 0))
    F = np.einsum('aml,lmk,bkl->ab', J[:, :, s], ci, J[:, :, s], optimize=True)
    s = slice(2, 30); F += np.einsum('al,l,bl->ab', J[:, 0, s], g[s]/(2*T[s]**2), J[:, 0, s])
    s = slice(2, 11); w = (2*L[s]+1)*.5/(2*(f0[1, s]+ne)**2); F += np.einsum('al,l,bl->ab', J[:, 1, s], w, J[:, 1, s])
    v = -np.einsum('al,l,l->a', J[:7, 1, s], w, J[5, 1, s])           # widest polarised waves that read tau too low
    if bao:
        Ci = np.zeros((13, 13)); Ci[0, 0] = 1/.075**2
        for i, (_a, sm, _b, sh, r) in enumerate(BAO):
            Ci[1+2*i:3+2*i, 1+2*i:3+2*i] = np.linalg.inv([[sm**2, r*sm*sh], [r*sm*sh, sh**2]])
        jb = np.array([z[k][n:n+13] for k in al]); F += jb@Ci@jb.T
    I, I6 = np.linalg.inv(F[:7, :7]), np.linalg.inv(F[:6, :6]); A, A6 = I@F[:7, 7:], I6@F[:6, 7:]
    out = dict(sO=sqrt(I[6, 6]), s6=sqrt(I6[5, 5]), rho=I[5, 6]/sqrt(I[5, 5]*I[6, 6]), tau=(I@v)[6])
    for i, k in enumerate(ex):
        q = list(range(7)) + [7+i]; W = np.linalg.inv(F[np.ix_(q, q)])
        out[k[2:]] = A[6, i]; out['t_'+k[2:]] = A6[5, i]; out['free_'+k[2:]] = sqrt(W[6, 6])
    _c[(bao, ne)] = out; return out
def q9():                                         # my fit against print: errors 0.0036 and 0.0025; tau 0.0062
    a, b = fit(False), fit(m('q9', True, False))
    return abs(a['s6']-.0062) < 1e-4 and .0027 < a['sO'] < .0040 and .0018 < b['sO'] < .0028 and b['rho'] > .3, (a['s6'],
        a['sO'], b['sO'], b['rho'])
def q10():                                        # the law of the hint, as the sky code has it, against its own words
    z = data(); d, f = z['D_Og'], z['f0']; g = -0.0081*m('q10', 1, -1)
    s8, h2 = 1 + g*d[-2]/f[-2], 1 + 2*g*d[-1]/f[-1]
    return 1.03 < s8 < 1.045 and abs(h2-1-g) < 5e-4, (s8, h2)
def q11():                                        # power missing in the widest waves is read as a weaker sky
    a, b = fit(True), fit(False); A = m('q11', 0.2, -0.2)
    r = [A*a['A20'], A*a['A7'], A*b['A20'], a['A20']]
    return -.0009 < r[0] < -.0004 and r[3] > -.004 and all(x < 0 for x in r), (r, A*a['t_A20'], .008/abs(r[0]))
def q12():                                        # the other left-out things, each at the size print gives it
    a, b = fit(True), fit(False)
    al, alb = (1.083-1)*a['Al'], (1.052-1)*b['Al']; ok = 0.0027*a['omk']; nu = (2.82-3.044)*b['nnu']*m('q12', 1, -1)
    tau = 0.03*a['tau']; mn = -0.06*a['mnu']
    return -.0075 < al < -.005 and -.006 < alb < -.0035 and -.005 < ok < -.003 and -.007 < nu < -.0045 and -.006 < tau \
        < -.003 and -.003 < mn < -.0015, dict(lens=al, lens_light=alb, bend=ok, light=nu, fog=tau, massless=mn,
        lens_need=-.008/a['Al'], mass_need=-.008/a['mnu'], fog_need=-.008/a['tau'], light_with_maps=-.224*a['nnu'])
# let the bending of light by clumps go free: how much of the hint's grip stays
def q20():
    a, b = fit(True), fit(False); r = (a['free_Al']/a['sO'], b['free_Al']/b['sO'], a['free_A20']/a['sO'])
    return r[0] > m('q20', 1.05, 9) and r[1] > 1.05 and r[2] < 1.05, (r, 3.3/r[0])
def q13():                                        # our own place on a hill: 0.84 in 100
    err = (0.84+0.4)/m('q13', 0.8, 0.2); deep = 0.0084/3e-5
    return 1.5 < err < 1.6 and 250 < deep < 300, (err, deep)
def q14():                                        # bend from waves wider than our sky against the bend asked for
    r = m('q14', 0.0027, 2.7e-5)/1e-5
    return 260 < r < 280, r
def q15():                                        # clumps' growth since first light: hint and too much bending of light
    g = (1+Z1)**(3*0.0081/5); l = sqrt(m('q15', 1.083, 1.3))
    return 1.034 < g < 1.036 and abs(l-1.041) < 1e-3, (g, l)
def q16():                                        # one gravity for all skies at once: pace the same, clumps fainter
    rng = np.random.default_rng(920); n = 400
    s = np.array([1 + rng.normal(0, .3, 4096) for _ in range(m('q16', n, 1))]); s /= s.mean(1, keepdims=True)
    mean = s.mean(0); return abs(mean.mean()-1) < 1e-12 and .03 < mean.std()/.3 < .07, (mean.mean(), mean.std()/.3)
def q17():                                        # the reading that would part the two
    gap = (0.074-0.060)/m('q17', 0.002, 0.0062); now = (0.074-0.060)/0.0062
    return 6.9 < gap < 7.1 and 2.2 < now < 2.3, (gap, now)
def q18():                                        # helium: does its minute know of the lack? as extra kinds of neutrino
    tot = 2 + 3.5 + 5.25; d = -0.008*tot/1.75*m('q18', 1, 10)
    return -0.055 < d < -0.045, d
def q19():                                        # page and table: lengths, labels, counts, words
    pg, tb = os.path.join(HERE, "..", 'SEEMSPRINT-920.md'), os.path.join(HERE, "..", 'SEEMSPRINT-920.tsv')
    if not (os.path.exists(pg) and os.path.exists(tb)): return False, 'page or table missing'
    t = open(pg, encoding='utf8').read(); ln = t.split('\n'); r = list(csv.reader(open(tb, encoding='utf8'),
        delimiter='\t'))
    long = [i+1 for i, x in enumerate(ln) if len(x) > 121 and x[:1] != '|']; rows = r[1:]
    ids = set(re.findall(r'(?:\d{4}\.\d{5}|\d{4}\.\d{4}(?!\d)|(?:astro-ph|hep-th|gr-qc)/\d{7})', t))
    have = set(x[2] for x in rows)
    lost = sorted(i for i in ids if i not in have | {'2302.05873', '2511.04733'})     # two are the second reader's
    n = len(rows); rd = sum(x[5].startswith('READ') for x in rows); ab = sum(x[5] == 'READ, abstract' for x in rows)
    say = re.search(r'(\d+) works, (\d+) of them of 2026', t); y26 = sum(x[3][:4] == '2026' for x in rows)
    sayr = re.search(r'\*\*READ\*\* \((\d+), (\d+) of them by abstract alone\)', t)
    mp_ = t.split('**For M, in plain words')[-1]; words = len(mp_.split())
    bad = [w for w in ('at rest', 'motionless', 'quiet', ' still, ', 'undisturbed') if w in t]
    ok = not long and len([x for x in ln]) <= 125 and all(len(x) == 8 for x in rows) and not lost and say and sayr and (
        int(say[1]), int(say[2])) == (n, y26) and (int(sayr[1]), int(sayr[2])) == (rd, ab) and words <= m('q19', 170,
        10) and not bad
    return bool(ok), dict(lines=len(ln), long=long, n=n, y26=y26, READ=rd, abstract=ab, lost=lost, words=words, bad=bad)
ALL = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16, q17, q18, q20, q19]
def main():
    global MUT
    if '--spectra' in sys.argv: spectra(); return 0
    bad = 0
    if '--mutants' in sys.argv:
        for q in ALL:
            MUT = q.__name__
            try: ok = q()[0]
            except Exception as e: ok = False
            print(MUT, 'caught' if not ok else 'NOT CAUGHT'); bad += bool(ok)
        MUT = None
    else:
        for q in ALL:
            ok, v = q(); print(q.__name__, 'ok ' if ok else 'BAD', v); bad += not ok
    print(len(ALL)-bad, 'of', len(ALL)); return bad
if __name__ == '__main__': sys.exit(1 if main() else 0)
