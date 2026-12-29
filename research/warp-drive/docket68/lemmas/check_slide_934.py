#!/usr/bin/env python3
"""check_slide_934.py -- second reader B of item 934: how l slides within our universe, and what measurements allow. 
Own code.
  (no argument) the numbers   --selftest   --mutants   --words   --lean
Reads check_slide_934.npz (own skies from an own patch of a public sky code, boiled down; the pull at the crossing of
the walls)
and, for the fits, item 927's second reader's likelihood (lemmas/check_fit_927.py).  l: our plane's reach; a: a
wall's; G5, l5, l8."""
import math, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1, y1, k0, k1, kn
from scipy.stats import chi2 as c2, norm
HERE = os.path.dirname(os.path.abspath(__file__)); PI = math.pi
D68 = os.path.join(HERE, "..")
for q in (HERE, os.path.join(D68, 'lemmas')):
    if os.path.exists(os.path.join(q, 'check_fit_927.py')): sys.path.insert(0, q); break
NPZ = next(p for p in (os.path.join(HERE, 'check_slide_934.npz'), os.path.join(HERE, 'data',
    'check_slide_934.npz')) if os.path.exists(p))
V = dict(np.load(NPZ)); MUT = ''; m = lambda n: MUT == n
HB, C, G = 1.054571817e-34, 299792458., 6.6743e-11; LP = math.sqrt(HB*G
    /C**3); H0 = 67.4e3/3.0857e22; YR = 3.15576e7; EV = 1.602176634e-19
ELL = (.667e-9, 10.607e-6); WALL = (1.53, 6.)
near = lambda x, y, t=1e-3: abs(x-y) <= t*max(abs(x), abs(y), 1e-300)
# ---- along how closely one looks: one plane, both sides alike
ED = [0, 1e-3, 1e-2, .1, .5, 1, 2, 4, 8, 16, 40]
def crowd(r, force=False):
    """what the waves of the depth add at r (in l) to a plain field's strength on our plane; the weights' factor is
    not in it"""
    g = lambda q: 4/(PI**2*q*(j1(q)**2+y1(q)**2)); f = lambda x: g(x/r)*math.exp(-x)*((1+x) if force else 1)/r/2
    return sum(quad(f, a, b, limit=200)[0] for a, b in zip(ED[:-1], ED[1:]))
def strength(r, force=False, tens=4/3): return 1+tens*crowd(r, force)
# the depth that the lines fill, over l (c02: Gauss)
def filled(r, force=False): return 1/(1+crowd(r, force))
def c01():
    """strength near and far by own sum: 2/3 (l/r)^2; 4l/(3 pi r); 1.26 and 1.62 at r = l; 7.4 and 19.1 in 100 at 25
    um"""
    t = 4/3 if not m('c01') else 1.
    return (near(crowd(300)*t*300**2, 2/3, 5e-3) and near(crowd(1e-3)*t*1e-3, 4/3/PI, 5e-3) and near(strength(1,
        tens=t), 1.2606) and near(strength(1, True, t), 1.6156)
            and near(strength(25/10.607, tens=t)-1, .0744, .01) and near(strength(25/10.607, True, t)-1, .191, .01))
def c02():
    """Gauss: at every wave length the field summed over the depth, by the bulk's own weight, is the plain law of
    four directions; so
    strength x depth filled is one number at every distance, without a definition"""
    ok = True
    for p in (.03, .4, 1., 6.):
        s = quad(lambda z: z**(-3 if not m('c02') else -2)*z*z*kn(2, p*z), 1, 1+60/p,
            limit=300)[0]/(p*k1(p)); ok &= near(s*p*p, 1, 1e-6)
        ok &= near(kn(2, p)/(p*k1(p)), 2/p**2+k0(p)/(p*k1(p)), 1e-9)
    return ok
