#!/usr/bin/env python3
"""seems_920.py: what one arrangement of many looks like from inside (item 920, sums). Own code, stdlib + numpy + scipy.
  python3 seems_920.py             prints the numbers
  python3 seems_920.py --selftest  checks them (s01 to s18)
  python3 seems_920.py --mutants   breaks each check once and asks that it fails
g = (sky's G)/(laboratory's G). Measured numbers: recalled or READ in the record, as marked."""
import sys, math
import numpy as np
from scipy.optimize import brentq
from scipy.special import j0
BUG = None
def bug(n): return BUG == n
hb, G, c, kB = 1.054571817e-34, 6.67430e-11, 299792458.0, 1.380649e-23
# 0.9920(25): 2609.40176, READ in record
Mpc = 3.0856775815e22; H0 = 68.3e3 / Mpc; lP = math.sqrt(hb * G / c**3); GOAL = 0.0080
near = lambda a, b, e: abs(a - b) <= e * max(abs(b), 1e-300)
p10 = lambda x: math.log10(abs(x))
WB, WC, h0, OG = 0.0224, 0.1190, 0.683, 2.4728e-5          # atoms, dark matter, pace, light (recalled)
NU = 0.22710732; ZL = 1090.
heat = lambda dN=0.: OG * (1 + NU * (3.044 + dN))
def E2(z, wm=WB + WC): return ((wm * (1 + z)**3 + heat() * (1 + z)**4 + h0**2 - wm - heat()) / h0**2)
rho = lambda z: 3 * H0**2 * E2(z) / (8 * math.pi * G)       # kg/m^3

def s01():
    ("the target: how much must be missing (or weigh below nought), now and at first light; as hydrogens; as part "
     "of others")
    now, fl = GOAL * rho(0) * c * c, GOAL * rho(ZL) * c * c
    hr = heat() * (1 + ZL)**4 / (h0**2 * E2(ZL))                                     # heat's share at first light
    dN = GOAL / hr * (1 + NU * 3.044) / NU                                           # as kinds of neutrino
    dm = GOAL / (WC * (1 + ZL)**3 / (h0**2 * E2(ZL)))                                # as part of the dark matter there
    return now, GOAL * rho(0) / 1.6735e-27, fl, hr, dN if not bug('s01') else -dN, dm

# ---- (B) the sum over skies with a clock inside
def packet(k0, sk, n=4096, L=400., two=None):
    "even sky of dust: v = size^1.5 >= 0, nought at v = 0 (DeWitt); amplitudes over paces k by sine waves; hbar = M = 1"
    k = np.arange(1, n) * math.pi / L; a = np.exp(-(k - k0)**2 / (4 * sk * sk)).astype(complex)
    if two: a = a + np.exp(-(k - two)**2 / (4 * sk * sk))
    a /= math.sqrt(np.sum(abs(a)**2)); v = np.arange(1, n) * L / n; S = math.sqrt(2 / n) * np.sin(np.outer(v, k))
    return k, a, v, S
def s02():
    """exact law for the mean room W = <v^2> of any sum over skies: W = Wmin + <k^2>(t - t0)^2, so
    pace^2 = (8 pi G/3) weight (1 - Wmin/W); followed through the turn. Returns worst miss of the law, Wmin, and the
    size of the last term"""
    k, a, v, S = packet(3.0, 0.4); P2 = np.sum(k * k * abs(a)**2); T = np.linspace(-6, 6, 25); W = []
    for t in T: psi = S @ (a * np.exp(-0.5j * k * k * t)); W.append(np.sum(v * v * abs(psi)**2))
    W = np.array(W); f = np.polyfit(T, W, 2); miss = max(abs(np.polyval(f, T) / W - 1)); Wm = f[2] - f[1]**2 / (4 * f[0])
    # helium's g, both groups (READ in record); ages in s
    Y = 0.984 - 2 * 0.014; tb, tl = 200., 1.17e13
    i = 20; dW = (2 * f[0] * T[i] + f[1]); lhs = (dW / (3 * W[i]))**2; rhs = 4 / 9 * P2 / W[i] * (1 - (Wm
        if not bug('s02') else 0) / W[i])
    return miss, f[0] / P2, Wm, lhs / rhs, Wm / W[i], (1 - Y) * (tb / tl)**2
