#!/usr/bin/env python3
"""check_seems_920.py: the second reader's own checks on the two pages of item 920. numpy; Lean core if it is there.
  python3 check_seems_920.py            prints the numbers      --selftest  checks them (k01 to k19)
  python3 check_seems_920.py --mutants  breaks each check once and asks that it fails
check_seems_920.npz: sky spectra by the open code CAMB 2.0.5, own steps: ring angle held, two-sided."""
import sys, os, re, glob, math, random, subprocess, tempfile
from fractions import Fraction as Fr
import numpy as np
from lightline import unlit  # the line of item 1033 at the head of a page is not counted
HERE = os.path.dirname(os.path.abspath(__file__)); LEAN = '/root/sci/bin/lean/lean'
REC = os.path.join(HERE, '..', 'M-RULINGS-2026-10-03.md')
BUG = None
def bad(n): return BUG == n
near = lambda a, b, e: abs(a - b) <= e * abs(b)
WB, WC, WR = 0.02237, 0.1177, 2.4728e-5 * (1 + 0.22710732 * 3.044); WM = WB + WC; h = 0.6831; WL = h * h - WM - WR
GOAL = 0.0080; FL = 1090.
_x = np.linspace(-9, 9, 3601); _w = np.exp(-_x * _x / 2); _w /= _w.sum()                # a bell, by plain steps

# ---- 1. the theorem
def k01():
    """share x weight - pace^2 = every pair once, shares times difference squared (exact fractions, 300 lists); the
    sign; then what turns it: a sky bent
    outward that isn't counted, and shares below nought. Returns misses, wrong signs, lack of the two counter-examples"""
    rnd = random.Random(920); miss = wrong = 0
    for _ in range(300):
        n = rnd.randint(2, 7); w = [Fr(rnd.randint(1, 20)) for _ in range(n)]; u = [Fr(rnd.randint(1, 60),
            rnd.randint(1, 9)) for _ in range(n)]
        S, P, W = sum(w), sum(a * b for a, b in zip(w, u)), sum(a * b * b for a, b in zip(w, u))
        L = sum(w[i] * w[j] * (u[i] - u[j])**2 for i in range(n) for j in range(i)); miss += (S * W - P * P != L * (1
            if not bad('k01') else 2)); wrong += (P * P > S * W)
    # skies (pace 1, flat; pace 2, bent, weight 3); shares 3 and -1
    bend = 2 * (1 + 3) - (1 + 2)**2; unfair = (3 - 1) * (3 - 4) - (3 - 2)**2
    return miss, wrong, bend, unfair
def k02():
    ("the sign hangs on which mean is read off: pace as mean of paces, weight as power mean q of weights. q = 1: "
     "weaker; q = 1/2: nought; q = 0 or -1/3 (by lengths): stronger")
    r = np.exp(0.18 * _x); M = lambda q: np.exp(np.sum(_w * np.log(r))) if q == 0 else np.sum(_w * r**q)**(1 / q)
    return [1 - M(.5) / M(q if not bad('k02') else 1) for q in (1, .5, 0, -1 / 3)]
def pace2(z, r=1.): return WM * r * (1 + z)**3 + WR * (1 + z)**4 + WL
def lk(s, z): r = pace2(z, np.exp(s * _x)); return 1 - np.sum(_w * np.sqrt(r))**2 / np.sum(_w * r)
def k03():
    ("our sky with matter, light and dark energy, looked at when equally warm: spread of matter per heat that "
     "gives 0.8 in 100 at first light; spread of pace; lack at 3 minutes, first light, 1 + z = 11, now")
    a, b = .01, 1.
    for _ in range(60): c = (a + b) / 2; a, b = (c, b) if lk(c, FL) < GOAL else (a, c)
    s = a * (1 if not bad('k03') else 2); r = pace2(FL,
        np.exp(s * _x)); p = np.sqrt(r); m = np.sum(_w * p); return s, math.sqrt(np.sum(_w * (p - m)**2)) / m, [lk(s,
            z) for z in (1e9, FL, 10, 0)]