def c03():
    """the depth truly filled close by is pi r by energy, half pi r by force; the page's 2.36 r and 1.18 r are 3/4 of
    it, for two weights feel
    4/3 of it there; at r = l the depth is 0.84; 0.68, and the weights' factor 1.05; 1.11"""
    e, f = filled(1e-3)/1e-3, filled(1e-3, True)/1e-3; w = lambda r, q: strength(r, q)*filled(r, q)
    return (near(e, PI, 5e-3) and near(f, PI/2, 5e-3) and near(w(1e-3, False), 4/3 if not m('c03') else 1,
        2e-3) and near(1/strength(1e-3)/1e-3, 3*PI/4, 5e-3)
            and near(filled(1), .8365) and near(filled(1, True), .6841) and near(w(1, False), 1.0545) and near(w(1,
                True), 1.1052) and near(w(300, True), 1, 1e-4))
# ---- where three walls cross
def cross(N=26, h0=.03, g=1.22, tmin=2e-3, tmax=30., fac=1.25, deg=6):
    """how a push spreads from the crossing of three walls (a = 1): own finite volumes in one eighth of the outside
    three directions"""
    import scipy.sparse as sp
    from scipy.sparse.linalg import cg
    h = h0*g**np.arange(N); e = np.r_[0, np.cumsum(h)]; c = (e[1:]+e[:-1])/2; X = np.meshgrid(c, c, c,
        indexing='ij'); H = np.meshgrid(h, h, h, indexing='ij'); vol = H[0]*H[1]*H[2]
    M = ((1+sum(X))**-float(deg)*vol).ravel(); ix = np.arange(N**3).reshape(N, N, N); R, S, T = [], [], []
    for ax in range(3):
        a = [slice(None)]*3; b = [slice(None)]*3; a[ax] = slice(0, -1); b[ax] = slice(1,
            None); a, b = tuple(a), tuple(b); g3 = [c, c, c]; g3[ax] = e[1:-1]
        k = (vol[a]/H[ax][a]*(1+sum(np.meshgrid(*g3,
            indexing='ij')))**-float(deg)/(X[ax][b]-X[ax][a])).ravel(); i, j = ix[a].ravel(), ix[b].ravel(); R += [i,
                j, i, j]; S += [j, i, i, j]; T += [-k, -k, k, k]
    L = sp.csr_matrix((np.concatenate(T), (np.concatenate(R), np.concatenate(S))), shape=(N**3,
        )*2); u = np.zeros(N**3); u[0] = 1/M[0]; t = 0; dt = tmin/20; ga = 1-.5**.5; ts, Ks = [], []
    while t < tmax:
        A = (sp.diags(M)+ga*dt*L).tocsr(); P = sp.diags(1/A.diagonal()); v, _ = cg(A, M*u, x0=u, rtol=1e-9, M=P,
            maxiter=3000); u, _ = cg(A, M*(u+(1-ga)/ga*(v-u)), x0=v, rtol=1e-9, M=P, maxiter=3000)
        t += dt; ts.append(t); Ks.append(u[0]/8); dt = max(dt, (fac-1)*t)
    return np.array(ts), np.array(Ks)
def spread(q):
    t, K = V['hk_t'], V['hk_K']; s = lambda x: (4*PI*x)**-1.5*(1+3*np.sqrt(PI*x))**3; k = np.exp(np.interp(np.log(q),
        np.log(t), np.log(K))); c = np.interp(1e-3, t, K)/s(1e-3)
    return np.where(q < 1e-3, s(q)*(1+(c-1)*np.sqrt(q/1e-3)), np.where(q > 15, 7.5, k))
_lt = np.linspace(np.log(1e-7), np.log(1e7), 6000); _t = np.exp(_lt)
def phi(r, force=False):
    """a plain field's height at r along the walls' crossing, l far longer than a (a = 1); force: -r times its slope"""
    f = (4*PI*_t)**-2*np.exp(-r*r/4/_t)*(1. if MUT == 'flat8' else 1.)*spread(_t)*_t*((r*r/2/_t) if force
        else 1); return float(np.trapezoid(f, _lt))
eight = lambda r: 3/(16*PI**3*r**5); five = lambda r: 7.5/(4*PI**2*r*r)
def end(x, tens, force=False):
    """where the Planck length read at r is r itself, in grains; x: a wall's reach in grains"""
    return x*brentq(lambda r: x**-6*tens*4*PI*r*phi(r, force)-r*r, .01, 3)