X_, W_ = np.polynomial.hermite_e.hermegauss(40); W_ = W_ / W_.sum()
def lack(sr, z, lam=1.):
    ("skies alike in heat, unlike in matter by sr (bell in the logarithm), all looked at when equally warm: 1 - "
     "(mean pace)^2/(mean weight a room)")
    r = (WB + WC) * np.exp(sr * X_) * (1 + z)**3 + heat() * (1 + z)**4 + lam * (h0**2 - WB - WC
        - heat()); return 1 - np.sum(W_ * np.sqrt(r))**2 / np.sum(W_ * r)
def s03():
    """spread of pace asked for by 0.992; spread of matter per heat that makes it at first light, by warmth as the
    clock; the lack this gives at 3 minutes, at 1 + z = 11, now;
    spread of pace of the same skies when equally *old*"""
    s = math.sqrt(GOAL / (1 - GOAL)); sr = brentq(lambda q: lack(q, ZL) - GOAL, 0.01,
        1.) * (1 if not bug('s03') else 0.5)
    L = np.linspace(math.log(1 + ZL) - 1, math.log(1e8),
        60001); H = lambda r: np.sqrt((WB + WC) * r * np.exp(3 * L) + heat() * np.exp(4 * L)); d = L[1] - L[0]
    def old(r): y = 1 / H(r); T = np.cumsum(((y[1:] + y[:-1]) / 2 * d)[::-1])[::-1]; return T, H(r)[:-1]
    T0, H1 = old(1.); i = np.argmin(abs(L - math.log(1 + ZL))); f = lambda r: np.interp(-T0[i], -old(r)[0], old(r)[1])
    return s, sr, lack(sr, ZL), lack(sr, 1e9), lack(sr, 10.), lack(sr,
        0.), math.log(f(math.exp(sr)) / f(math.exp(-sr))) / 2
def s04():
    ("least spread of pace of our sky, by push and place: s^2 >= hbar/(4 E t). E: weight within c/H. Now, first "
     "light; the term; powers short")
    out = []
    for z in (0., ZL):
        H = H0 * math.sqrt(E2(z)); E = 4 * math.pi / 3 * (c / H)**3 * rho(z) * c * c; t = 2 / (3 * H); s2 = hb / (4
            * E * t)
        out += [math.sqrt(s2), s2 if not bug('s04') else math.sqrt(s2)]
    return out + [p10(GOAL / out[1]), p10(GOAL / out[3])]
def s05():
    ("two skies in one sum, paces d spreads apart: how much their overlap changes <v^2> beyond the plain mean of "
     "the two; law e^(-d^2/8)")
    r = []
    for d in (1., 2., 4., 6.):
        k0, sk = 40., 1.5; k = np.linspace(20, 80, 6001); f = lambda q: np.exp(-(k - q)**2 / (4 * sk * sk))
        A, B = f(k0), f(k0 + d * sk); n = np.sum(A * A); x = np.sum(A * B) / n
        r.append(x / math.exp(-d * d / (8 if not bug('s05') else 4)))
    return r

# ---- (A) sharing as energy, and as a count
S_of = lambda n: ((n + 1) * math.log2(n + 1) - n * math.log2(n)) if n > 0 else 0.
def s06():
    """a shared wave alone: least energy for b bits is n(b) quanta over its least. One wave as wide as our sky (c/H),
    n quanta of hbar H:
    its part of the sky's weight, now and at first light; bits that one wave must share to weigh 0.8 in 100; its
    height then"""
    n1 = brentq(lambda n: S_of(n) - 1, 1e-6, 5); out = [n1]
    for z in (0., ZL):
        H = H0 * math.sqrt(E2(z)); E = 4 * math.pi / 3 * (c
            / H)**3 * rho(z) * c * c; f = n1 * hb * H / E; nn = GOAL * E / (hb * H)
        out += [f, p10(GOAL / f), math.log2(nn * math.e)]
    return out if not bug('s06') else [-n1] + out[1:]