def k04():
    """pull instead of pace, same skies: (i) mean braking over mean (weight + 3 push): nought (straight); (ii) pull
    between clumps, mean(weight x clump) over
    mean x mean, clump = 1 + 1.5 matter/heat (print's law): first light, 1 + z = 11. Above 1 = seems STRONGER"""
    s = k03()[0] if not bad('k03') else .236; r = np.exp(s * _x); br = np.sum(_w * (WM * r * 1331 / 2 + WR * 11**4
        - WL)) / ((WM * np.sum(_w * r)) * 1331 / 2 + WR * 11**4 - WL)
    f = lambda z: (lambda y: np.sum(_w * r * (1 + 1.5 * y * r)) / np.sum(_w * r) / np.sum(_w * (1 + 1.5 * y * r)))(WM
        / WR / (1 + z))
    return br - 1, f(FL) - 1, f(10) - 1 if not bad('k04') else 1 - f(10)
def k05():
    """print's law 2302.05873 eq 25 redone by separate places (each keeps its law; d = its length off at one warmth,
    weighed by room): coefficient if the mean is
    nought in conformal time (print's choice), if in ln length; and the lack against the MEAN WEIGHT of the same
    places; then the two pages' spreads in each other's words"""
    X, W = np.polynomial.hermite_e.hermegauss(60); W = W / W.sum(); s = 1e-3; out = []
    for w in (0., 1 / 3):
        k = 1.5 * (1 + w); al = 2 / (3 * w + 1); row = []
        for m in ((s * s / (2 * al)) if not bad('k05') else 0, 0.):
            d = s * X + m; r = W * np.exp(3 * d); r = r / r.sum(); H = np.exp(-k * d); row.append((1 - np.sum(r * H))
                / s**2)
        out.append(row + [(1 - np.sum(r * H)**2 / np.sum(r * H * H)) / s**2])
    warm = math.sqrt(GOAL / 2.25); pr = math.sqrt((1 - math.sqrt(1 - GOAL)) / 3.75)
    # asked: warmth, pace; print's 3.3 in 100: as pace, and its lack
    return out, warm, 1.5 * warm, pr, 1.5 * pr, 2.25 * pr * pr
def k06():
    ("one sky from inside: a packet of paces still lacks s^2; the least s by push and place for a sky of dust, "
     "s^2 = hbar/(4 E t), E = weight inside c/H: lack now, at first light")
    k = np.linspace(1, 5,
        4001); a = np.exp(-(k - 3)**2 / (2 * .3**2)); a /= a.sum(); num = 1 - np.sum(a * k)**2 / np.sum(a * k
            * k); law = .09 / 9.09
    out = []
    for z in (0., FL):
        H = h * 1e5 / 3.0856776e22 * math.sqrt(pace2(z) / h / h); E = 2.99792458e8**5 / (2 * 6.6743e-11
            * H); out.append(1.054571817e-34 / (4 * E * 2 / (3 * H)))
    return num / law, out[0] if not bad('k06') else 0., out[1]
def k07():
    ("one gravity for all skies at once (the only worked law in which one inside feels a mean): pace^2 = mean "
     "weight, so no lack; clumps of 100 unlike skies pull as 1/sqrt(100)")
    rng = np.random.default_rng(7); d = .3 * rng.standard_normal((100, 5000)); one = d.mean(0); rho = np.mean(1 + d,
        1); return 1 - rho.mean() / rho.mean() if not bad('k07') else 1 - np.mean(np.sqrt(rho * (1 + np.linspace(-1,
            1, 100))))**2, one.std() / .3
# ---- 3. the edge
def k08():
    """heat = warmth x change of the count: count (1 + x) A/4 + B gives g = 1/(1 + x) whatever B is (integrated);
    bits asked, powers short of 403, 3e101, 4e103;
    growth of the edge since first light: a share that keeps x must grow as much"""
    R = np.exp(np.linspace(0, 12, 200001)); mid = lambda f: (f[1:] + f[:-1]) / 2
    def g(x, B): S = math.pi * R * R * (1 + x) + B * (1 if not bad('k08') else R); w = np.sum(mid(3 / (4 * math.pi
        * R**3) / (2 * math.pi * R)) * np.diff(S)); return 3 / (8 * math.pi) / w
    H = lambda z: h * 1e5 / 3.0856776e22 * math.sqrt(pace2(z) / h
        / h); lP = 1.616255e-35; A = lambda z: math.pi * (2.99792458e8 / H(z) / lP)**2 / math.log(2)
    need = .00806 * A(0); return g(.00806, 0) * 1.00806, g(0, 50.) - g(0,
        0.), need, [math.log10(need / b) for b in (403, 3e101, 4e103)], A(0) / A(FL)