def c04():
    """the crossing by a second, coarser grid; close in the pull is the eight-law's times 1 + 6 r/a; the walls' room
    is 2/15"""
    t, K = cross(deg=6 if not m('c04') else 5); f = lambda q: np.interp(np.log(q), np.log(t),
        np.log(K))-np.log(spread(np.array(q)))
    return all(abs(f(q)) < .035 for q in (.01, .1, 1., 10.)) and near((phi(.01)/eight(.01)-1)/.01, 6,
        .03) and near(spread(np.array(20.)), 7.5)
def c05():
    """'0.71 grains, whatever l and a are' is the eight-law alone. With the walls: 0.85 to 0.89 grains (walls 3.43),
    1.09 to 1.16 (walls 1.73)
    by energy; 1.12 to 1.17, 1.42 to 1.50 by force"""
    o = [end(x, T, F) for F in (False, True) for x in (3.43, 1.73) for T in (4/3, 5/3)]; w = (.851, .892, 1.092,
        1.155, 1.116, 1.169, 1.418, 1.499)
    plain = (7.5*5/(4*PI**2)*2/15)**(1/6) if not m('c05') else 1.
    return near(plain, .7087) and all(near(a, b, 4e-3) for a, b in zip(o, w)) and o[2] > 1.2*o[0]
def c06():
    """the five-law from l down to the walls: 1.13 of it at 2 a, 1.49 at a, 2.65 at half a"""
    v = [phi(r)/five(r) for r in (2., 1., .51)]; return all(near(a, b, 5e-3) for a, b in zip(v, (1.135, 1.485,
        2.651) if not m('c06') else (1, 1, 1)))
# ---- the tie, time
def c07():
    """powers in the tie's table"""
    def A(l, a, g): lp2 = 7.5*g**6/(l*a**3); s = 3/(4*PI*lp2*l*l); return np.log([lp2, lp2**.5, l/lp2**.5, s, s**.5])
    s = 1.3; b = A(3, .7, .4); f = lambda *q: (A(*q)-b)/math.log(s)
    return (np.allclose(f(3*s, .7, .4), (-1, -.5, 1.5, -1, -.5)) and np.allclose(f(3*s, .7*s, .4), (-4, -2, 3, 2,
        1)) and np.allclose(f(3*s, .7*s, .4*s), (2, 1, 0, -4, -2))
            and np.allclose(f(3, .7*s, .4 if not m('c07') else .4*s), (-3, -1.5, 1.5, 3, 1.5)))
def turn(y, w=1/3):
    """our plane's turn over 1/l, along our three ways and along time; y: weight over push, w: pressure over weight
    (Einstein's law for a sheet)"""
    Tt, Ts = -(1+y), -1+w*y; S = Tt+3*Ts; return 3*Ts-S, 3*Tt-S
room = lambda x: math.sqrt(1+x*x)-x*x*math.asinh(1/x)
def c08():
    """when a hot sky weighed as much as our push: the turn 2/l along our three ways, but -2/l along time; the bulk's
    own bend stood. The long waves'
    room 0.352, the Planck length 1.69; c/H was 0.58 l: every look was a near one"""
    a, b = turn(1.) if not m('c08') else (2., 2.); x = math.sqrt((1+1)**2-1); return near(a, 2) and near(b,
        -2) and near(room(x), .3521) and near(room(x)**-.5, 1.685) and near(1/x, .577) and near(turn(1., -1.)[1], 2)
def c09():
    """a hole in the bulk below us, or matter gone from our plane, changes our sky's pace, not the turn: root(bend +
    pace^2 - hole) = 1 + y"""
    ok = True
    for y in (.01, 1.):
        for hole in (0., .3, 2.): h2 = (1+y)**2-1+hole; ok &= near(math.sqrt(1+h2-(hole if not m('c09') else 0)),
            turn(y)[0], 1e-12)
    return ok