def s07():
    ("two like waves, a tie q x1 x2 (paces^2 1 +- q): whole energy less 1 (two unshared), each one's own energy "
     "over 1/2, the tie's; bits")
    r = []
    for q in (0.1, 0.5, 0.9):
        a, b = math.sqrt(1 + q), math.sqrt(1 - q); tot = (a + b) / 2 - 1
        x2, p2 = (1 / a + 1 / b) / 4, (a + b) / 4; own = (x2 + p2) / 2 - 0.5; tie = q * (1 / a - 1 / b) / 4
        n = math.sqrt(x2 * p2) - 0.5; r.append((tot, own, tie if not bug('s07') else -tie, S_of(n), tot - 2 * own - tie))
    return r
def s08():
    """print's rule (heat = weight crossing the edge, warmth hbar H/2 pi, count area/4 lP^2; units hbar = c = G = 1):
    integrate weight from
    the count. x more per area: g = 1/(1+x). s bits a volume more: weight gets 3 s H/2 pi more, so the sky looks
    weaker by 4 s/H"""
    R = np.exp(np.linspace(0, 14, 400001)); mid = lambda f: (f[1:] + f[:-1]) / 2
    def weight(dS): y = 3 / (4 * math.pi * R**3) / (2 * math.pi * R) * dS; return np.sum(mid(y) * np.diff(R))
    pl = 3 / (8 * math.pi); x = 0.0081; w1 = weight((1 + x) * 2 * math.pi * R); s = 1e-3; w2 = weight(2 * math.pi * R
        + 4 * math.pi * R**2 * s)
    far = 3 / (2 * math.pi * R[-1]) * s
    g1 = pl / w1; lack = w2 / pl - 1
    return g1 * (1 + x) if not bug('s08') else g1, (lack + far / pl) / (4 * s)
def s09():
    ("bits: our edge's count now and at first light; what 0.8 in 100 asks; what the bulk has (record), powers "
     "short; the volume kind at planes 1.2 r apart")
    A = lambda z: math.pi * (c / (H0 * math.sqrt(E2(z))) / lP)**2 / math.log(2); need = GOAL / (1 - GOAL) * A(0)
    # part of our own room that lies within c/H then
    cov = (1 + ZL)**3 * E2(ZL)**-1.5
    have = dict(all_history=(403, 403), hole=(3e101, 4e103), heat=(1e90, 1e90))
    sh = {k: tuple(p10(need / x) for x in v) for k, v in have.items()}
    early = tuple(p10(GOAL * A(ZL) / (x * cov)) for x in have['hole'])
    # lack = 4 s/H, bits per m^3 READ in MOTION-908
    vol = [4 * lP**2 * n * math.log(2) * c / H0 for n in (9e48, 6e44)]
    smax = GOAL * H0 / c / (4 * lP**2) / math.log(2); gap = (0.0096 / smax)**(1 / 3)
    return A(0), need if not bug('s09') else need * 100, sh, early, vol, smax, gap

# ---- (C) what reads as a wrong G: a small model of the oldest light, clumps and distances
def saha_peebles(wb, H):
    "atoms bind: Saha, then one-line Peebles; x_e on z from 2000 down to 0"
    T0 = 2.7255; nH0 = 0.7533 * wb * 1.87834e-26 / 1.6735e-27; z = np.linspace(1800, 0,
        9001); x = np.zeros(9001); me = 9.1093837e-31
    B1 = 13.605693 * 1.602177e-19; lam = 121.567e-9; cur = 1.; dz = z[0] - z[1]
    def rate(xe, zz):
        T = T0 * (1 + zz); n = nH0 * (1 + zz)**3; t = T / 1e4; al = 1.14 * 1e-19 * 4.309 * t**-0.6166 / (1 + 0.6703
            * t**0.5300)
        be = al * (me * kB * T / (2 * math.pi * hb**2))**1.5 * math.exp(-B1 / 4 / kB / T); K = lam**3 / (8 * math.pi
            * H(zz)); n1 = n * (1 - xe)
        C = (1 + K * 8.2245 * n1) / (1 + K * (8.2245 + be) * n1); return C * (al * n * xe * xe - be * (1 - xe)
            * math.exp(-3 * B1 / 4 / kB / T)) / (H(zz) * (1 + zz))
    for i, zz in enumerate(z):
        T = T0 * (1 + zz); n = nH0 * (1 + zz)**3; r = (me * kB * T / (2 * math.pi * hb**2))**1.5 * math.exp(-B1 / kB
            / T) / n
        sx = 2 / (1 + math.sqrt(1 + 4 / r)) if r > 1e-12 else 0
        if sx > 0.99: cur = sx
        elif i < 9000:
            k1 = rate(cur, zz); k2 = rate(min(1, cur - dz / 2 * k1), zz - dz / 2); x[i] = cur; cur -= dz * k2; continue
        x[i] = cur
    return z, x, nH0
