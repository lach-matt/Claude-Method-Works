#!/usr/bin/env python3.11
"""Own sums for MAKERS-1051.md.  (Second reader: CHECK-HOLES-1051.md; its corrections are worked in: LIFE, k09, k15.)  --selftest, --mutants, or nothing: print the numbers.
One arrangement, held fixed for each sum.  Pairs: l = 0.667 nm, an example; 10.607 um.
k01 size          k02 how dense, how strong        k03 known matter squeezed     k04 stars are out
k05 cold lump     k06 width times speed            k07 what falls, stays falling k08 a push holds the lump
k09 in a dead star k10 two bodies at light's pace  k11 the first sky             k12 hot space, the odds
k13 how full at birth k14 cold dust brings no more k15 a greater hole's end      k16 long hole that parts
k17 a small one first k18 rings, charge (seen ones) k19 a string that closes     k20 the record's 292 sorted"""
import glob, math as m, os, sys
G, c, h, kB, q, Ms = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23, 1.602176634e-19, 1.98847e30
pi, ln2, GeV, mp = m.pi, m.log(2), 1e9*q, 1.6726e-27
ELL, NB = (0.667e-9, 10.607e-6), 1.4e28
LIFE = tuple(t*(NB/2.5e28)**(4/3) for t in (276.0, 3.3*3600))   # s; the record's 4.6 min, 3.3 h are for 2.5e28 bits; life goes as r^4, room^(4/3)
K = dict(rpow=1/3, mcoef=3*pi/8, pauli=1/3, cg=1.5, push3=2.0, lz=1.0, cap=0.66533, htime=4.0, fshare=1/3,
         soup=.75, mergep=1.5, kc=0.876, lifep=2.0, glowp=-2.0, kerr=0.1292, dustm=8/3, rec=292, seen=23, contact=3.0,
         ring=2*pi)
HERE = os.path.dirname(os.path.abspath(__file__))
REC = glob.glob('/home/user/*/research/warp-drive/docket68')[0]
def near(a, b, t=.02): return abs(a/b-1) <= t
def hole(l, N=NB, K=K):
    """radius from the room (edge/4 in least areas), weight by the five-direction law"""
    G5 = G*l
    r = (2*N*ln2*G5*h/(pi**2*c**3))**K['rpow']
    M = K['mcoef']*r*r*c**2/G5
    return G5, r, M, M*c*c
def warm(u, g=106.75): return (30*u*(h*c)**3/(pi**2*g))**.25

def k01(K):
    out = []
    for l, E0, r0 in zip(ELL, (1.05e19, 4.2e17), (7.0e-18, 1.76e-16)):
        G5, r, M, E = hole(l, K=K); T = h*c/(2*pi*r)
        out += [near(E, E0), near(r, r0), near((2/3)*E/T, NB*ln2, 1e-9)]     # second road: heat law, dS = dE/T
    return all(out), 'r %.2e, E %.3g J, %.3g kg' % (r, E, M)
def k02(K):
    v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); V = 4/3*pi*r**3
        v.append((M/V/2.3e17, E/(2*r/c), E/(2*r/c)/(c**5/G)))
    ok = near(v[0][0], 3.5e35, .05) and near(v[1][0], 8.8e29, .05) and near(v[0][1], 2.2e44, .05) and near(v[1][1], 3.5e41, .05)
    return ok, 'denser than a nucleus by %.1e; %.1e. Flash %.1e; %.1e W, %.0e; %.0e of c^5/G' % (v[0][0], v[1][0], v[0][1], v[1][1], v[0][2], v[1][2])
def k03(K, g=45):
    """known fermions (45 kinds of state) pressed into the hole's width: how many, how hard, how much is rest weight"""
    v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); V = 4/3*pi*r**3
        n = (E*r*4/3/(h*c)*(2*g/(9*pi))**K['pauli'])**.75
        pF = h*(6*pi**2*n/(g*V))**(1/3)                                     # second road: fill the steps one by one
        s = 4000; Es = sum(g*V/(2*pi**2*h**3)*((i+.5)/s*pF)**3*c*pF/s for i in range(s))
        v.append((n, E/n/GeV, n/3*mp/M, near(Es, E, 1e-3)))
    ok = all(x[3] for x in v) and near(v[0][0], v[1][0], 1e-6) and near(v[1][1], 4.7e6, .03) and near(v[0][1], 1.18e8, .03)
    return ok and v[1][2] < 1e-7, '%.1e grains, %.1e; %.1e GeV each; rest weight %.0e; %.0e of it' % (v[0][0], v[0][1], v[1][1], v[0][2], v[1][2])