def c10():
    """within 1 in 100 by 7e-18; 1.2e-13 s; heat 546; 4.3 TeV; push's own share 8e-72; 2e-63; a wall's slip 5e-35 to
    8e-34; 1.4e-40 to 2.1e-39"""
    t = [(math.sqrt(201)-1)/4*l/C for l in ELL]; pu = [3*C**4/(4*PI*G*l*l) for l in ELL]; T = [(p*30/PI**2/106.75*(HB
        *C)**3)**.25/EV/1e12 for p in pu]
    s = [.69*(H0*l/C)**2/2*(1 if not m('c10') else 2) for l in ELL]; e = [(w*(LP*LP*l)**(1/3))**2/3/l/l for l in ELL
        for w in WALL]
    return all(near(a, b, .02) for a, b in zip(t+T+s+e, (7.33e-18, 1.166e-13, 546, 4.33, 8.1e-72, 2.06e-63, 5.47e-35,
        8.41e-34, 1.37e-40, 2.1e-39)))
def c11():
    """the Moon: 2.4e-14 a year, 3.3e-4 since the start, one number on both pages; the newest clocks: 6.8e-19 a year,
    9e-9 (the law's page has older ones: 3.2e-18, 4e-8)"""
    age = 1.38e10; a = (5.0+2*9.6)*1e-15; b = (1.8+2*2.5)*1e-19; o = (1.0+2*1.1)*1e-18; return near(a*age, 3.34e-4,
        .01) and near(b*age, 9.4e-9, .01) and near(o*age if not m('c11') else b*age, 4.4e-8, .01)
def c12():
    """the hint as it stands now, 0.57 in 100, is 190,000 times what the depth gives at 5 cm (0.8 would be 270,000)"""
    f = 2/3*(ELL[1]/.05)**2; return near((.0057 if not m('c12') else .008)/f, 1.9e5, .02) and near(.008/f, 2.67e5, .02)
# ---- own fit
class Fit:
    def __init__(s):
        import check_fit_927 as Q; s.Q = Q; s.T = {k: Q.tab(k) for k in ('pl', 'ac', 'sp', 'co', 'le',
            'ba')}; s.d, c = Q.desi(); s.iB = np.linalg.inv(c); s.iL = np.linalg.inv(Q.Z['lC'])*363/399.
        n = np.zeros((196,
            196)); n[np.triu_indices(196)] = V['NS']; s.NS = n+n.T-np.diag(np.diag(
                n)); s.sN, s.aN, s.W, s.memo = np.repeat([0, 1, 2], Q.Z['sn']), np.repeat([0, 1, 2], 45), {}, {}
    def w(s, cut):
        if cut not in s.W: a, b = s.Q.mpl(cut), s.Q.mac(cut); s.W[cut] = a, np.linalg.inv(s.Q.PC[np.ix_(a,
            a)]), b, np.linalg.inv(s.Q.AC[np.ix_(b, b)])
        return s.W[cut]
    def chi(s, x, X, k, cut, use, pole):
        Q = s.Q; f = Q.mono(x)[0]; t = lambda q: f@s.T[q]+(X*V[k+'_'+q][0]+X*X/2*V[k+'_'+q][1] if k
            else 0.); a, A, b, B = s.w(cut); r = (t('pl')/x[11]**2-Q.Z['pd'])[a]; o = r@A@r; r = (t('ac')/x[11]**2
                /x[12]**s.aN-Q.Z['ad'])[b]; o += r@B@r
        if pole: r = t('sp')/x[13]**2/x[14]**s.sN-Q.Z['sd']; o += r@s.NS@r+((x[13]-1)/.0036)**2
        o += Q.wide(t('co')/x[11]**2)-Q.W0+((x[11]-1)/.003)**2+Q.fogdata(x)
        if 'ba' in use: r = t('ba')-s.d; o += r@s.iB@r
        if 'le' in use: r = t('le')-Q.Z['ld']; o += r@s.iL@r
        return o
    def go(s, k, cut='low', use=(), pole=True):
        """steps on own differences; x (G at the parting over G here, less 1) free along slide k"""
        key = (k, cut, use, pole)
        if key in s.memo: return s.memo[key]
        Q = s.Q; c = Q.LOW if cut == 'low' else Q.HIGH; on = [0, 1, 2, 3, 4, 5, 11, 12]+([13,
            14] if pole else []); n = len(on)+bool(k); u = np.zeros(n); h = .2; I = np.eye(n)
        def f(u): y = Q.X0.copy(); y[on] += u[:len(on)]*Q.SC[on]; return s.chi(y, u[-1]*.01 if k else 0., k, c, use,
            pole)
        for _ in range(8):
            F = f(u); p = np.array([f(u+h*e) for e in I]); d = np.array([f(u-h*e) for e in I]); g = (p
                -d)/2/h; H = np.diag((p+d-2*F)/h/h)
            for i in range(n):
                for j in range(i): H[i, j] = H[j,
                    i] = (f(u+h*(I[i]+I[j]))+f(u-h*(I[i]+I[j]))-p[i]-d[i]-p[j]-d[j]+2*F)/2/h/h
            st = -np.linalg.solve(H, g)
            if -g@st/2 < 1e-4: break
            u = u+st
        s.memo[key] = r = (f(u), u[-1] if k else 0., math.sqrt(np.linalg.inv(H/2)[-1, -1]) if k else 0.); return r