def light(p):
    """p: wb, wc, h, g (pace only), dN (heat), ws (smooth unseen matter), wk (bend), chi (clumps' extra pull), gall
    (one G for all), dw (dark energy that fades: 1 + w).
    out: ln of ring angle, fade angle over ring angle, atoms, matter over heat at first light, clumps' growth, four
    distances"""
    q = dict(wb=WB, wc=WC, h=h0, g=1., dN=0., ws=0., wk=0., chi=0., gall=1.,
        dw=0.); q.update(p); f = q['g'] * q['gall']; wr = heat(q['dN'])
    wm = q['wb'] + q['wc'] + q['ws']; wl = (q['h']**2 - q['wk']) / f - wm - wr; K = 1e5 / Mpc
    Hz = lambda z: K * np.sqrt(f * (wm * (1 + z)**3 + wr * (1 + z)**4 + wl * (1 + z)**(3 * q['dw'])) + q['wk'] * (1
        + z)**2)
    z, x, nH = saha_peebles(q['wb'], Hz); sT = 6.6524587e-29; zz, xx = z[::-1], x[::-1]
    dt = sT * c * nH * (1 + zz)**2 * xx / Hz(zz); tau = np.concatenate([[0],
        np.cumsum((dt[1:] + dt[:-1]) / 2 * np.diff(zz))]); zs = np.interp(1., tau, zz)
    gx, gw = np.polynomial.legendre.leggauss(200)
    def I(fn, a, b): y = (b - a) / 2 * gx + (a + b) / 2; return (b - a) / 2 * np.sum(gw * fn(y))
    R = lambda z: 0.75 * q['wb'] / OG / (1 + z)
    rs = lambda zz: I(lambda L: np.exp(L) / Hz(np.exp(L)) / np.sqrt(3 * (1 + R(np.exp(L)))), math.log(zz), math.log(1e9))
    ch = lambda zz: I(lambda L: np.exp(L) / Hz(np.exp(L) - 1), 0., math.log(1 + zz))
    def DM(zz): r = ch(zz); k = q['wk'] * K * K; return r if abs(k) < 1e-50 else (np.sinh(math.sqrt(k) * r)
        / math.sqrt(k) if k > 0 else np.sin(math.sqrt(-k) * r) / math.sqrt(-k))
    xe = lambda z: np.interp(z, zz, xx)
    def fade(L): z = np.exp(L); r = R(z); return z / Hz(z) / (6 * (1 + r)) * (r * r + 16 / 15 * (1 + r)) / (1
        + r) / (sT * c * nH * (1 + z)**2 * xe(z))
    rd = math.sqrt(I(fade, math.log(zs), math.log(1799.)) + I(lambda L: fade(np.minimum(L,
        math.log(1799.))) * np.exp(-3 * np.maximum(L - math.log(1799.), 0)), math.log(1799.), math.log(1e6)))
    D = DM(zs); th = rs(zs) / D; drag = rs(1060.)
    # clumps: dark matter and atoms, from the heat's time on; atoms fall in after first light
    N = np.linspace(math.log(1e-4), math.log(1 / 2.5), 801); dN_ = N[1] - N[0]; cl = q['gall'] * (1 + q['chi'])
    def go(L, y):
        a = math.exp(L); e = Hz(1 / a - 1)**2 / K**2; s = 1.5 * cl * a**-3 / e; de = (f * (-3 * wm * a**-3 - 4 * wr
            * a**-4 - 3 * q['dw'] * wl * a**(-3 * q['dw'])) - 2 * q['wk'] * a**-2) / (2 * e)
        on = a > 1 / 1060.; F = s * (q['wc'] * y[0] + (q['wb'] * y[2] if on else 0)); return np.array([y[1],
            F - (2 + de) * y[1], y[3] if on else 0, (F - (2 + de) * y[3]) if on else 0])
    y = np.array([1., 1., 0., 0.])
    for L in N[:-1]: k1 = go(L, y); k2 = go(L + dN_ / 2, y + dN_ / 2 * k1); k3 = go(L + dN_ / 2,
        y + dN_ / 2 * k2); y = y + dN_ / 6 * (k1 + 2 * k2 + 2 * k3 + go(L + dN_, y + dN_ * k3))
    lens = cl * (q['wc'] * y[0] + q['wb'] * y[2]) * (D * K)**2        # the wells' depth at one angle: k = angle/D
    return np.log([th, rd / D / th, q['wb'], wm / wr, lens, DM(0.7) / drag, DM(2.33) / drag, 1 / Hz(0.93) / drag,
        1 / Hz(2.33) / drag]), th, zs, rs(zs) / Mpc * c, rd / Mpc * c, y[0]