def k09():
    "widest angles, down to 6 degrees: errors for 0.8 in 100 of all heights; numbers read"
    l = np.arange(2, 31); N = np.sum(2 * l + 1); return math.sqrt(N / 2) * .008 * (1 if not bad('k09') else 10), int(N)
# ---- 4, 5. the fit, with full sky spectra
P = ['ob', 'oc', 'th', 'lA', 'ns', 'tau', 'Og']; X = ['AL', 'BL', 'T2', 'nnu', 'omk', 'mnu', 'O_nnu',
    'O_omk']; LM = 3500; n = LM + 1; L = np.arange(n); L2 = L * (L + 1.)
BAO = [(7.942, .075, 0, 0, 0), (13.588, .167, 21.863, .425, -.459), (17.351, .177, 19.455, .330, -.404), (21.576,
    .152, 17.641, .193, -.416), (27.601, .318, 14.176, .221, -.434), (30.512, .760, 12.817, .516, -.5), (38.988, .531,
        8.632, .101, -.431)]
# noise in heat, in polarised light (uK'), beam ('), part of the sky, rings used
SETS = [(45, 80, 7, .6, 30, 1500), (25, 30, 1.4, .25, 1500, 2800), (8, 9, 1.2, .03, 400, 3000)]
nl = lambda w, t: (w / 60 * np.pi / 180)**2 * np.exp(np.minimum(L2 * (t / 60 * np.pi / 180 / 2.3548)**2, 60))
_c = {}
def data():
    if 'S' in _c: return _c
    z = np.load(os.path.join(HERE, 'data', 'check_seems_920.npz')); f = z['f0']; S = f[:4 * n].reshape(4,
        n); b0 = f[4 * n:4 * n + 14]
    D = np.maximum(L2, 1) * S[:3]; x = np.log(np.maximum(L, 1.)); B = np.zeros((4,
        n)); d = np.gradient(np.gradient(D[:, 2:], x[2:], axis=1), x[2:], axis=1); B[:3, 2:] = d / 2 / L2[2:]; B[:,
            :30] = 0
    J, j = [], []
    # BL: rings of unlike width, per spread^2; T2: atoms traded for dark weight, per spread^2
    for k in ['D_' + p for p in P] + X:
        if k == 'BL': J.append(B); j.append(np.zeros(14)); continue
        v = z[k if k[1] == '_' or k == 'T2' else 'X_' + k]; q = v[:4 * n].reshape(4,
            n).copy(); q[3] *= (k not in ('AL', 'T2')); J.append(q); j.append(v[4 * n:4 * n + 14])
    _c.update(S=S, b0=b0, J=np.array(J), j=np.array(j), T1=z['T1'][:4 * n].reshape(4, n), KK=L2**2 * S[3] / 4); return _c
def fish(bao=True, mp=0., tau=.0063):
    if (bao, mp) in _c: return _c[bao, mp]
    c = data(); S, J, F = c['S'], c['J'], 0
    for w, wp, t, f, lo, hi in SETS:
        T, E, C = S[0] + nl(w, t), S[1] + nl(wp, t), S[2]; s = slice(lo, hi); g = (2 * L + 1) * f
        V = np.array([[2 * T * T, 2 * C * C, 2 * T * C], [2 * C * C, 2 * E * E, 2 * E * C], [2 * T * C, 2 * E * C,
            T * E + C * C]])[:, :, s] / g[s]
        F = F + np.einsum('aml,lmk,bkl->ab', J[:, :3, s], np.linalg.inv(np.moveaxis(V, 2, 0)), J[:, :3, s],
            optimize=True)
    s = slice(2, 30); F = F + np.einsum('al,l,bl->ab', J[:, 0, s], (2 * L[s] + 1) * .4 / S[0, s]**2, J[:, 0, s]); F[5,
        5] += tau**-2
    if bao:
        for i, (_a, sm, _b, sh, r) in enumerate(BAO):
            q = c['j'][:, 2 * i:2 * i + 2]; dm, dh = c['b0'][2 * i:2 * i + 2]
            if not sh: v = (.295 * dm * dm * dh)**(1 / 3) * (2 / 3 * q[:, 0] / dm + q[:,
                1] / dh / 3); F = F + np.outer(v, v) / sm**2
            else: F = F + q @ np.linalg.inv([[sm * sm, r * sm * sh], [r * sm * sh, sh * sh]]) @ q.T
    if mp:
        W = mapw(); W = W / np.sum(W * c['KK']**2) / mp**2; k = J[:, 3] * L2**2 / 4; F = F + np.einsum('al,l,bl->ab',
            k, W, k)
    _c[bao, mp] = F; return F