_F = []
def FI():
    if not _F: _F.append(Fit())
    return _F[0]
ALL = ('ba', 'le')
def alone(d, iB):
    """the galaxy distances by themselves under the plain law: two numbers"""
    from scipy.optimize import minimize
    zs = (.295, .51, .706, .934, 1.321, 1.484, 2.33)
    def f(q):
        E = lambda z: (q[0]*(1+z)**3+1-q[0])**.5; o = []
        for i, z in enumerate(zs): a = quad(lambda t: 1/E(t), 0,
            z)[0]/q[1]; b = 1/E(z)/q[1]; o += [(z*a*a*b)**(1/3)] if i == 0 else [a, b]
        r = np.array(o)-d; return r@iB@r
    return minimize(f, [.3, .0333], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-6)).fun
err2 = lambda v: float(norm.isf(c2.sf(v, 2)/2))
def strain(k, cut):
    """how much dearer light and distances are together than each by itself; two numbers bind them"""
    F = FI(); return F.go(k, cut, ('ba',))[0]-F.go(k, cut)[0]-alone(F.d, F.iB)
def c13():
    """own sky code patch, second likelihood: stopped long ago +0.53(0.57), +0.53(0.56); evenly in size +0.44(0.60);
    evenly in time -2.1(1.3)"""
    F = FI(); a, b, s, t = F.go('s30', 'low', ALL), F.go('s30', 'high', ALL), F.go('size', 'low', ALL), F.go('time',
        'low', ALL); q = 1 if not m('c13') else 2
    return near(a[1]*q, .53, .04) and near(a[2], .57, .03) and near(b[1], .53, .04) and near(b[2], .56,
        .03) and near(s[1], .44, .04) and near(t[1], -2.12, .02) and near(t[2], 1.29, .02)
def c14():
    """light alone asks -2.8(1.0) with a gain of 7.2 (low cut), -3.0(0.9) with 9.5 (high cut), over 3 errors; the
    page prints only the first"""
    F = FI(); o = []
    for cut in ('low', 'high'): r = F.go('s30', cut); o += [r[1], r[2], F.go(None, cut)[0]-r[0]]
    return all(near(a, b, .02) for a, b in zip(o, (-2.77, .98, 7.2, -3.04, .93, 9.5) if not m('c14') else (2.77, .98,
        7.2, 3.04, .93, 9.5)))
def c15():
    """light against distances: chi-square up by 13.1; 17.4 for two numbers, 3.2; 3.8 errors, where the plain law has
    6.3; 8.5, 2.0; 2.5"""
    o = [strain(k, c) for k in ('s30', None) for c in ('low',
        'high')]; e = [err2(v) if not m('c15') else math.sqrt(v) for v in o]
    return all(near(a, b, .02) for a, b in zip(o, (13.1, 17.4, 6.3, 8.5))) and all(abs(a-b) < .06 for a, b in zip(e,
        (3.2, 3.8, 2.0, 2.5)))