# recalled sizes; the clumps' one is set by one known error (s10)
ERR = np.array([3e-4, 6e-3, 5.5e-3, 6e-3, 0., 4e-3, 1.3e-2, 6e-3, 1.2e-2])
_J = {}
def slopes():
    if not _J:
        b = light({}); _J['b'] = b
        for n, d, v in (('wb', 0.01, WB * 1.01), ('wc', 0.01, WC * 1.01), ('h', 0.01, h0 * 1.01), ('g', 0.01, 1.01),
            ('dN', 0.3, 0.3), ('ws', 0.01, 0.01 * (WB + WC)), ('wk', 0.002, 0.002 * h0**2), ('chi', 0.01, 0.01),
                ('gall', 0.01, 1.01), ('dw', 0.02, 0.02)):
            _J[n] = (light({n: v})[0] - b[0]) / d
    return _J
def fit(target, eg, use=slice(0, 9), par=('wb', 'wc', 'h', 'g'), shake=1.):
    J = slopes(); s = ERR.copy(); s[4] = eg; s = (s * shake)[use]; M = np.array([J[p][use] / s for p in par]).T
    C = np.linalg.inv(M.T @ M); v = C @ M.T @ (target[use] / s); r = target[use] / s - M @ v; return dict(zip(par,
        v)), dict(zip(par, np.sqrt(np.diag(C)))), float(r @ r)
def s10():
    """the small model held against what is known: ring angle, first light's redshift, two lengths; clumps' error set
    so that the oldest light alone knows g
    to 0.0036; then it must foretell: kinds of neutrino to 0.13 to 0.2, all data's g to 0.0025, pace h to 0.7 in 100"""
    b = light({}); J = slopes(); old = slice(0, 5); z = np.zeros(9)
    e2 = brentq(lambda e: fit(z, e, old)[1]['g'] - 0.0036, 1e-4, 3e-2); kn = fit(z, e2, old, ('wb', 'wc', 'h',
        'dN'))[1]['dN']; al = fit(z, e2)[1]
    lc = fit(z, e2, old, ('wb', 'wc', 'h'))[1]
    return 100 * b[1], b[2], b[3], b[4], e2, kn if not bug('s10') else kn * 5, al['g'], lc['h'], lc['wc'], J['g'][4]
def s11():
    """what each left-out thing is read as by a fit that knows one universe: g - 1 in 100. Things: 0.8 in 100 of the
    sky's weight at first light (heat, smooth
    weight), of today's (bend), of the pull (chi), of G for all; a dark energy that fades by 0.05; a hole's heat,
    0.17 kinds (READ in the record). For each: amount, oldest light alone,
    all data, chi^2 left over, least and most over 300 other guesses of the nine errors (each off by a factor e^(0.5
    x bell))"""
    J = slopes(); eg = s10()[4]; old = slice(0,
        5); hr = s01()[3]; out = {}; rng = np.random.default_rng(920); sh = np.exp(0.5 * rng.standard_normal((300, 9)))
    amt = dict(dN=GOAL / hr * (1 + NU * 3.044) / NU, ws=GOAL / (1 - hr), wk=0.008, chi=GOAL, gall=-GOAL, g=-GOAL,
        dw=0.05, hole=0.17)
    for n, a in amt.items():
        t = J[n if n != 'hole' else 'dN'] * a * (1 if not bug('s11') else -1); o, A = fit(t, eg, old), fit(t,
            eg); R = [100 * fit(t, eg, shake=q)[0]['g'] for q in sh]
        out[n] = tuple(float(x) for x in (a, 100 * o[0]['g'], 100 * A[0]['g'], A[2], min(R), max(R)))
    return out