def mapw(only=None):
    ("weight of the lens maps, wave by wave; own noise set by where wave and noise are alike, then to the errors "
     "in print (42, 43, 38)")
    KK = data()['KK']; W = np.zeros(n)
    for nm, f, ls, lo, hi, sn in (('P', .67, 60, 8, 400, 42), ('A', .23, 130, 40, 1300, 43), ('S', .035, 230, 24,
        2000, 38)):
        if only and nm != only: continue
        w = (2 * L[lo:hi] + 1) / 2 * f / (KK[lo:hi] + KK[ls])**2; W[lo:hi] += w * sn**2 / np.sum(w * KK[lo:hi]**2)
    return W
def out(bao, mp=0.):
    ("slope of g with each left-out thing; its own error in the plain law; what the smear number would read; "
     "error of g; error of g with the smear free")
    F = fish(bao, mp); I = np.linalg.inv(F[:7, :7]); A = I @ F[:7]; r = dict(g=math.sqrt(I[6, 6]),
        tau=-(I @ np.eye(7)[5])[6] / .0063**2); six = list(range(6)); a = 7 + X.index('AL')
    K = np.linalg.inv(F[np.ix_(six + [a], six + [a])]) @ F[six + [a]]
    for i, k in enumerate(X): q = six + [7 + i]; r[k] = A[6, 7 + i]; r['e' + k] = math.sqrt(np.linalg.inv(F[np.ix_(q,
        q)])[6, 6]); r['r' + k] = K[6, 7 + i]
    q = list(range(7)) + [a]; r['free'] = math.sqrt(np.linalg.inv(F[np.ix_(q, q)])[6, 6]); r['rOg'] = K[6, 6]; return r
def k10():
    ("own fit held against print, errors: g, light alone 0.0036, with distances 0.0025, with the map 0.0022; "
     "smear 0.033; kinds of light things 0.13; bend 0.006")
    a, b, c = out(False), out(True), out(True,
        .029); return a['g'], b['g'], c['g'], a['eAL'], a['ennu'], a['eomk'] * (1 if not bad('k10') else 9)
def k11():
    """what reads as -0.0081: extra smear (light alone; all); rings of unlike width, spread; what the smear number
    would then read; atoms traded, spread; the page's model: 0.082, 0.0079, 0.06 to 0.10"""
    a, b = out(False), out(True); f = lambda k, r: -.0081 / r[k]; s = 1 if not bad('k11') else 4
    return [f('AL', r) for r in (a, b)], [math.sqrt(f('BL', r)) * s for r in (a, b)], [1 + r['rBL'] * f('BL',
        r) for r in (a, b)], [math.sqrt(f('T2', r)) for r in (a, b)]
def k12():
    """what is measured already (READ): smear 1.079(38) against map 1.041(31), one group's fit; smear 1.063(33) in
    the hint's own data against map 1.025(17). Smear over map, error;
    errors off a plain weaker G (1.00) and off the blur (k11). The trade: print's top 0.0043 for its spread^2: the
    most of the hint it can be, in 100. And the mean of the skies of k03,
    could we see it: rings unlike by (own integral), smear number it would read, and the most lack of pace that 1.063
    + 2 x 0.033 leaves"""
    r = []; bl = k11()[2][0] if not bad('k11') else 1.1
    for s, es, m, em in ((1.079, .038, 1.041, .031), (1.063, .033, 1.025,
        .017)): q = s / m; e = q * math.hypot(es / s, em / m); r.append((q, e, (q - 1) / e,
            (bl - q) / e if not bad('k12') else 9.))
    return r, [-100 * .0043 * out(x)['T2'] for x in (False, True)], [math.sqrt(.0043), math.sqrt(.0139)], mean_rings()