def k04(K):
    G5, r, M, E = hole(ELL[1], K=K); R = (3*M/(4*pi*2.3e17))**(1/3)
    a = (2.01*Ms/hole(ELL[0], K=K)[2], 2.01*Ms/M); pull = (r/R)**2
    return near(a[0], 3.4e28, .03) and near(a[1], 8.6e29, .03) and R < ELL[1] and near(pull, 1.1e-20, .05), \
        'the lightest star that must fall: %.1e; %.1e times ours. Ours as a drop of nucleus: %.1e m wide, pull %.0e of its weight' % (a+(R, pull))
def Jmin(n, K):
    """least (int|grad psi|^2)(int psi^2)/(mean 1/s^2) over sums of n bells; K N-law: N_c = J hbar^2/(m g)"""
    import numpy as np
    from scipy.optimize import minimize
    def J(p):
        a = np.exp(p[:n]); w = np.append(1.0, p[n:])
        P = [(w[i]*w[j], a[i]+a[j], 6*a[i]*a[j]/(a[i]+a[j])) for i in range(n) for j in range(n)]
        v = [(x*(pi/y)**1.5, y, z) for x, y, z in P]
        W = sum(x*X*K['push3']*y*Y/(y+Y) for x, y, _ in v for X, Y, _ in v)
        return sum(x*z for x, y, z in v)*sum(x for x, _, _ in v)/W
    b = 9e9
    for s in range(3):
        rng = np.random.default_rng(s)
        x0 = np.concatenate([np.linspace(-1.5, 1.5, n)+.3*rng.normal(size=n), 1+.5*rng.normal(size=n-1)]) if n > 1 else np.zeros(1)
        b = min(b, minimize(J, x0, method='Nelder-Mead', options=dict(maxiter=1500, maxfev=1500, xatol=1e-6, fatol=1e-9)).fun)
    return b
def grid_J():
    """second road: the same least value by letting a wave settle on a grid, no bells"""
    import numpy as np
    n, L = 260, 11.0; d = L/n; r = (np.arange(n)+.5)*d
    A = 2*pi*r[None, :]/r[:, None]*np.log((r[:, None]+r[None, :])/np.where(np.eye(n) > 0, 1, abs(r[:, None]-r[None, :])))*d
    i = np.arange(n); A[i, i] = 2*pi*(np.log(2*r)-np.log(d/2)+1)*d          # the log's own mean over its cell
    D = (np.diag(2*np.ones(n))-np.diag(np.ones(n-1), 1)-np.diag(np.ones(n-1), -1))/d**2; D[0, 0] = 3/d**2
    u = r*np.exp(-r*r/4)
    inv = np.linalg.inv(D+np.eye(n))
    for _ in range(200):
        phi = A @ (u/r)**2; f = phi*u
        s = (u @ (D @ u)+u @ u)/(u @ f); u = s**1.5*(inv @ f)
    T = 4*pi*d*(u @ (D @ u)); S = 4*pi*d*(u @ u); W = 4*pi*d*(u*u @ (A @ (u/r)**2))
    return T*S/W
def lump(K):
    if 'J' not in K: K['J'] = Jmin(3, K)
    return K['J']*K['cg']/1.5*3*pi/4                                          # M_c = C hbar^2/(G5 m^2)
def k05(K):
    J1, C, Jg = Jmin(1, K), lump(K), grid_J(); v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); mb = m.sqrt(C*h*h/(G5*M)); v.append((mb*c*c/GeV, .633*h*c/G/mb/M, M/mb))
    ok = near(J1, 1.5, 1e-6) and near(K['J'], Jg, .01) and near(v[0][0], 47.6, .02) and near(v[1][0], 1.89, .02)
    return ok, 'M_c = %.2f hbar^2/(G l m^2) (grid: J %.3f, bells %.3f); for ours quanta of %.1f; %.2f GeV, %.1e of them; plain gravity asks %.0e; %.0e times as much' % (C, Jg, K['J'], v[0][0], v[1][0], v[0][2], v[0][1], v[1][1])