def c16():
    """their 'distances alone' takes one error's weight from the other: 4.0 errors apart, more than the whole
    chi-square has room for (root of 13.1 is 3.6);
    and for the slide even in time it gives a G over six times ours"""
    F = FI(); o = []
    for k in ('s30', 'time'): a, b = F.go(k), F.go(k, 'low', ('ba',
        )); w = b[2]**-2-a[2]**-2; x = (b[1]*b[2]**-2-a[1]*a[2]**-2)/w; o += [x, abs(x-a[1])/math.hypot(abs(w)**-.5,
            a[2])]
    lim = math.sqrt(strain('s30', 'low')) if not m('c16') else 9.; return near(o[1], 4.04,
        .02) and o[1] > lim and abs(o[2]) > 400
def widened():
    """errors widened by the root of (chi-square over numbers), as print's particle tables do for data that disagree"""
    a = FI().go('s30', 'low', ALL); s = math.sqrt(strain('s30',
        'low')/2); return s, (a[1]-2*s*a[2])/100, (a[1]+2*s*a[2])/100
def c17():
    """if the strain isn't luck: errors 2.6 times wider, x from -2.4 to +3.4 in 100, so l up to 3.3 shorter or 2.5
    longer; light alone: 0.8 to 5 longer"""
    s, lo, hi = widened(); s = s if not m('c17') else 1.; r = FI().go('s30'); L = [100*(1/(1+(r[1]+q*2*r[2])/100)-1)
        for q in (1, -1)]
    return near(s, 2.56, .01) and near(100*(1/(1+hi)-1), -3.3, .03) and near(100*(1/(1+lo)-1), 2.5,
        .04) and near(L[0], .8, .05) and near(L[1], 5., .02)
def c18():
    """without the South Pole +0.35(0.59); back at half our age -3.9(1.3), gain 8.6: theirs come back too"""
    F = FI(); a = F.go('s30', 'low', ALL, False); b = F.go('s1', 'low', ALL); return near(a[1], .35,
        .06) and near(b[1], -3.86, .02) and near(F.go(None, 'low', ALL)[0]-b[0], 8.6 if not m('c18') else .3, .03)
def c19():
    """my own patch of the sky code against theirs: today's pace moves by 149 x for a slide that stopped at z = 30
    (theirs 147), by 4.1 x for one G for the
    whole sky (theirs 3.3; other centre); the second distance by -16.4 x (theirs -16.4)"""
    b, p, q = V['b_H'], V['whole_H'], V['s30_H']; return near(b[0], 67.564, 1e-3) and near(p[0][0], 4.07,
        .02) and near(q[0][0], 148.7, .01) and near(V['s30_ba'][0][1] if not m('c19') else 0, -16.38, .01)
def lean(p): r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True,
    timeout=55); return r.returncode == 0 and 'sorry' not in r.stdout
def c20():
    """CheckSlide934.lean passes"""
    s = open(os.path.join(HERE, 'CheckSlide934.lean')).read()
    if m('c20'): s = s.replace('k = P - 2 * W - 3 * p := by omega', 'k = P + W := by omega')
    with tempfile.TemporaryDirectory() as d: p = os.path.join(d, 'x.lean'); open(p, 'w').write(s); return lean(p)
CH = [globals()['c%02d' % i] for i in range(1, 21)]
BROKEN = [('G r ∣ T', 'G r ≤ T'), ('total j n = j n - j 0', 'total j n = j n'), ('k = P + W := by',
    'k = P - W := by'), ('k = P - 2 * W - 3 * p := by', 'k = P + W := by'), ('= -(2 * P) := by', '= 2 * P := by'),
          ('(hK : K\' = K) ', ''), ('(hs : w\' ≠ w) : K\' ≠ K', '(hs : w\' ≠ w) : K\' = K'),
              ('(hl : 0 < l) : l\' < l', '(hl : 0 < l) : l < l\'')]
def leans():
    s = open(os.path.join(HERE, 'CheckSlide934.lean')).read(); n = 0
    with tempfile.TemporaryDirectory() as d:
        for i, (a, b) in enumerate(BROKEN): assert s.count(a) == 1, a; p = os.path.join(d, 'b%d.lean' % i); open(p,
            'w').write(s.replace(a, b)); n += not lean(p)
    print('Lean passes:', lean(os.path.join(HERE, 'CheckSlide934.lean')), '; broken copies refused: %d of %d' % (n,
        len(BROKEN))); return n == len(BROKEN)