def mean_rings():
    def th(r):
        z = np.expm1(np.linspace(0, math.log(1 + FL), 20001)); y = np.exp(np.linspace(math.log(1 + FL), math.log(1e8),
            20001)); I = lambda f, x: np.sum((f[1:] + f[:-1]) / 2 * np.diff(x))
        return I(1 / np.sqrt(3 * (1 + .75 * WB * r / 2.4728e-5 / y)) / np.sqrt(pace2(y - 1, r)),
            y) / I(1 / np.sqrt(pace2(z, r)), z)
    t = math.log(th(1.02) / th(.98)) / math.log(1.02
        / .98); s = k03()[0]; q = out(False)['rBL']; top = math.sqrt((.063 + .066) / q) / t; return t * s, 1 + q * (t
            * s)**2, lk(top, FL)
def k13():
    """add the lens map: part of the lack that stays if a blur made it (map known to 0.017, print's; to 0.029, which
    gives print's error of g); then print's three pairs without and with the map
    (READ, table S3): errors off for the blur (least, most) and for a plain weaker G. Scatter of nested fits:
    sqrt(e1^2 - e2^2)"""
    b = out(True); keep = [out(True, m)['BL'] / b['BL'] * (1 if not bad('k13') else 3) for m in (.017, .029)]; r = []
    for x, ex, y, ey in ((.81, .25, .73, .22), (.91, .25, .66, .22), (.76, .26, .66,
        .22)): s = math.sqrt(ex**2 - ey**2); r.append(tuple(round((y - x * q) / s,
            1) for q in keep[::-1]) + (round((y - x) / s, 1),))
    return keep, r
def Q(Lm, w, t, lo, hi, what):
    ("how a lens map (quadratic estimator, heat) answers a stretch of the pattern of size 1 on patches of wave "
     "Lm, as bend of light; or the trade of atoms")
    c = data(); C = c['S'][0]; Ct = C + nl(w, t); g = np.zeros(n); g[2:] = np.gradient(np.log(L2[2:] * C[2:]),
        np.log(L[2:])); hh = C * g if what == 'BL' else c['T1'][0]
    l1, ph = np.meshgrid(np.arange(lo, hi, 3.), np.linspace(0, 2 * np.pi, 241)[:-1],
        indexing='ij'); lx = l1 * np.cos(ph); l2 = np.sqrt(l1**2 + Lm**2 - 2 * Lm * lx); ok = (l2 >= lo) & (l2 <= hi)
    I = lambda a, q: np.interp(q, L, a); f = Lm * lx * I(C, l1) + (Lm**2 - Lm * lx) * I(C, l2); F = f / I(Ct,
        l1) / I(Ct, l2) * ok * l1
    return Lm**2 / 2 * np.sum((I(hh, l1) + I(hh, l2)) / 2 * F) / np.sum(f * F)
def k14():
    """does a lens map see no blur? Its answer to a patch-wide stretch, at waves 10, 60, 100; errors at which patches
    over 2 degrees wide with the spread of k11 would show in two maps (all sizes alike;
    as 1/L^2), stretch and trade; and the same for print's top 0.0043 (2 errors there)"""
    Ls = [10., 60., 100.]; q = {(m, k): [Q(l, *a, k) for l in Ls] for m, a in (('P', (45, 7, 100, 2048)), ('A', (25,
        1.4, 600, 3000))) for k in ('BL', 'T2')}
    def seen(var, k, tilt):
        s = np.zeros(n); r = slice(2, 101); s[r] = 1. / L[r]**tilt; s *= var * 4 * np.pi / np.sum((2 * L + 1) * s)
        return math.sqrt(sum(np.sum(mapw(m) * (np.interp(L, Ls, q[m, k])**2 * s)**2) for m in 'PA'))
    v = k11()[1][1]**2 if not bad('k11') else 7e-5; t = k11()[3][1]**2; o = 1 if not bad('k14') else 0
    return [x * o for x in q['P', 'BL']], [seen(v, 'BL', i) * o for i in (0, 2)], [seen(t, 'T2', i) for i in (0,
        2)], seen(.0043, 'T2', 2)