def k06(K):
    """a grain at R with side speed v falls in for good if R v < r c: exact, in the full round law of five directions"""
    G5, r, M, E = hole(ELL[1], K=K); ok = True
    for f, want in ((.999, True), (1.001, False)):
        L = f*r*K['lz']; V = [(1-(r/x)**2)*(1+(L/x)**2) for x in [r*(1.0001+10**(i/40-3)) for i in range(400)]]
        ok &= (max(V) < 1+1e-9) == want
    v = [(hole(l, K=K)[1]*c, hole(l, K=K)[1]*c/l) for l in ELL]
    g = 4*G5/(3*pi); mean = 9/4                                             # second road: an even ball of many, its own pull alone
    vb = m.sqrt(M*g*mean*K['lz']**4/ELL[1]**2); ok &= near(vb*ELL[1]/v[1][0], m.sqrt(9/8), .001)
    return ok and near(v[0][0], 2.1e-9) and near(v[1][0], 5.28e-8) and near(v[0][1], 3.15) and near(v[1][1], 5.0e-3), \
        'width x speed under %.2g; %.3g m2/s; at a width of l %.3g m/s; %.2g mm/s; quanta of at least %.0f; %.1f GeV' % (v[0][0], v[1][0], v[0][1], 1e3*v[1][1], h*c/hole(ELL[0])[1]/GeV, h*c/hole(ELL[1])[1]/GeV)
def k07(K):
    """shrunk x times: turning, warmth, the quanta's own push all go as x^2; so does the pull in five directions, as x in four"""
    def energies(R, d):
        pts = [(m.sin(7.1*i)*R, m.cos(3.3*i)*R, m.sin(1.7*i+1)*R) for i in range(1, 40)]
        W = sum(1/m.dist(a, b)**(d-3) for i, a in enumerate(pts) for b in pts[:i]); return 1/R**2, W
    a5, a4 = [energies(R, 5) for R in (1, .1)], [energies(R, 4) for R in (1, .1)]
    g5, g4 = a5[1][1]/a5[0][1], a4[1][1]/a4[0][1]; kin = a5[1][0]/a5[0][0]
    return near(g5, kin**(K['push3']/2), 1e-9) and near(g4, 10, 1e-9) and g4 < kin, 'ten times narrower: pushes x%.0f, pull x%.0f here, x%.0f beyond l' % (kin, g5, g4)
def k08(K):
    """quanta that push each other at a reach a: the lump stops at s = 0.80 a hbar^2/(m g); it must be under r"""
    v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); mb = m.sqrt(lump(K)*h*h/(G5*M)); g = 4*G5*mb**2/(3*pi)
        # energy: 2 pi hbar^2 a/m N^2/((2 pi)^1.5 s^3) against g N^2/(2 s^2); balance of the two slopes
        fac = K['contact']/2*2*2*pi*h*h/(mb*g*(2*pi)**1.5); v.append((l/fac, r/fac))
        e = lambda s, a: 2*pi*h*h*a/mb/((2*pi)**1.5*s**3)-g/(2*s*s)
        a = 1e-40; ss = [fac*a*(.5+i*.001) for i in range(1501)]; sm = min(ss, key=lambda s: e(s, a))
        if not near(sm, fac*a, .01): return False, 'slope'
    return near(v[1][1], 1.5e-43, .1) and near(v[1][0], 9.2e-33, .1), 'a push of reach over %.0e; %.0e m holds it at l, over %.0e; %.0e m stops it before it closes' % (v[0][0], v[1][0], v[0][1], v[1][1])
def k09(K):
    G5, r, M, E = hole(ELL[1], K=K); mb = m.sqrt(lump(K)*h*h/(G5*M)); om = m.sqrt(4*pi/3*G*5e17); w = m.sqrt(h/(mb*om))
    P = E/(K['lifep']*LIFE[1]); eat = 4*pi*r*r*5e17*.5*c**3
    return near(w, 1.6e-6, .03) and w < ELL[1] and near(P, 3.8e13, .02) and .05 < eat/P < .1, 'in a dead star the lump is %.1e m wide at first; the hole glows %.1e W and eats %.1e W' % (w, P, eat)
def k10(K):
    v = []
    for l in ELL:
        E = hole(l, K=K)[3]; e = E/K['cap']/2; v.append((e, e/(mp*c*c), 2*e/q/m.sqrt(2*3.2e20*9.3827e8)))
    return near(v[0][0], 7.87e18) and near(v[1][0], 3.13e17) and near(v[1][2], 5.0e21, .03), 'each %.2g; %.2g J; as protons gamma %.0e; %.0e; the hardest grain seen falls %.0e; %.0e short' % (v[0][0], v[1][0], v[0][1], v[1][1], v[0][2], v[1][2])