def s12():
    ("blur of the rings if we saw the mean of skies as unlike in matter as s03 asks, against lensing's own blur; "
     "and the most the lack can be")
    b = light({})[0][0]; d = 0.02; t = (light(dict(wb=WB * (1 + d), wc=WC * (1 + d),
        h=math.sqrt(h0**2 + d * (WB + WC))))[0][0] - b) / math.log(1 + d)
    s = s03()[1]; blur = abs(t) * s; k = np.exp(np.linspace(math.log(1e-4), math.log(30),
        1500)); P = power(k); Om = (WB + WC) / h0**2; hM = c / H0 / Mpc
    zz = np.expm1(np.linspace(1e-3, math.log(1090),
        400)); Ez = np.sqrt([E2(q) for q in zz]); chi = np.concatenate([[0],
            np.cumsum((1 / Ez[1:] + 1 / Ez[:-1]) / 2 * np.diff(zz))]) * hM + zz[0] * hM
    cs = chi[-1] * 1.0; Dg = np.array([grow(1 / (1 + q)) for q in zz]) / grow(1.); W = 1.5 * Om / hM**2 * chi * (1
        - chi / cs) * (1 + zz); l = np.exp(np.linspace(math.log(2), math.log(4000), 300)); Ck = []
    for L in l: y = W**2 * Dg**2 * np.interp(L / chi, k, P, right=0,
        left=0) / chi**2; Ck.append(np.sum((y[1:] + y[:-1]) / 2 * np.diff(chi)))
    Ca = 4 * np.array(Ck) / l**2; ig = lambda f: np.sum(((l * l * f)[1:] + (l * l * f)[:-1]) / 2
        * np.diff(np.log(l))) / (2 * math.pi)
    rms = math.sqrt(ig(Ca)) * 180 * 60 / math.pi; be = 0.6 * math.pi / 180; own = math.sqrt(ig(Ca * (1 - j0(l
        * be)))) / be * (1 if not bug('s12') else 30)
    # smear known to 0.04 + 2 x 0.05 of lensing's (recalled)
    top = math.sqrt(0.14) * own; smax = top / abs(t)
    return t, blur, rms, own, (blur / own)**2, smax, lack(smax, ZL)
def grow(a):
    "growth of clumps by weight alone"
    x = np.linspace(1e-4, a,
        400); e = np.sqrt([E2(1 / q - 1) for q in x]); y = 1 / (x * e)**3; return e[-1] * np.sum((y[1:] + y[:-1]) / 2
            * np.diff(x))
def power(k):
    "clumps now, linear: BBKS shape, 0.811 at 8 Mpc/h (recalled); k in 1/Mpc"
    q = k / ((WB + WC) * math.exp(-WB / h0**2 * (1 + math.sqrt(2 * h0) / ((WB + WC) / h0**2)))); T = np.log(1 + 2.34
        * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q)**2 + (5.46 * q)**3 + (6.71 * q)**4)**-0.25
    P = k**0.967 * T * T; x = k * 8 / h0; w = 3 * (np.sin(x) - x * np.cos(x)) / x**3; y = k**3 * P * w * w / (2
        * math.pi**2); return P * 0.811**2 / np.sum((y[1:] + y[:-1]) / 2 * np.diff(np.log(k)))
def s13():
    ("clumps' own binding: motion less pull, as a part of all matter, now: speed of matter (km/s), -(3/4 Om - 1/2 "
     "f^2) (H v)^2; first light: about nought")
    k = np.exp(np.linspace(math.log(1e-4), math.log(30),
        3000)); P = power(k); y = k * P; I = np.sum((y[1:] + y[:-1]) / 2 * np.diff(np.log(k))) / (2
            * math.pi**2) * Mpc**2
    Om = (WB + WC) / h0**2; f = Om**0.55; v = f * H0 * math.sqrt(I); K = 0.5 * (v
        / c)**2; U = -0.75 * Om * H0**2 * I / c**2 * (1 if not bug('s13') else -1)
    return v / 1e3, K, U, K + U, p10(GOAL / Om / (K + U))