def k15():
    """fewer light things, a bend outward: slope of g, light alone and all, own steps (ring angle held, two-sided);
    by the page's step (one-sided, pace held); its numbers 0.0257, 0.0147; 0.22, -1.51.
    Then what 2.82 kinds, 0.0027 of bend, a hole's 0.17 kinds, and 0.8 in 100 of weight as heavier neutrinos (hardly
    clumps) read as, in 100"""
    a, b = out(False), out(True); s = 1 if not bad('k15') else 2; return (a['nnu'] * s, b['nnu']), (a['O_nnu'],
        b['O_nnu']), (a['omk'], b['omk']), (a['O_omk'], b['O_omk']), (-22.4 * a['nnu'], -22.4 * b['nnu'],
            .27 * a['omk'], .27 * b['omk'], 17 * a['nnu'], 17 * b['nnu'], 100 * .107 * a['mnu'], 100 * .107 * b['mnu'])
def k16():
    """fog: slope of g if the widest polarised waves read the fog too low; what 0.074 for 0.060 is worth (of the
    0.8), what 0.09 is; the fog that would make all of it; error of g when the smear is free over its error, without
    and with the lens map; that last error"""
    b, m = out(True), out(True,
        .029); t = b['tau'] * (1 if not bad('k16')
            else 5); return t, 100 * .014 * t, 100 * .03 * t, .060 - .0081 / t, b['free'] / b['g'], m['free'] / m[
                'g'], m['free']
def k17():
    ("a loose neighbour with only a part f of all matter: ours feels f/3 more: f for 0.8 in 100; its own pull on "
     "itself by the Sun's bound, in units of all matter's; and the page's 1/9")
    f = 3 * GOAL; x11 = 1.25e-5; x22 = 1 / 9 / x11 * (1 if not bad('k17') else 1e-4); return f, f * x22, x11 * x22
def lean(src):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 't.lean'); open(p, 'w', encoding='utf8').write(src); r = subprocess.run([LEAN, p],
            capture_output=True, text=True); return r.returncode == 0 and 'sorryAx' not in r.stdout
SWAP = [('lack l - share l * bend l', 'lack l + share l * bend l'), ('(hb : bend l ≤ 0)', '(hb : 0 ≤ bend l)'),
    ('(1, 2, 1)] < pace', '(1, 2, 0)] < pace'), ('(-1, 2, 0)] < pace', '(1, 2, 0)] < pace'),
        ('braking b l = b * weight l', 'braking b l = b * pace l'), ('(hd : d ≤ e)', '(hd : e ≤ d)'), ('= (C - A) * '
            '(1 + x)', '= (C - A) * (1 + x) + B')]
def k18():
    "the steps that are algebra, by Lean core; seven broken copies refused"
    if not os.path.exists(LEAN): return None
    s = open(os.path.join(HERE, 'CheckSeems920.lean'), encoding='utf8').read();
    def swap(a, b):                               # the old words, however the lines are broken
        u, n = re.subn(r'\s+'.join(re.escape(w) for w in a.split()), lambda _: b, s); return u if n else s
    ok = lean(s if not bad('k18') else swap(*SWAP[0]))
    return ok, sum(not lean(swap(a, b)) for a, b in SWAP)
def k19():
    "own page: lines, lengths, words for M; every old text of 'Words to change' is gone from its page, or stands once"
    p = os.path.join(HERE, "..", 'CHECK-SEEMS-920.md')
    if not os.path.exists(p): return None
    t = unlit(open(p, encoding='utf8').read()); ln = t.rstrip('\n').split('\n'); miss = []; k = 0
    for row in ln:
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \|', row)
        if not m: continue
        src = ' '.join(unlit(open(os.path.join(HERE, '..', m[1]), encoding='utf8').read()).split())     # gone, or once
        for a, b in re.findall(r'«([^«»]*)» → «([^«»]*)»', row.replace('¦',
            '|')): k += 1; miss += [a] if src.count(' '.join(a.split())) > 1 or a == b else []
    last = t.split('**For M, in plain words.**')[-1].split(); word = [w for w in ('at rest', 'motionless',
        'undisturbed') if w in t]
    return len(ln), max(len(x) for x in ln
        if not x.startswith('| **In `')), k, miss if not bad('k19') else ['x'], len(last), word