def k11(K):
    v = []
    for l in ELL:
        E = hole(l, K=K)[3]; sig = 3*c**4/(4*pi*G*l*l); R = m.sqrt(E*G*l/c**4); rho = sig*l/R
        t = R/(K['htime']*c); T = warm(rho)/GeV/1e3
        v.append((R, t, T, near(4/3*pi*R**3*rho, E, 1e-9), warm(sig)/GeV/1e3, (l/c/t)**1.31))
    ok = all(x[3] for x in v) and near(v[0][4], 546) and near(v[1][4], 4.3) and near(v[1][2], 2100, .01) and near(v[1][1], 1.6e-25, .02)
    return ok, 'a light reach of %.1e; %.1e m at %.0e; %.1e s, %.1e; %.1e TeV; grown by %.0e; %.0e since' % (v[0][0], v[1][0], v[0][1], v[1][1], v[0][2], v[1][2], v[0][5], v[1][5])
def k12(K):
    v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); T = h*c/(2*pi*r); F = E*K['fshare']/T
        v.append((F, NB*ln2/2, c**3*(h*c)**3/(32*pi*G5*h*T**3), T/GeV))     # three roads: F/T, S/2, print's own form
    return all(near(a, b, 1e-6) and near(a, d, 1e-6) for a, b, d, _ in v), 'odds e^-%.2g in a sky of %.2g; %.2g GeV' % (v[0][0], v[0][3], v[1][3])
def k13(K):
    f = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); T = warm(E/(4/3*pi*r**3)); f.append(4/3*E/T/ln2/NB)
    x = lambda N: N**K['soup']
    return near(f[0], f[1], 1e-6) and near(f[0], 1.6e-7, .02) and near(f[0]*NB/x(NB), 1.74, .05) and near(2*.5**K['mergep'], .7071, 1e-3), \
        'hot stuff gathered at once: %.1e of the room (1.7 N^3/4); two like holes met: %.2f' % (f[0], 2*.5**K['mergep'])
def k14(K):
    """cold specks, each in a step of its own, held by their pull alone: the same N^3/4, whatever width they start from"""
    v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); A = .3*8/9*(9*pi/4)**(2/3)*3*pi/4
        mm = (A*h*h/(G5*M**(1/3)))**(1/K['dustm']); n = M/mm; g = 4*G5*mm**2/(3*pi)
        kin = lambda R: n*.3*h*h/(mm*R*R)*(9*pi*n/4)**(2/3); pull = lambda R: .5*g*n*n*9/(4*R*R)
        v.append((mm*c*c/GeV, n/NB**.75, near(kin(l), pull(l), 1e-6) and near(kin(l/50), pull(l/50), 1e-6)))
    return all(x[2] for x in v) and near(v[0][1], v[1][1], 1e-6) and .05 < v[0][1] < 1, 'specks of %.1e; %.1e GeV and up fall whatever they are; %.2f N^3/4 of them' % (v[0][0], v[1][0], v[0][1])
def k15(K):
    P = [hole(l, K=K)[3]/(K['lifep']*t) for l, t in zip(ELL, LIFE)]
    n = [181*t/3.156e7 for t in LIFE]; d = [(3/(4*pi*x))**(1/3) for x in n]
    # second road: weight^2 falls evenly, so the last half of the weight takes a quarter of the time
    w, t, dt = 1.0, 0.0, 1e-5
    while w > .5: w -= dt/(K['lifep']*w); t += dt
    return near(P[0], 4.1e16, .03) and near(P[1], 3.8e13, .03) and near(t, .75, 1e-3) and near(d[1], 1.95, .03), 'glows %.1e; %.1e W; if as many end as searches leave room for, the next is %.1f; %.1f parsecs off' % (P[0], P[1], d[0], d[1])
def k16(K):
    x = 2*pi/K['kc']; b = m.sqrt(4*x/(3*pi)); fill = 4*pi*x/(2*pi**2*b**3)
    r = [hole(l, K=K)[1] for l in ELL]
    edge = 2*pi**2*b**3/(4*pi*x)                                            # a bead has more edge than the thread it comes of
    return near(x, 7.17, .01) and near(fill, .86, .01) and edge > 1, 'a bead like ours comes of a thread %.1e; %.1e m wide, %.1e; %.1e m long; it starts %.2f full' % (r[0]/b, r[1]/b, x*r[0]/b, x*r[1]/b, fill)
def k17(K):
    """a flash x times narrower makes a hole x^2 times lighter: power x, light per area 1/x, glow to outdo x^-2"""
    G5, r, M, E = hole(ELL[1], K=K); x = .1; r2 = x*r; E2 = K['mcoef']*r2*r2*c**4/G5
    T1, T2 = h*c/(2*pi*r), h*c/(2*pi*r2); glow = (r2/r)**2*(T2/T1)**4                        # on our plane: edge of two ways, warmth^4
    return near(E2/E, x*x, 1e-9) and near(E2/r2/(E/r), x, 1e-9) and near(glow, x**K['glowp'], 1e-9), 'ten times narrower: a hundredth of the energy, a tenth of the power, ten times the light per area, a hundred times the glow'