def folder(name):
    for p in (D68, HERE):
        if os.path.exists(os.path.join(p, name)): return os.path.join(p, name)
def words():
    page = open(os.path.join(HERE, '..',
        'CHECK-SLIDE-934.md')).read(); L = page.rstrip('\n').split('\n'); long_ = [i+1 for i,
            s in enumerate(L) if len(s) > 121 and not s.startswith('|')]; bad = n = 0
    for s in L:
        q = re.match(r'\| \*\*In `([^`]+)`:\*\* \|', s)
        if not q: continue
        t = ' '.join(open(folder(q.group(1))).read().split())
        for old in re.findall(r'«([^«»]*)» →', s):
            old = ' '.join(old.replace('⏎', ' ').replace('¦', '|').split()); n += 1; k = t.count(old)
            if k > 1: bad += 1; print('stands %d times in %s: %s' % (k, q.group(1), old[:90]))
    last = page[page.rindex('**For M, in plain words.**'):].replace('**For M, in plain words.**',
        ''); w = len(last.split()); flat = re.sub(r'\s+', ' ', page.replace('*', ''))
    F = FI(); s, lo, hi = widened(); num = [('1.09 to 1.16', [end(1.73, T) for T in (4/3, 5/3)]), ('0.85 to 0.89',
        [end(3.43, T) for T in (4/3, 5/3)]), ('1.12 to 1.50', [end(3.43, 4/3, True), end(1.73, 5/3, True)]),
            ('0.84; 0.68', [filled(1), filled(1, True)]), ('1.05; 1.11', [strength(1)*filled(1), strength(1,
                True)*filled(1, True)]),
        ('13.1; 17.4', [strain('s30', c) for c in ('low', 'high')]), ('6.3; 8.5', [strain(None, c) for c in ('low',
            'high')]), ('3.2 and 3.8', [err2(strain('s30', c)) for c in ('low', 'high')]), ('2.0 and 2.5',
                [err2(strain(None, c)) for c in ('low', 'high')]), ('+0.53(0.57)', F.go('s30', 'low', ALL)[1:]),
                    ('+0.53(0.56)', F.go('s30', 'high', ALL)[1:]),
        ('+0.44(0.60)', F.go('size', 'low', ALL)[1:]), ('−2.1(1.3)', F.go('time', 'low', ALL)[1:]), ('−2.8(1.0)',
            F.go('s30')[1:]), ('−3.0(0.9)', F.go('s30', 'high')[1:]), ('+0.35(0.59)', F.go('s30', 'low', ALL,
                False)[1:]), ('2.6 times', [s]), ('190,000', [.0057/(2/3*(ELL[1]/.05)**2)]), ('7e-19', [6.8e-19]),
                    ('9e-9', [6.8e-19*1.38e10])]
    for t, v in num:
        a = [float(x.replace('−', '-')) for x in re.findall(r'[−-]?\d[\d.]*(?:e-?\d+)?', t.replace(',', ''))]
        if t not in flat: bad += 1; print('not on the page:', t)
        elif len(a) != len(v) or any(abs(x-y) > .06*abs(y) for x, y in zip(a, v)): bad += 1; print("doesn't fit:", t, v)
    print('%d old quotes, %d numbers, %d bad; %d lines, too long %s; last part %d words' % (n, len(num), bad, len(L),
        long_, w)); return not bad and not long_ and len(L) <= 175 and w <= 150
def main():
    global MUT; a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == '--selftest': r = [(f.__name__, bool(f())) for f in CH]; [print(n, 'ok' if v else 'FAILS') for n,
        v in r]; print('%d of %d' % (sum(v for _, v in r), len(r))); return all(v for _, v in r)
    if a == '--mutants':
        k = 0
        for f in CH:
            MUT = f.__name__
            try: v = bool(f())
            except Exception: v = False
            k += not v; v and print('NOT CAUGHT', MUT)
        print('broken copies caught: %d of %d' % (k, len(CH))); return k == len(CH)
    if a == '--words': return words()
    if a == '--lean': return leans()
    for f in CH: print(f.__name__, ' '.join(f.__doc__.split()))
    return True
if __name__ == '__main__': sys.exit(0 if main() else 1)