CHECKS = {
    'k01': lambda r: r == (0, 0, -1, -3),
    'k02': lambda r: r[0] > 0 and abs(r[1]) < 1e-12 and r[2] < 0 and r[3] < r[2],
    'k03': lambda r: near(r[0], .236, .02) and near(r[1], .0898, .01) and r[2][0] < 1e-10 and near(r[2][1], .008,
        1e-3) and near(r[2][2], .0137, .03) and near(r[2][3], .00134, .05),
    'k04': lambda r: abs(r[0]) < 1e-12 and .03 < r[1] < .06 and .05 < r[2] < .065,
    'k05': lambda r: near(r[0][0][0], 15 / 4, 1e-4) and near(r[0][1][0], 5, 1e-4) and near(r[0][0][1], 27 / 8,
        1e-4) and near(r[0][0][2], 9 / 4, 1e-4) and near(r[0][1][2], 4, 1e-4) and near(r[1], .0596,
            .01) and near(r[2], .0894, .01) and near(r[3], .0327, .01) and near(r[4], .049, .01),
    'k06': lambda r: near(r[0], 1, 1e-3) and 5e-123 < r[1] < 2e-122 and 2e-114 < r[2] < 1e-113,
    'k07': lambda r: abs(r[0]) < 1e-12 and near(r[1], .1, .05),
    'k08': lambda r: near(r[0], 1, 1e-6) and abs(r[1]) < 1e-12 and near(r[2], 2.6e120, .03) and near(r[3][1], 18.9,
        .01) and near(r[3][2], 16.8, .01) and 3e8 < r[4] < 6e8,
    'k09': lambda r: near(r[0], .175, .01) and r[1] == 957,
    'k10': lambda r: near(r[0], .0036, .1) and near(r[1], .0025, .1) and near(r[2], .0022, .1) and near(r[3], .033,
        .1) and near(r[4], .13, .2) and near(r[5], .006, .3),
    'k11': lambda r: all(.08 < x < .12 for x in r[0]) and all(.0075 < x < .0095 for x in r[1]) and all(1.08 < x <
        1.13 for x in r[2]) and all(.105 < x < .135 for x in r[3]),
    'k12': lambda r: all(1.03 < x[0] < 1.045 and x[2] < 1.2 and 1 < x[3] < 2.2 for x in r[0]) and all(.2 < x < .3
        for x in r[1]) and near(r[2][0], .0656, .01) and near(r[3][0], .021,
            .1) and 1.4 < r[3][1] < 1.8 and .001 < r[3][2] < .002,
    'k13': lambda r: .3 < r[0][0] < .45 and .55 < r[0][1] < .7 and all(x[2] > -2.3 for x in r[1]) and max(x[1] for x
        in r[1]) > 3,
    'k14': lambda r: near(r[0][0], .52,
        .05) and all(2 < x < 5 for x in r[1]) and all(4 < x < 8 for x in r[2]) and 1.5 < r[3] < 2.5,
    'k15': lambda r: near(r[0][0], .0145, .05) and abs(r[0][1]) < .003 and near(r[1][0], .0257, .12) and near(r[1][1],
        .0147, .05) and near(r[2][0], .63, .05) and near(r[3][0], .22,
            .05) and r[4][4] > .2 and abs(r[4][5]) < .05 and r[4][6] > 0 and r[4][7] > 0,
    'k16': lambda r: near(r[0], -.15,
        .15) and -.3 < r[1] < -.15 and .10 < r[3] < .125 and 1.5 < r[4] < 2.3 and near(r[6], .0027, .05),
    'k17': lambda r: near(r[0], .024, 1e-9) and 200 < r[1] < 230,
    'k18': lambda r: r is None or r == (True, 7),
    'k19': lambda r: r is None or (r[0] <= 140 and r[1] <= 121 and r[2] > 10 and not r[3] and 120 <= r[4] <= 160
        and not r[5])}
def passes(k):
    try: return bool(CHECKS[k](globals()[k]()))
    except Exception as e: return False
if __name__ == '__main__':
    if len(sys.argv) == 1:
        for k in CHECKS: print(k, globals()[k]())
    elif sys.argv[1] == '--selftest': b = [k for k in CHECKS if not passes(k)]; print(len(CHECKS) - len(b), 'of',
        len(CHECKS), 'pass', b); sys.exit(bool(b))
    elif sys.argv[1] == '--mutants':
        miss = []
        for k in CHECKS:
            BUG = k; miss += [k] if passes(k) else []
        BUG = None; print(len(CHECKS) - len(miss), 'of', len(CHECKS), 'broken copies caught', miss); sys.exit(bool(miss))