def k18(K):
    a = .68; om, Q = 1.5251-1.1568*(1-a)**K['kerr'], .7+1.4187*(1-a)**-.499; tau = 2*Q/om
    Qm = m.sqrt(4*pi*8.8541878e-12*G)*4.30e6*Ms
    o0, Q0 = 1.5251-1.1568, .7+1.4187
    return near(om, .5266, .01) and near(o0, .3737, .03) and near(2*Q0/o0, 11.24, .03) and 1e-12 < 1e15/Qm < 2e-12, \
        'a met hole rings down by e in %.0f GM/c3 (%.1f ms for 63 suns); our galaxy s hole: charge under %.0e of the most' % (tau, tau*G*63*Ms/c**3*1e3, 1e15/Qm)
def k19(K):
    v = []
    for l in ELL:
        G5, r, M, E = hole(l, K=K); mu = K['ring']*(1e9*GeV)**2/(h*c); v.append((E/mu, h*c/r/GeV))
    return near(v[0][0], 2.05e-6, .02) and near(v[1][0], 8.2e-8, .02) and near(v[1][1], 1.1, .03), 'a ring of string of 1e9 GeV: %.1e; %.1e m of it weighs as much; any string over %.0f; %.1f GeV is thin enough' % (v[0][0], v[1][0], v[0][1], v[1][1])
def k20(K):
    ids = {}
    for f in ('BLACK-736.tsv', 'WHITE-736.tsv', 'WORM-736.tsv'):
        for i, line in enumerate(open(os.path.join(REC, f), encoding='utf8')):
            p = line.rstrip('\n').split('\t')
            if i and p[0]: ids[p[0]] = p
    top = os.path.dirname(HERE)
    rows = [x.rstrip('\n').split('\t') for x in open(os.path.join(top, 'SORT-1051.tsv'), encoding='utf8')][1:]
    mk = {x.split('\t')[0] for x in open(os.path.join(top, 'MAKERS-1051.tsv'), encoding='utf8') if x[:1].isalpha() and x.split('\t')[0] != 'id'}
    got = [x[0] for x in rows]; cl = {}
    for x in rows: cl[x[2]] = cl.get(x[2], 0)+1
    seen = [x for x in rows if x[2] == 'seen hole']
    ok = len(ids) == K['rec'] and sorted(got) == sorted(ids) and len(seen) == K['seen'] and all(x[3] != '-' for x in seen) \
        and all(y in mk for x in rows for y in x[3].split() if y != '-')
    used = {y for x in rows for y in x[3].split()} - {'-'}
    return ok, '%d entries, %s; %d makers, %d of them used' % (len(ids), ', '.join('%s %d' % t for t in sorted(cl.items(), key=lambda t: -t[1])), len(mk), len(used))
CH = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]
MUT = [('rpow', 1/2, k01), ('mcoef', 3*pi/4, k01), ('mcoef', 3*pi/16, k02), ('pauli', 2/3, k03), ('mcoef', 3*pi/4, k04), ('push3', 1.0, k05),
       ('cg', 3.0, k05), ('lz', 1.2, k06), ('push3', 1.0, k07), ('contact', 1.5, k08), ('lifep', 4.0, k09), ('cap', 1.0, k10), ('htime', 2.0, k11),
       ('fshare', 1/2, k12), ('soup', 2/3, k13), ('mergep', 2.0, k13), ('dustm', 3.0, k14), ('lifep', 3.0, k15), ('kc', .5, k16),
       ('glowp', -1.0, k17), ('kerr', .3, k18), ('ring', 1.0, k19), ('rec', 291, k20), ('seen', 22, k20)]
if __name__ == '__main__':
    if '--mutants' in sys.argv:
        n = 0
        for key, val, f in MUT:
            kk = {a: b for a, b in K.items() if a != 'J' or key not in ('push3', 'cg')}; kk[key] = val
            try: ok = f(kk)[0]
            except Exception: ok = False
            n += not ok; print('caught' if not ok else 'MISSED', f.__name__, key, '%.4g' % val)
        print(n, 'of', len(MUT), 'broken copies caught'); sys.exit(n != len(MUT))
    bad = 0
    for f in CH:
        ok, s = f(K); bad += not ok; print('ok  ' if ok else 'FAIL', f.__name__, s)
    print(len(CH)-bad, 'of', len(CH), 'hold'); sys.exit(bad > 0)