def s14():
    ("a wave wider than our sky: its bend at our place per height of its two-sidedness on the oldest light; bend "
     "allowed now, at first light; powers short")
    # 225 muK^2 recalled; 3: our sky's own may hide it
    chi = 3.13; per = (2 / 3) * 15 / chi**2; a = math.sqrt(5 / (4 * math.pi) * 5 * 225 * 2 * math.pi
        / 6) * 1e-6 / 2.7255; top = 3 * a * per
    fl = top * (1 + ZL)**2 / E2(ZL) if not bug('s14') else top; return per, a, top, fl, p10(GOAL / top), p10(GOAL / fl)
def s15():
    """widest angles: errors with which l <= 30 can tell a change of all heights by 0.8 in 100; change asked for 2.1
    errors; small ones of our bulk: weight over our plane's push at
    first light (largest l), laboratory's swing of a length at 5 cm; a kind of hole's heat 0.17 at first light"""
    f = lambda L, d: d * math.sqrt(((L + 1)**2 - 4) / 2); sig = 3 * c**4 / (4 * math.pi * G * 1.0607e-5**2)
    return f(30, 0.008) if not bug('s15') else f(1500, 0.008), 2.1 / f(30,
        1.), rho(ZL) * c * c / (2 * sig), 1.6 * lP / 0.05, 0.17 * NU / (1 + NU * 3.044) * s01()[3]

def s16():
    """a second plane loose in the depth (own derivation: room F = L - D phi^2, phi the clocks' pace there, D = l1 -
    l2 the bend's step as a length, kinetic -6 D (d phi)^2):
    extra pull by the gap's wave: ours on ours, theirs on ours, theirs on theirs. Always x12 = 1/3 and x11 x22 = 1/9;
    x11 < 1/3. Print's two-plane case (D = L): e^(-+2d/l)/3"""
    out = []
    for L, D, ph in ((1., 1., math.exp(-1)), (2., 0.5, 0.3), (1., 0.2, 0.9)):
        F = L - D * ph * ph; dF = -2 * D * ph; Z = 3 * D / F + 0.75 * (dF
            / F)**2; a1 = -0.5 * dF / F; a2 = 1 / ph + a1 if not bug('s16') else 1 / ph
        out.append((a1 * a1 / Z, a1 * a2 / Z, a2 * a2 / Z))
    # Sun: gamma - 1 = 2.1(2.3)e-5, two errors down (READ in record)
    x = 1.25e-5; return out, 1 / (9 * x)
def s17():
    """a blur reads as a weaker G: rings of unlike width laid over one another look like rings smeared by more
    clumps. g read per unit of clumps' growth; extra smear q
    (part of lensing's own) that reads as 0.8 in 100; spread of ring width that makes it; skies' spread of matter if
    blur and mean work together, and q then; spread of atoms from patch to patch if
    atoms and dark weight trade places with their sum even"""
    J = slopes(); eg = s10()[4]; e = np.zeros(9); e[4] = 0.01; k = [fit(e, eg, u)[0]['g'] / 0.01 for u in (slice(0,
        5), slice(0, 9))]; t, _, _, own = s12()[:4]
    q = 2 * GOAL / -k[0]; wid = math.sqrt(q) * own * (1 if not bug('s17') else 10); f = lambda s: lack(s,
        ZL) - k[0] * (t * s / own)**2 / 2 - GOAL; s = brentq(f, 1e-3, 0.5)
    # the lens map sees no blur; its error 1.2 in 100 (recalled)
    trade = J['wb'][0] - J['wc'][0] * WB / WC; el = 0.012; w = eg**-2 / (eg**-2 + el**-2); e[4] = q / 2 * w
    return k, q, wid, s, (t * s / own)**2, wid / abs(trade), 100 * fit(e, (eg**-2 + el**-2)**-0.5)[0]['g']
def s18():
    """how much sharing would weigh 0.8 in 100 of our sky now, if every wave longer than L shares one bit with
    somebody (n quanta each): L, bits a m^3; as heat: times the
    0.17 kinds that are allowed; and what one bit costs at the walls' reach (9e-27; 8e-25 m), J, with the m^3 of our
    sky for each such bit"""
    n = s06()[0] if not bug('s18') else 50.; r = s01()[0]; k = (8 * math.pi**2 * r / (n * hb * c))**0.25
    cost = [n * 2 * math.pi * hb * c / a for a in (9e-27, 8e-25)]
    return 2 * math.pi / k, k**3 / (6 * math.pi**2), GOAL / (0.17 * NU * OG / h0**2), cost, [x / r for x in cost]
CHECKS = {
    's01': lambda r: near(r[0], 6.3e-12, 0.02) and near(r[1], 0.042,
        0.03) and 0.2 < r[3] < 0.27 and 0.2 < r[4] < 0.3 and 0.01 < r[5] < 0.014,
    's02': lambda r: r[0] < 1e-6 and near(r[1], 1, 1e-6) and r[2] > 0 and near(r[3], 1,
        1e-6) and r[4] > 1e-4 and r[5] < 1e-20,
    's03': lambda r: near(r[0], 0.0898, 0.01) and 0.2 < r[1] < 0.3 and near(r[2], GOAL,
        1e-6) and r[3] < 1e-10 and r[4] > GOAL and 0 < r[6] < 0.02,
    's04': lambda r: 1e-62 < r[0] < 1e-60 and 119 < r[4] < 122 and 109 < r[5] < 114,
    's05': lambda r: all(near(x, 1, 1e-3) for x in r),
    's06': lambda r: near(r[0], 0.294, 0.01) and 119 < r[2] < 122 and 390 < r[3] < 410 and 108 < r[5] < 114,
    's07': lambda r: all(x[0] < 0 < x[1] and x[2] < 0 and x[3] > 0 and abs(x[4]) < 1e-12 for x in r),
    's08': lambda r: near(r[0], 1, 1e-6) and near(r[1], 1, 1e-3),
    's09': lambda r: near(r[0], 3.2e122, 0.1) and near(r[1], 2.6e120, 0.1) and near(r[2]['all_history'][0], 117.8,
        0.01) and 16 < r[2]['hole'][1] < 18 and min(r[4]) > 1,
    's10': lambda r: near(r[0], 1.041, 0.006) and 1080 < r[1] < 1100 and near(r[2], 144.5, 0.01) and near(r[3], 7.1,
        0.03) and 0.1 < r[5] < 0.4 and 0.0018 < r[6] < 0.0036 and 0.004 < r[7] < 0.014 and near(math.exp(-0.008
            * r[9]), 1.035, 0.01),
    's11': lambda r: near(r['g'][2], -0.8, 0.02) and abs(r['gall'][2]) < 0.05 and near(r['chi'][2], -0.8,
        0.05) and r['ws'][4] > 0.8 and -0.5 < r['dN'][2] < 0,
    's12': lambda r: 2.0 < r[2] < 3.0 and 0.5 < r[4] < 1.0 and r[6] < GOAL,
    's13': lambda r: 350 < r[0] < 750 and r[3] < 0 and 3 < r[4] < 5,
    's14': lambda r: near(r[0], 1.02, 0.02) and 2 < r[4] < 4 and 4 < r[5] < 7,
    's15': lambda r: near(r[0], 0.175, 0.02) and 0.08 < r[1] < 0.11 and r[2] < 1e-40,
    's16': lambda r: all(near(x[1], 1 / 3, 1e-9) and near(x[0] * x[2], 1 / 9,
        1e-9) and x[0] < 1 / 3 for x in r[0]) and near(r[0][0][0], math.exp(-2) / 3, 1e-9) and near(r[1], 8889, 0.01),
    's17': lambda r: r[0][0] < 0 and 0.03 < r[1] < 0.15 and 0.004 < r[2] < 0.012 and 0.05 < r[3] < 0.12 and 0.05 <
        r[5] < 0.2 and -0.5 < r[6] < -0.1,
    's18': lambda r: near(r[0], 4.1e-4, 0.03) and 1e10 < r[1] < 1e11 and 3000 < r[2] < 5000}
def passes(n):
    try: return bool(CHECKS[n](globals()[n]()))
    except Exception as e: return False
if __name__ == '__main__':
    if len(sys.argv) == 1:
        for n in CHECKS: print(n, globals()[n]())
    elif sys.argv[1] == '--selftest':
        b = [n for n in CHECKS if not passes(n)]; print(len(CHECKS) - len(b), 'of', len(CHECKS), 'pass',
            b); sys.exit(bool(b))
    elif sys.argv[1] == '--mutants':
        miss = []
        for n in CHECKS:
            BUG = n
            if passes(n): miss.append(n)
        BUG = None; print(len(CHECKS) - len(miss), 'of', len(CHECKS), 'broken copies caught', miss); sys.exit(bool(miss))
