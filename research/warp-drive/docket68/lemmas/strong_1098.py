#!/usr/bin/env python3
"""Item 1098: (B1) to (B3) together for our plane in an even magnetic field B along it. Own code (numpy, scipy, mpmath).
  (no flag)   every check, one line each         --mutants   a broken copy of each has to fail
  --tsv       writes STRONG-1098.tsv             --words     every number of STRONG-1098.md against its value here
x = (B^2/2mu0)/push; push = a lone plane's, 3c^4/(4 pi G ell^2). In the sums: mu0 = 1, push T, S = B^2 = 2 x T, weak light's
strength 1. h = f/(2V), dm = sqrt(2V) du: the plane's push laid out along the turning field's value."""
import functools, math, os, sys, time
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
import numpy as np
import mpmath as mp
from scipy.integrate import quad, solve_bvp, solve_ivp
from scipy.optimize import brentq, fsolve, minimize
HERE = os.path.dirname(os.path.abspath(__file__)); BAD = None
C, G, MU, HB, Q = 2.99792458e8, 6.6743e-11, 1.25663706212e-6, 1.054571817e-34, 1.602176634e-19
ELL = (0.667e-9, 10.607e-6); HP = math.pi / 2; TSV = []
PUSH = [3 * C**4 / (4 * math.pi * G * l * l) for l in ELL]
def bad(n): return BAD == n
def near(a, b, t): return abs(a - b) <= t * max(abs(b), 1e-300)
def field(x, k): return math.sqrt(2 * MU * PUSH[k] * x)
def share(B, k): return B * B / 2 / MU / PUSH[k]
def put(name, a, b, unit, how, note=""): TSV.append((name, a, b, unit, sys._getframe(1).f_code.co_name, how, note))
def g3(v): return "%.3g" % v

# ------------------------------------------------ one hidden way, light's strength f by the field's value
def plane(h, x, pts=None):
    """h(m) on push 0..1 with mean 1 (T = 1): push along, across, light's strength, pace^2 across; exact first step"""
    S = 2 * x; q = lambda F: quad(lambda m: F(h(m)), 0, 1, limit=400, points=pts)[0]
    e = q(lambda v: math.sqrt(1 + S * v)); p = q(lambda v: 1 / math.sqrt(1 + S * v))
    g = q(lambda v: v / math.sqrt(1 + S * v)); g1 = q(lambda v: v / (1 + S * v)**1.5)
    return e, p, g, g1 / g
def cosine(n):
    """675's field (hill cos^2 of an angle), f as cos^n: m = (1 + sin)/2, h = c cos^(n-2)"""
    c = 2 / quad(lambda t: math.cos(t)**(n - 1), -HP, HP)[0]
    return lambda m: c * max(1 - (2 * m - 1)**2, 0)**((n - 2) / 2)
def thick(n, x):
    c = 2 / quad(lambda t: math.cos(t)**(n - 1), -HP, HP)[0]
    return quad(lambda t: 1 / math.cos(t) / math.sqrt(1 + 2 * x * c * math.cos(t)**(n - 2)), 0, HP / 2)[0]
def where(F, goal, lo=1e-6, hi=1e3):
    return brentq(lambda l: F(math.exp(l)) - goal, math.log(lo), math.log(hi), xtol=1e-10)

# ------------------------------------------------ a real filling (b'): lines end in it
KEEP = {}
def fill_sol(s, S):
    """followed up from S = 0 in steps; a step that lands on another branch (angle not rising all along) is halved"""
    lot = KEEP.setdefault(s, {})
    if S in lot: return lot[S]
    def go(Z, y, u):
        def rhs(y, u):
            t, p, b, D = u
            return np.vstack([p, -np.sin(t) * np.cos(t) * (1 + Z * s * s * D * D), (s * np.sin(t))**2 * D, b])
        def bc(a, b): return np.array([a[0], a[2] - 1, b[1] - np.cos(b[0]), b[2] + s * np.sin(b[0]) * b[3]])
        r = solve_bvp(rhs, bc, y, u, tol=1e-8, max_nodes=8000)
        return r if r.status == 0 and np.all(np.diff(r.y[0]) > -1e-9) and near(r.y[1][0], math.sqrt(1 + Z), 1e-6) else None
    if not lot:
        y = 12 * np.sinh(np.linspace(0, 1, 400) * 6) / np.sinh(6); k = max(1, min(s, 8)**.5)
        lot[0.] = go(0., y, np.vstack([2 * np.arctan(np.tanh(y / 2)), 1 / np.cosh(y), np.exp(-k * y), -np.exp(-k * y) / k]))
    Z = min(lot, key=lambda v: abs(v - S)); step = S - Z
    while Z != S:
        new = S if abs(S - Z) <= abs(step) else Z + step; r = go(new, lot[Z].x, lot[Z].y)
        if r is None: step /= 2; assert abs(step) > 1e-4; continue
        lot[new] = r; Z = new
    return lot[S]
@functools.lru_cache(None)
def fill(s, x):
    """push along and across, strength, pace^2 across, thickness; light weighs s times the heavy field in the filling"""
    R0 = -2 * fill_sol(s, 0.).y[3][0]; w0 = tq(fill_sol(s, 0.))
    S = 4 * x / R0; at = lambda Z: fill_sol(s, Z)
    r = at(S); yy = np.unique(np.concatenate([np.linspace(a, b, 5) for a, b in zip(r.x, r.x[1:])]))
    t, p, b, D = r.sol(yy); D0 = -r.y[3][0]
    E = 2 * np.trapezoid(.5 * p * p + .5 * np.cos(t)**2 + .5 * S * ((s * np.sin(t) * D)**2 + b * b), yy)
    d = .02 * S + 1e-4; sl = (-at(S + d).y[3][0] + at(max(S - d, 0)).y[3][0]) / (d + min(d, S))
    return E / 2, (E - 2 * S * D0) / 2, 2 * D0 / R0, 1 + 2 * S * sl / D0, tq(r) / w0
def tq(r): return brentq(lambda y: r.sol(y)[0] - HP / 2, 0, 8)
def fill_ripple(s): return brentq(lambda x: fill(s, round(x, 10))[1], .9, 4, xtol=1e-4)

# ------------------------------------------------ checks
def s01():
    """scales: our plane's push, the field that weighs as much, the record's marks at b = 1, the hold's share of the push"""
    top = [field(1, k) for k in (0, 1)]; weigh = (0.66, 0.70)
    half = [field(.5, k) / math.sqrt(2 * w) for k, w in enumerate(weigh)]
    if bad("s01"): half = [field(.5, k) for k in (0, 1)]
    x = [[share(B, 0) for B in (2.9e23, 4.2e23)], [share(B, 1) for B in (.9e20, 1.3e20)], [share(1e19, k) for k in (0, 1)]]
    put("field that weighs as much as a lone plane's push (x = 1)", *top, "T", "computed")
    put("record's b = 1 (half push, light's strength there)", *half, "T", "computed", "CHARGES-1005: 7.9e27; 4.8e23")
    put("record's b = 1.418", half[0] * 1.418, half[1] * 1.418, "T", "computed")
    put("x at the hold's least field", x[0][0], x[1][0], "-", "computed"); put("x at its upper end", x[0][1], x[1][1], "-", "computed")
    put("x at 1e19 T", *x[2], "-", "computed")
    return near(half[0], 7.9e27, .01) and near(half[1], 4.8e23, .01) and near(top[0], 1.278e28, .001) and near(top[1], 8.034e23,
        .001), "x=1 at %s; %s T; b=1 at %s; %s T; hold %s to %s; %s to %s; 1e19 T %s; %s" % tuple(map(g3, (*top, *half, *x[0], *x[1], *x[2])))

def s02():
    """(B2) solved as a law of motion for f = cos^4 and a crooked f gives the first step's push and pull, and B is alike in depth"""
    ok, out = True, []
    for f, df in ((lambda t: .75 * np.cos(t)**4, lambda t: -3 * np.cos(t)**3 * np.sin(t)),
                  (lambda t: .5 * np.cos(t)**2 * (1 + .4 * np.sin(t)), lambda t: -np.cos(t) * np.sin(t) * (1 + .4 * np.sin(t)) + .2 * np.cos(t)**3)):
        S = 3.0                                                        # T = 2, int f dz = 1
        def leg(sg):
            r = solve_ivp(lambda y, u: [u[1], -np.sin(u[0]) * np.cos(u[0]) + S / 2 * df(u[0]), .5 * u[1]**2 + .5 * np.cos(u[0])**2 + S / 2 * f(u[0]),
                S * f(u[0])], (0, sg * 14), [0, math.sqrt(1 + S * f(0)), 0, 0], rtol=1e-12, atol=1e-14, method="DOP853",
                events=[lambda y, u: abs(u[0]) - (HP - 2e-4)]); i = 0
            return np.abs(r.y_events[0][0][2:])
        a = leg(1) + leg(-1); e = quad(lambda t: math.sqrt(np.cos(t)**2 + S * f(t)), -HP, HP)[0]
        p = quad(lambda t: np.cos(t)**2 / math.sqrt(np.cos(t)**2 + S * f(t)) if abs(t) < HP - 1e-9 else 0, -HP, HP)[0]
        got = a[0], a[0] - a[1] * (1 if not bad("s02") else .5); out += [got[0] / 2, got[1] / 2]
        ok &= near(got[0], e, 1e-5) and near(got[1], p, 1e-5)
    return ok, "along %.5f across %.5f; %.5f %.5f of T" % tuple(out)

def s03():
    """for any f >= 0: push along <= sqrt(1+2x), push across >= 1/sqrt(1+2x), strength <= 1/sqrt(1+2x), first bend a >= 1"""
    rng = np.random.default_rng(3); ok, worst = True, [9, 9, 9, 9]
    for _ in range(400):
        h = rng.uniform(0, 1, 60)**rng.uniform(.3, 9); w = rng.uniform(.1, 1, 60); w /= w.sum(); h /= (w * h).sum()
        for x in (1e-3, .1, 1, 30, 1e5):
            r = math.sqrt(1 + 2 * x); q = np.sqrt(1 + 2 * x * h)
            if bad("s03"): r *= .999
            m = [r - (w * q).sum(), (w / q).sum() - 1 / r, 1 / r - (w * h / q).sum(), (w * h * h).sum() - 1]
            worst = [min(a, b) for a, b in zip(worst, m)]; ok &= min(m) > -1e-12 * r
    return ok, "least room left %s" % ["%.1e" % v for v in worst]

def s04():
    """home (b), f = 2V/T: all closed, and the fields at which each thing has moved by 1 in 100 and by half"""
    r = plane(lambda m: 1.0, .7); k = math.sqrt(2.4); ok = near(r[0], k, 1e-9) and near(r[1], 1 / k, 1e-9) and near(r[2], 1 / k, 1e-9) and near(r[3], 1 / k**2, 1e-9)
    ok &= near(thick(2, .7) / thick(2, 0), 1 / k, 1e-9)
    x = dict(along1=(1.01**2 - 1) / 2, along2=(1.5**2 - 1) / 2, down1=(1 / .99**2 - 1) / 2, down2=1.5)
    if bad("s04"): x["down2"] = 1.0
    ok &= near(plane(lambda m: 1.0, x["down2"])[1], .5, 1e-9)
    far = [field(x["along1"], k) / B for k, B in ((0, 4.2e23), (0, 2.9e23), (1, 1.3e20), (1, .9e20))]
    put("first 1 in 100 over the hold's field, lone push", "%.0f to %.0f" % (far[0], far[1]), "%.0f to %.0f" % (far[2], far[3]), "-", "computed", "half push: over sqrt 2"); ok &= near(far[0], 3050, .01) and near(far[2], 619, .01)
    for n, v in x.items(): put("(b) " + n, field(v, 0), field(v, 1), "T", "exact law, computed", "x = %.5f" % v)
    return ok, "%s; over the hold %s" % ({n: ("%.5f" % v, g3(field(v, 0)), g3(field(v, 1))) for n, v in x.items()}, ["%.0f" % v for v in far])

def marks(F, w):
    """x at which push along, across, strength, pace, thickness have moved by 1 in 100, by half"""
    one = [where(lambda x: F(x)[0], 1.01), where(lambda x: F(x)[1], .99), where(lambda x: F(x)[2], .99), where(lambda x: F(x)[3], .99**2), where(w, .99)]
    two = [where(lambda x: F(x)[0], 1.5), where(lambda x: F(x)[1], .5), where(lambda x: F(x)[2], .5), where(lambda x: F(x)[3], .25), where(w, .5)]
    return [math.exp(v) for v in one], [math.exp(v) for v in two]
def s05():
    """home (c): f = cos^4, and light in the middle third of the push alone; no ripple at any field"""
    a = marks(lambda x: plane(cosine(4), x), lambda x: thick(4, x) / thick(4, 0))
    third = lambda m: 3.0 if abs(m - .5) < 1 / 6 else 0.0; P3 = lambda x: plane(third, x, (1 / 3, 2 / 3))
    b = [math.exp(where(lambda x: P3(x)[i], g)) for i, g in ((0, 1.01), (1, .99), (2, .99), (0, 1.5), (2, .5))]
    low = min(plane(h, x, p)[1] for h, p in ((cosine(4), None), (third, (1 / 3, 2 / 3))) for x in (1, 1e2, 1e5))
    half3 = P3(1e9)[1]; roof = [v for v in (a[0][1], b[1])]; bend = quad(lambda m: cosine(4)(m)**2, 0, 1)[0]
    if bad("s05"): low = plane(cosine(4), 1)[0] - 2 * 2 * .999
    put("(c) cos^4: x for 1 in 100 (along, across, strength, pace, thickness)", *a[0][:2], "-", "computed", str([g3(v) for v in a[0]]))
    put("(c) cos^4: x for half", *a[1][:2], "-", "computed", str([g3(v) for v in a[1]]))
    return low > 0 and min(roof) >= .010152 and near(half3, 2 / 3, 1e-3) and near(bend, 1.2, 1e-6), "cos^4 %s %s; third %s; its push across never under %.3f; a = %.2f" % (
        [g3(v) for v in a[0]], [g3(v) for v in a[1]], [g3(v) for v in b], half3, bend)

SS = (1, 2, 5, 20)
def s06():
    """home (b'): where each thing moves, and where the plane ripples, by how heavy light is in the filling"""
    out, ok = {}, True; known = {1: 1.181, 2: 1.310, 5: 1.537, 20: 2.003}              # the record's second reader, other method
    for s in SS:
        F = lambda x, s=s: fill(s, round(x, 12)); rip = fill_ripple(s)
        gl = lambda i, g, lo, hi: brentq(lambda x: F(x)[i] - g, lo, hi, xtol=1e-5)
        out[s] = dict(ripple=rip, along=(gl(0, 1.01, .005, .03), gl(0, 1.5, .3, 1)), across=(gl(1, .99, .005, .03), gl(1, .5, .2, 1)),
            strength=(gl(2, .99, .004, .15), None), pace=(gl(3, .99**2, .002, .08), None), thin=(gl(4, .99, .005, .06), None))
        q = fill(s, round(rip, 10)); out[s]["at the ripple"] = (q[0], q[2], math.sqrt(q[3]), q[4]); ok &= min(q[2], math.sqrt(q[3]), q[4]) > .5
        put("(b') s=%d: at the ripple: push along, light's strength" % s, q[0], q[2], "-", "computed", "pace across %.3f, thickness %.3f" % (math.sqrt(q[3]), q[4]))
        ok &= near(rip, known[s] * (1.05 if bad("s06") else 1), 4e-3)
        put("(b') s=%d: ripple" % s, field(rip, 0), field(rip, 1), "T", "computed", "x = %.3f; half push: over sqrt 2" % rip)
        for n in ("along", "across", "strength", "pace", "thin"):
            put("(b') s=%d: x for 1 in 100, half: %s" % (s, n), out[s][n][0], (out[s][n] + (None,))[1], "-", "computed")
    return ok, {s: {n: (g3(v) if not isinstance(v, tuple) else [g3(q) if q else None for q in v]) for n, v in o.items()} for s, o in out.items()}

def s07():
    """a filling breaks the fading's floor 1/sqrt(1+2x) before it ripples; its light on light against (b)'s is under 1 for s under 20"""
    a, br = {}, {}
    for s in SS + (100,):
        a[s] = 2 * (1 - fill(s, .002)[2]) / .002 - (1 - fill(s, .004)[2]) / .004 if not bad("s07") else 1.3
        grid = [.05, .1, .3, .5, 1, 1.5, 2]; br[s] = next(x for x in grid if fill(s, x)[1] < 1 / math.sqrt(1 + 2 * x) * (1 - 1e-5))
    for s in a: put("(b') s=%d: light on light over (b)'s" % s, a[s], br[s], "-", "computed", "second: an x at which push across is under every fading's")
    return all(a[s] < .5 for s in (1, 2, 5)) and near(a[20], 1, .02) and a[100] > 2 and all(br[s] < 1.5 for s in br), "a %s; floor broken at x = %s" % ({s: round(float(v), 3) for s, v in a.items()}, br)

def s08():
    """plain light ((a), (g), stiff (c)): 1+x along, 1-x across, ripple at x = 1; a lump's share is free of its size only in four ways"""
    x = 1.0 if not bad("s08") else .9; flat = 1 - x
    lump = lambda d, L: quad(lambda r: r**(d - 1) * (math.exp(-(r / L)**2) / L**2)**2, 0, 9 * L)[0]          # two legs on the lump, the same lines through it
    same = near(lump(4, 1), lump(4, 2), 1e-6) and not near(lump(3, 1), lump(3, 2), 1e-1)
    for n, v in (("1 in 100", .01), ("half", .5), ("ripple", 1.0)): put("(a), (g): " + n, field(v, 0), field(v, 1), "T", "exact law, computed", "x = %g" % v)
    return flat == 0 and same, "1 in 100 at %s; %s T, half at %s; %s T, ripple at %s; %s T; half push %s; %s T" % tuple(g3(field(v, k) / r) for v, r in (
        (.01, 1), (.5, 1), (1, 1), (1, math.sqrt(2))) for k in (0, 1))

def s09():
    """twins at every field: one plane, one hill, f reshuffled over the push: the same answer to the last digit, another f"""
    n = 200000; m = (np.arange(n) + .5) / n; h = 1 + .8 * np.cos(2 * np.pi * m) * (2 * m - 1)**2; h /= h.mean()
    fall = np.empty(n); order = np.argsort(np.abs(m - .5), kind="stable"); fall[order] = np.sort(h)[::-1]
    rise = np.empty(n); rise[order] = np.sort(h); off = 0
    if bad("s09"): rise = rise**1.02
    for x in np.geomspace(1e-4, 1e6, 41):
        e = [np.sqrt(1 + 2 * x * v).mean() for v in (h, fall, rise)]; off = max(off, abs(e[1] / e[0] - 1), abs(e[2] / e[0] - 1))
    far = np.abs(fall - rise).max()
    return off < 1e-12 and far > .5, "largest difference in push %.0e, in f up to %.2f of its mean share" % (off, far)

def gauss(mom):
    """N nodes and weights from 2N moments (Golub and Welsch, many digits)"""
    N = len(mom) // 2; H = mp.matrix(N + 1)
    for i in range(N + 1):
        for j in range(N + 1): H[i, j] = mom[i + j] if i + j < len(mom) else mp.mpf(10)**9
    R = mp.matrix(N + 1)
    for i in range(N):
        for j in range(i, N + 1):
            v = H[i, j] - mp.fsum(R[k, i] * R[k, j] for k in range(i)); R[i, j] = mp.sqrt(v) if i == j else v / R[i, i]
    al = [R[j, j + 1] / R[j, j] - (R[j - 1, j] / R[j - 1, j - 1] if j else 0) for j in range(N)]; be = [R[j + 1, j + 1] / R[j, j] for j in range(N - 1)]
    J = mp.matrix(N)
    for i in range(N):
        J[i, i] = al[i]
        if i < N - 1: J[i, i + 1] = J[i + 1, i] = be[i]
    E, V = mp.eigsy(J); return [E[i] for i in range(N)], [V[0, i]**2 * mom[0] for i in range(N)]
def s10():
    """the spread of f/2V comes back from the push by B, and alike from a stretch near B = 0 and from one at x = 2 alone"""
    mp.mp.dps = 50; K = 16; true = lambda v: mp.sqrt(1 - v / mp.mpf("1.5"))               # share of push with h over v, f = cos^4
    E = lambda S: mp.quad(lambda m: mp.sqrt(1 + S * mp.mpf("1.5") * (1 - (2 * m - 1)**2)), [0, .5, 1]); got = []
    for S0 in (mp.mpf(0), mp.mpf(4)):
        n = 64; rad = mp.mpf(".2") if S0 == 0 else mp.mpf("1.5"); ring = [E(S0 + rad * mp.expjpi(mp.mpf(2 * j) / n)) for j in range(n // 2 + 1)]
        ring += [mp.conj(ring[n - j]) for j in range(n // 2 + 1, n)]
        tay = [(mp.fsum(v * mp.expjpi(mp.mpf(-2 * j * k) / n) for j, v in enumerate(ring)) / n).real / rad**k for k in range(K)]
        mom = [t / mp.binomial(.5, k) for k, t in enumerate(tay)]                          # sum of (1+S0 h)^1/2 (h/(1+S0 h))^k
        z, w = gauss(mom); got.append(sorted((v / (1 - S0 * v), q / mp.sqrt(1 + S0 * v / (1 - S0 * v))) for v, q in zip(z, w)))
    ok = True
    for lot in got:
        run = mp.mpf(0)
        for v, q in lot:                                                                  # Markov: the true share lies between two sums
            under = 1 - true(v if not bad("s10") else v * .7); ok &= run - 1e-6 < under < run + q + 1e-6; run += q
        ok &= abs(run - 1) < 1e-5
    return bool(ok), "nodes near B = 0: %s; near x = 2: %s" % tuple([mp.nstr(v, 3) for v, _ in lot] for lot in got)

def s11():
    """not reshuffled, and still hardly told apart: f in steps (1, 2, 3 heights) beside the smooth one"""
    h = cosine(6); mp.mp.dps = 30; out = []
    mom = [mp.quad(lambda m: (mp.mpf(15) / 8 * (1 - (2 * m - 1)**2)**2)**k, [0, 1]) for k in range(8)]
    for N in (1, 2, 3):
        z, w = gauss(mom[:2 * N]); z, w = [float(v) for v in z], [float(v) for v in w]
        if bad("s11"): z = [v * 1.05 for v in z]
        out.append([max(abs(sum(q * math.sqrt(1 + 2 * x * v) for v, q in zip(z, w)) / plane(h, x)[0] - 1) for x in np.geomspace(1e-3, top, 12)) for top in (1, 10)])
    for N, o in zip((1, 2, 3), out): put("f in %d steps against cos^6: largest difference in push to x = 1; 10" % N, *o, "-", "computed")
    return out[1][0] < 2e-3 and out[2][0] < 2e-4 and out[0][0] > 5e-3, "to x = 1; 10: %s" % [["%.1e" % v for v in o] for o in out]

def s12():
    """with light's strength at every fineness as well (f by depth) the push by B gives f AND the hill: two answers, one falling
    outward, one rising"""
    y = np.linspace(-14, 14, 560001); dy = y[1] - y[0]; rho = 1 / np.cosh(y)**2 / 2                    # push by depth, T = 1
    h = 1 + 1 / np.cosh(y)**2; h /= (h * rho).sum() * dy; F = h * rho; i = np.argsort(np.abs(y), kind="stable"); lay = F * dy
    hs = np.argsort(h); cum = np.cumsum(lay[hs]); N = np.empty_like(y); N[i] = np.cumsum(lay[i]); tot = cum[-1]
    low = np.interp(N, cum, h[hs]); high = np.interp(tot - N, cum, h[hs]); keep = np.abs(y) < 6        # rising; falling
    if bad("s12"): high = high**1.1
    R = [F / low, F / high]; worst = np.abs(high / h - 1)[keep].max(); off = 0
    for x in (.01, .3, 1, 30): off = max(off, *(abs((r * np.sqrt(1 + 2 * x * F / r)).sum() / (rho * np.sqrt(1 + 2 * x * h)).sum() - 1) for r in R))
    u = [np.cumsum(np.sqrt(r)) * dy for r in R]; part = R[0][280000] / R[1][280000]
    return worst < 1e-3 and off < 1e-3 and near(part, 2, .01), "true one back to %.0e; both give the same push to %.0e; the other plane is %.2f times as dense in its middle" % (worst, off, part)

@functools.lru_cache(None)
def wall(kap, x):
    """(B1), (B2), (B3) with gravity on: metric e^2A AdS2 + e^2C S2 + dy^2, f = cos^2/2, hill from a flat plane; 3/kap = ell"""
    fS, ell = 2 * x, 3 / kap; k1 = 6 * x / ell**2; V = lambda t: .5 * math.cos(t)**2 - (2 * kap / 3) * math.sin(t)**2
    def go(k2):
        def rhs(y, u):
            t, p, A, a, Z, z = u; c, s, q = math.cos(t), math.sin(t), math.exp(-4 * Z); b = fS * c * c * q
            return [p, -2 * (a + z) * p - s * c * (1 + 4 * kap / 3) - fS * c * s * q, a, -2 * a * (a + z) - k1 * math.exp(-2 * A) - kap * (2 * V(t) - b) / 3,
                    z, -2 * z * (a + z) + k2 * math.exp(-2 * Z) - kap * (2 * V(t) + 2 * b) / 3]
        over = lambda y, u: u[0] - HP - 1e-9; back = lambda y, u: u[1]; over.terminal = back.terminal = True; over.direction, back.direction = 1, -1
        return solve_ivp(rhs, (0, 30), [0, math.sqrt(2 * (V(0) + fS / 2) - 2 * (k2 - k1) / kap), 0, 0, 0, 0], method="DOP853", rtol=1e-11, atol=1e-13,
                         events=[over, back], dense_output=True)
    lo, hi = -.3 * kap, .3 * kap
    for _ in range(46):
        m = (lo + hi) / 2; s = go(m); lo, hi = (m, hi) if len(s.t_events[0]) else (lo, m)
    y = min(9, s.t[-1] - .5); u = s.sol(y)
    return u[3] * ell, u[5] * ell, brentq(lambda v: s.sol(v)[0] - HP / 2, 0, 3) / math.asinh(1)
def s13():
    """all three equations with gravity on: as width/ell falls the plane goes to the flat rule, in step with width/ell"""
    ok, out = True, []
    for x in (.5, 1.0):
        e = math.sqrt(1 + 2 * x); want = (e - 2 / e, 1 / e - 2 * e, 1 / e)
        if bad("s13"): want = (1 + x - 2 * (1 - x), want[1], want[2])
        off = [[a - b for a, b in zip(wall(k, x), want)] for k in (.01, .0025)]; lim = [(4 * b - a) / 3 for a, b in zip(*off)]
        out.append([["%.1e" % v for v in o] for o in off + [lim]]); ok &= all(abs(v) < .008 for v in lim) and all(abs(b) < .32 * abs(a) for a, b in zip(*off))
    return ok, "off by (clocks' slope, rulers' slope, thickness) at width/ell 1/300, 1/1200, and led on to 0: %s" % out

def tip(a0, Y):
    a2 = (4 * a0 - 1 / a0) / 6; b3 = (6 - 1 / a0**2 - 8 * a2 / a0) / 6; e = 1e-3
    rhs = lambda y, v: [v[1], v[0] * (4 - 1 / v[0]**2) - v[1]**2 / v[0] - 2 * v[1] * v[3] / v[2], v[3], v[2] * (4 + 1 / v[2]**2) - v[3]**2 / v[2] - 2 * v[1] * v[3] / v[0]]
    return solve_ivp(rhs, (e, Y), [a0 + a2 * e * e, 2 * a2 * e, e + b3 * e**3, 1 + 3 * b3 * e * e], method="DOP853", rtol=1e-13, atol=1e-15).y[:, -1]
def sky(x, s=0., g=None):
    """thin plane, plain lines x and a dust of straight strings s along them, in units of the push: our sky's two bends"""
    hA, hC = 1 - 3 * x - s, 1 + 3 * x + 2 * s; g = (0., math.atanh(min(hA, 1 / hC))) if g is None else g
    def f(q):
        a, ap, b, bp = tip(1 + q[0], q[1]); return [(ap / a - hA) * math.exp(2 * q[1]), (bp / b - hC) * math.exp(2 * q[1])]
    r = fsolve(f, g, xtol=1e-13); a, _, b, _ = tip(1 + r[0], r[1]); return 1 / a**2, 1 / b**2, r
def s14():
    """an even field all through a sky: still only if the sky bends by ell/sqrt(6x); what a string's weight bends there is
    1 - 2x ln(r/ell) of the usual"""
    sl, own = [], []
    for x in (1e-4, 1e-5):
        p, q, r = sky(x); d = 1e-3 * x; own.append((p / 6 / x, q / 6 / x)); sl.append(((sky(x, d, r)[1] - sky(x, -d, r)[1]) / 12 / d - 1) / x)
    k = (sl[1] - sl[0]) / (.5 * math.log(10)); want = -2 if not bad("s14") else 2
    put("a string's weight in lines: G's share per x ln(r/ell)", k, want, "-", "computed; law exact in the limit", "from the full bulk solution")
    return near(k, want, .02) and all(abs(v - 1) < 2e-3 for o in own for v in o), "slope %.3f; sky's bends over 6x: %s" % (k, [["%.5f" % v for v in o] for o in own])

def s15():
    """the first law beyond Einstein's on our plane, (ell^2/2) ln(r/ell) (R_ab R^ab - R^2/3), gives print's 2 ell^2/3r^2 and, in a growing
    sky, the room of gravity"""
    c = (4 * math.pi) * (2 - 2 / 3) / 2 / (4 * math.pi) if not bad("s15") else (4 * math.pi) * 2 / 2 / (4 * math.pi)
    def ratio(h):                                                                        # room of gravity by depth, sky of bend h^2
        z = math.asinh(1 / h); return 1 / (2 * quad(lambda y: (h * math.sinh(z - y))**2, 0, z)[0])
    sl = ((ratio(1e-4) - 1) / 1e-8 - (ratio(1e-3) - 1) / 1e-6) / math.log(10)
    return near(c, 2 / 3, 1e-9) and near(sl, 1, .01), "2/3: %.4f; growing sky's log: %.4f (own rule 1)" % (c, sl)

def s16():
    """two still masses in a wide field, own rulers: the pull loses 6x ln(r/ell) along the lines and 12x ln(r/ell) across; gravity's waves
    go 6x ln faster than light across the lines"""
    def lose(s2, eps=1e-6):                                                              # eps = x ln(r/ell)
        g00, gx, gz = 1 + 6 * eps, 1 - 6 * eps, 1 + 6 * eps                              # the shape gravity runs on, by our rulers
        m = 1 - 3 * eps; r = math.sqrt(gx * s2 + gz * (1 - s2)); pull = m * m / r * math.sqrt(g00) - 12 * eps * s2
        return (pull - 1) / eps
    along, across = lose(0), lose(1)
    wave = quad(lambda Y: 2 * math.exp(-2 * Y) * 6 * math.exp(2 * Y), 0, 1)[0] / 2       # by depth: v^2 - 1 at each, weighed; per x ln
    pol = 6 - 12 + 12 - (0 if not bad("s16") else 12)                                    # lines round a mass: dipole, its point, its push
    L = lambda r, k: math.log(r / ELL[k]); rows = []
    for n, B, r in (("3 T, half a metre", 3, .5), ("magnetar 2e11 T, 1e4 m", 2e11, 1e4)):
        v = [12 * share(B, k) * L(r, k) for k in (0, 1)]; rows.append(v); put("most that G loses: " + n, *v, "-", "computed")
    cap = [(l / 1.0)**2 * 2 * math.log(1 / l) for l in ELL]; ten = 2 * .01 * math.log(10); put("roof for any wide still field 1 m wide", *cap, "-", "estimate")
    x = [share(4.2e23, 0), share(1.3e20, 1)]; hold = [12 * v * .5 * math.log(1 / 6 / v) for v in x]; put("the hold's field, if it were as wide as it may be", *hold, "-", "computed")
    return near(along, -6, 1e-3) and near(across, -12, 1e-3) and near(wave, 6, 1e-9) and pol == 6, "along %.3f, across %.3f, wave +%.2f; %s; roof %s, 10 ell %.3f; hold, wide %s" % (
        along, across, wave, [[g3(v) for v in r] for r in rows], [g3(v) for v in cap], ten, [g3(v) for v in hold])

def s17():
    """a field as small as the hole: clocks in its middle differ by (6/pi) x r/ell from those outside it; next to nothing"""
    k = quad(lambda r: 4 * math.pi * r * r * 6 / (2 * math.pi**2 * r * r), 0, 1)[0] if not bad("s17") else 6
    R = (7.0e-18, 1.77e-16); x = (share(4.2e23, 0), share(1.3e20, 1)); v = [6 * a * r / l for a, r, l in zip(x, R, ELL)]; w = [3 * r / l for r, l in zip(R, ELL)]
    put("small field: 6 x r/ell at the hold", *v, "-", "estimate"); put("the same at b = 1", *w, "-", "estimate")
    return near(k, 12 / math.pi, 1e-9), "shape off by %.3f x r/ell; 6x r/ell: hold %s; b = 1 %s" % (k, [g3(a) for a in v], [g3(a) for a in w])

def s18():
    """beside the plane clocks go slower outward as 2(push across) - (push along): nought at x = 1/3 (plain), 1/2 (b), then the sign turns"""
    a = brentq(lambda x: 2 * (1 - x) - (1 + x), 0, 1); b = brentq(lambda x: 2 / math.sqrt(1 + 2 * x) - math.sqrt(1 + 2 * x), 0, 3)
    c = [brentq(lambda x: 2 * fill(s, round(x, 10))[1] - fill(s, round(x, 10))[0], .2, .6, xtol=1e-4) for s in (1, 20)]
    if bad("s18"): b = 1
    for n, v in (("plain", a), ("(b)", b), ("(b') s=1", c[0]), ("(b') s=20", c[1])): put("clocks' slope beside the plane turns: " + n, field(v, 0), field(v, 1), "T", "computed", "x = %.4f" % v)
    return near(a, 1 / 3, 1e-9) and near(b, .5, 1e-9) and a < c[0] < c[1] < b, "x = %.4f, %.4f; filled %.3f to %.3f; %s; %s T and %s; %s T" % (a, b, *c, *(g3(field(v, k)) for v in (a, b) for k in (0, 1)))

def s19():
    """at the hold's fields everything moves by x: push along +x, across -x in every home; strength and pace -ax"""
    x = 1e-6; F = plane(cosine(4), x); G4 = fill(5, .002); t = [(F[0] - 1) / x, (1 - F[1]) / x, (1 - F[2]) / x, (1 - math.sqrt(F[3])) / x]
    if bad("s19"): t[2] = 1
    one = [share(2.9e23, 0), share(4.2e23, 0), share(.9e20, 1), share(1.3e20, 1)]
    put("moved at the hold, lone push", "%s to %s" % (g3(one[0]), g3(one[1])), "%s to %s" % (g3(one[2]), g3(one[3])), "-", "computed", "half push: twice")
    return near(t[0], 1, 1e-3) and near(t[1], 1, 1e-3) and near(t[2], 1.2, 1e-3) and near(t[3], 1.2, 1e-3) and near((G4[0] - 1) / .002, 1, .01), "per x: %s; lone push %s; half push %s" % (
        ["%.3f" % v for v in t], [g3(v) for v in one], [g3(2 * v) for v in one])

def s20():
    """the same at b = 1 (x = 0.5 of the plane's own half push) and at the most lines, b = 1.418 (x = 1.005)"""
    out = {}
    for x in (.5, 1.418**2 / 2):
        r = math.sqrt(1 + 2 * x); out["(a)", x] = (1 + x, 1 - x, 1, 1, 1); out["(b)", x] = (r, 1 / r, 1 / r, 1 / r, 1 / r)
        p = plane(cosine(4), x); out["(c)", x] = (*p[:3], math.sqrt(p[3]), thick(4, x) / thick(4, 0))
        for s in (1, 20): q = fill(s, x); out["(b') s=%d" % s, x] = (*q[:3], math.sqrt(q[3]), q[4])
    if bad("s20"): out["(b)", .5] = (1.5,) * 5
    for (n, x), v in out.items(): put("%s at b = %.3f: along, across" % (n, math.sqrt(2 * x)), v[0], v[1], "-", "computed", "strength %.3f, pace across %.3f, thickness %.3f" % v[2:])
    return near(out["(b)", .5][1], .7071, 1e-4) and out["(a)", 1.418**2 / 2][1] < 0 < out["(b') s=1", 1.418**2 / 2][1], {"%s b=%.2f" % (n, math.sqrt(2 * x)): ["%.3f" % q for q in v] for (n, x), v in out.items()}

def s21():
    """two hidden ways that cross: the push is still bent down in B^2, light still fades, growth stays under B; changing the ways' names is
    a twin; the crossing's own share pushes across at first, and pulls at the top"""
    L, n = 7.0, 34; y = L * np.sinh(np.linspace(0, 1, n) * 2.2) / np.sinh(2.2); d = np.diff(y); w = np.zeros(n); w[:-1] += d / 2; w[1:] += d / 2; W = np.outer(w, w)
    base = np.arcsin(np.tanh(y)); t1 = np.repeat(base[:, None], n, 1)
    def en(v, S, a, b):
        A = np.zeros((n, n)); Z = np.zeros((n, n)); A[1:, :] = v[:(n - 1) * n].reshape(n - 1, n); Z[:, 1:] = v[(n - 1) * n:].reshape(n, n - 1); e = 0; g = [np.zeros((n, n)), np.zeros((n, n))]
        for i, U in enumerate((A, Z)):
            D0 = np.diff(U, axis=0); D1 = np.diff(U, axis=1); k0 = w[None, :] / d[:, None]; k1 = w[:, None] / d[None, :]; e += .5 * (k0 * D0**2).sum() + .5 * (k1 * D1**2).sum()
            g[i][1:] += k0 * D0; g[i][:-1] -= k0 * D0; g[i][:, 1:] += k1 * D1; g[i][:, :-1] -= k1 * D1; e += .5 * (W * np.cos(U)**2).sum(); g[i] -= .5 * W * np.sin(2 * U)
        ca, cz = np.cos(A)**2, np.cos(Z)**2; f = ca**a * cz**b; r = (W * f).sum(); e += .5 * S * r
        g[0] -= .5 * S * W * a * ca**(a - 1) * np.sin(2 * A) * cz**b; g[1] -= .5 * S * W * b * cz**(b - 1) * np.sin(2 * Z) * ca**a
        return e, np.concatenate([g[0][1:].ravel(), g[1][:, 1:].ravel()]), r
    def run(Ss, a, b):
        v = np.concatenate([t1[1:].ravel(), t1.T[:, 1:].ravel()]); o = []
        for S in Ss:
            z = minimize(lambda q: en(q, S, a, b)[:2], v, jac=True, method="L-BFGS-B", options=dict(maxiter=400, maxfun=500, ftol=1e-11, gtol=1e-5, maxcor=20)); v = z.x; o.append((z.fun, en(v, S, a, b)[2]))
        return o
    Ss = (0, .5, 2, 8, 32, 128, 512); o = run(Ss, 1, 1); R0 = o[0][1]; st = [q[1] / R0 for q in o]; dE = [q[0] - o[0][0] for q in o]
    own = [S * r - e for S, (_, r), e in zip(Ss, o, dE)]; grow = [e / math.sqrt(S) for e, S in zip(dE[1:], Ss[1:])]
    a, b = run((0, 8), 1, 2), run((0, 8), 2, 1); twin = abs((a[1][0] - a[0][0]) / (b[1][0] - b[0][0]) - 1)
    if bad("s21"): st = st[::-1]
    return all(p > q for p, q in zip(st, st[1:])) and own[1] > 0 > own[-1] and twin < 1e-3 and grow[-1] < grow[-2] < grow[2] * 1.2, "S %s: light's strength %s; growth over B %s; own push across %s; twin %.0e" % (
        Ss, ["%.3f" % v for v in st], ["%.2f" % v for v in grow], ["%.2f" % v for v in own], twin)

def s22():
    """home (d): carriers of a turning grow from weight^2/charge on: at 6.4 TeV past the hold's field at 0.667 nm; the W's at 1.09e20 T"""
    f = lambda M: (M * 1e12 * Q)**2 / (C * C * Q * HB); v = [f(6.4), f(.08037), f(.511e-6)]
    if bad("s22"): v[0] = f(5.0)
    put("carriers of 6.4 TeV grow from", v[0], None, "T", "computed"); return v[0] / 4.2e23 > 1.6 and near(v[1], 1.09e20, .01) and near(v[2], 4.41e9, .01), "%s, %s, %s T; over the hold's upper end %.2f" % (*map(g3, v), v[0] / 4.2e23)

def s23():
    """the nearest measurement: whole protons' light on light. f alone feels F^2 only, zeta1 = a/(32 push), zeta2 = 0"""
    tev4 = (1e12 * Q)**4 / (HB * C)**3; push = [p / tev4 for p in PUSH]; M = [p**.25 for p in push]; z = .073 if not bad("s23") else .15
    amax = [32 * z * p for p in push]; have = (1 / 32 / z)**.25; x1 = .01 / amax[1]
    put("fourth root of our plane's push", *M, "TeV", "computed"); put("roof on a from light on light", *amax, "-", "computed", "READ 2311.02725, p. 1: |zeta1| < 0.073 TeV^-4, 95 %")
    put("light's strength can't move by 1 in 100 under", None, field(x1, 1), "T", "computed, on home (b) or (c)"); put("most it can move at the hold", None, amax[1] * share(1.3e20, 1), "-", "computed")
    return near(have, .809, .002) and near(M[1], 10.53, .002), "have %.3f TeV, need %.1f; %.0f TeV: %.1f and %.0f times in energy, %.2e; %.1e in push; strength: 1 in 100 not under %.1e T, at the hold under %.1e" % (
        have, M[1], M[0], M[1] / have, M[0] / have, amax[1], amax[0], field(x1, 1), amax[1] * share(1.3e20, 1))

def s24():
    """how far magnetars and lead on lead are: x, and how many times the field is under x = 1"""
    o = [(share(B, 0), share(B, 1), field(1, 0) / B, field(1, 1) / B) for B in (2e11, 1.5e15 if not bad("s24") else 1.5e18)]
    put("magnetar: x", *o[0][:2], "-", "computed", "2e11 T: record"); put("lead on lead: x", *o[1][:2], "-", "computed", "15 m_pi^2, READ 0907.1396, p. 1, 5, 7: some 1.5e19 gauss")
    return near(o[0][1], 6.2e-26, .01) and o[1][1] < 1e-17, [[g3(v) for v in r] for r in o]

def s25():
    """board's (d): net lines fall with distance squared"""
    r = (7.0e-18, 1.77e-16); d = lambda B, B0, r0: r0 * math.sqrt(B / B0); p = 2 if not bad("s25") else 3
    v = [d(2.9e23, 2.65e20, r[0]), d(4.2e23, 2.65e20, r[0]), d(2.9e23, 1.09e20, r[0]), d(4.2e23, 1.09e20, r[0]), d(2.9e23, 4.41e9, r[0]), d(4.2e23, 4.41e9, r[0]), d(.9e20, 4.41e9, r[1]), d(1.3e20, 4.41e9, r[1])]
    w = [(7.9e27 / 4.2e23), 7.9e27 / 2.9e23, 4.8e23 / 1.3e20, 4.8e23 / .9e20, 1e4**p]
    return near(v[0], 2.3e-16, .02) and near(v[3], 4.3e-16, .02) and 5.5e-11 < v[4] and w[4] == 1e8, "%s m; under the third mark %s" % ([g3(q) for q in v], [g3(q) for q in w[:4]])

CHECKS = [v for k, v in sorted(globals().items()) if k.startswith("s") and k[1:].isdigit()]
def facts():
    """every number of the page: how it is written there, and its value from the code"""
    F, sh, r, w = field, share, (7.0e-18, 1.77e-16), {s: fill_ripple(s) for s in SS}
    half = [F(.5, k) / math.sqrt(2 * v) for k, v in enumerate((.66, .70))]; top = 1.418**2 / 2; tev4 = (1e12 * Q)**4 / (HB * C)**3
    M = [(p / tev4)**.25 for p in PUSH]; have = (1 / 32 / .073)**.25; wide = [HB * C / (8.9e12 * Q * m / M[1]) for m in M]; L = lambda r, k: math.log(r / ELL[k])
    c4 = lambda x: plane(cosine(4), x); X1 = (1.01**2 - 1) / 2; X2 = (1 / .99**2 - 1) / 2; mk = marks(c4, lambda x: thick(4, x) / thick(4, 0)); R = []
    def two(txt, *v): R.extend(zip(txt.split("; "), v))
    two("1.28e28; 8.03e23", F(1, 0), F(1, 1)); two("1.28e27; 8.0e22", F(.01, 0), F(.01, 1)); two("3,000; 4,400", F(X1, 0) / 4.2e23, F(X1, 0) / 2.9e23); two("620; 900", F(X1, 1) / 1.3e20, F(X1, 1) / .9e20)
    two("5.2e-10; 1.1e-9; 1.3e-8; 2.6e-8", sh(2.9e23, 0), sh(4.2e23, 0), sh(.9e20, 1), sh(1.3e20, 1)); two("6.1e-19; 1.5e-10", sh(1e19, 0), sh(1e19, 1)); two("3e-13; 2e-15", *[a / l for a, l in zip(wide, ELL)])
    two("8e3", min(a / b for a, b in zip(r, wide))); two(".0101; .625; .0102; 1.50", X1, .625, X2, 1.5); two(".0101; .0102; .0085; .0085; .0084", *mk[0]); two(".646; 1.81; 1.33; 1.46; 1.28", *mk[1])
    for s, txt in zip(SS, (".0100; .517; .0100; .550; .069; .071; .024", ".0100; .528; .0100; .587; .040; .041; .020", ".0100; .548; .0101; .653; .022; .022; .018", ".0101; .590; .0102; .801; .0103; .0104; .018")):
        gl = lambda i, g, lo, hi: brentq(lambda x: fill(s, round(x, 12))[i] - g, lo, hi, xtol=1e-5)
        two(txt, gl(0, 1.01, .005, .03), gl(0, 1.5, .3, 1), gl(1, .99, .005, .03), gl(1, .5, .2, 1), gl(2, .99, .004, .15), gl(3, .99**2, .002, .08), gl(4, .99, .005, .06))
    two("1.18; 1.31; 1.54; 2.00", *w.values()); two("1.4e28; 1.8e28; 8.7e23; 1.1e24", F(w[1], 0), F(w[20], 0), F(w[1], 1), F(w[20], 1)); two("1.54; 2.00", math.sqrt(2 * w[1]), math.sqrt(2 * w[20]))
    for x, t1, t2, t3, t4 in ((.5, "1.50; 0.50", "1.41; 0.71", "1.40; 0.72; 0.68; 0.69; 0.68", ("1.48; 0.54; 0.94; 0.95; 0.84", "1.43; 0.65; 0.78; 0.84; 0.85")),
                              (top, "2.01; \u22120.01", "1.73; 0.58", "1.71; 0.60; 0.55; 0.57; 0.54", ("1.95; 0.13; 0.90; 0.93; 0.73", "1.80; 0.40; 0.69; 0.81; 0.78"))):
        q = math.sqrt(1 + 2 * x); p = c4(x); two(t1, 1 + x, 1 - x); two(t2, q, 1 / q); two(t3, *p[:3], math.sqrt(p[3]), thick(4, x) / thick(4, 0))
        for s, u in zip((1, 20), t4): v = fill(s, x); two(u, *v[:3], math.sqrt(v[3]), v[4])
    a = lambda s: 2 * (1 - fill(s, .002)[2]) / .002 - (1 - fill(s, .004)[2]) / .004; two("0.15; 0.26; 0.47", a(1), a(2), a(5)); two("7.9e27; 4.8e23; 1.42", *half, 1.418)
    am = [32 * .073 * m**4 for m in M]; two("7e12; 2.9e4; 7.5e-4; 4.7e20", *am, am[1] * sh(1.3e20, 1), F(.01 / am[1], 1)); two("0.81; 1,330; 10.5; 1,640; 13", have, *M, M[0] / have, M[1] / have)
    two("6.9e23", (6.4e12 * Q)**2 / (C * C * Q * HB)); s = lambda y: 2 * fill(y, .351 if y == 1 else .435)[1] - fill(y, .351 if y == 1 else .435)[0]; two(".35; .44", .351 + s(1), .435 + s(20))
    two("1.4e-53; 1.8e-45", *[12 * sh(3, k) * L(.5, k) for k in (0, 1)]); two("8.9e-32; 1.5e-23", *[12 * sh(2e11, k) * L(1e4, k) for k in (0, 1)]); two("1.9e-17; 2.6e-9", *[2 * l * l * math.log(1 / l) for l in ELL]); two("5", 100 * .02 * math.log(10))
    h = (sh(4.2e23, 0), sh(1.3e20, 1)); two("1.2e-7; 2.5e-6", *[6 * v * math.log(1 / 6 / v) for v in h]); two("7e-17; 3e-18", *[6 * v * b / l for v, b, l in zip(h, r, ELL)]); two("3e-8; 5e-11", *[3 * b / l for b, l in zip(r, ELL)])
    two("1.4e-26; 3.5e-18; 2.5e-34; 6.2e-26; 1.5e15", sh(1.5e15, 0), sh(1.5e15, 1), sh(2e11, 0), sh(2e11, 1), 15 * 1e18 * 1e-4); g = lambda B, B0, k: r[k] * math.sqrt(B / B0)
    two("2.3; 2.8e-16; 3.6; 4.3e-16; 5.7; 6.8e-11; 2.5; 3.0e-11", g(2.9e23, 2.65e20, 0) * 1e16, g(4.2e23, 2.65e20, 0), g(2.9e23, 1.09e20, 0) * 1e16, g(4.2e23, 1.09e20, 0), g(2.9e23, 4.41e9, 0) * 1e11, g(4.2e23, 4.41e9, 0), g(.9e20, 4.41e9, 1) * 1e11, g(1.3e20, 4.41e9, 1))
    return R
def words():
    txt = open(os.path.join(HERE, "..", "STRONG-1098.md")).read(); wrong = []
    for s, v in facts():
        q = s.replace(",", "").replace("\u2212", "-"); m, _, e = q.partition("e"); d = len(m.split(".")[1]) if "." in m else 0
        unit = 10.0**(-d + int(e or 0)) if e or d else 10**(len(m) - len(m.rstrip("0")))
        if s not in txt or abs(float(q) - v) > .56 * unit: wrong.append((s, "%.5g" % v))
    lines = txt.split("\n"); long = [i for i, l in enumerate(lines, 1) if len(l) > 121 and not l.startswith("|")]
    print("numbers checked", len(facts()), "wrong", wrong, "long", long, "lines", len(lines) - 1); return 1 if wrong or long or len(lines) > 131 else 0
def main():
    global BAD
    t = time.time(); arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--words": return words()
    if arg == "--mutants":
        left = []
        for c in CHECKS:
            BAD = c.__name__
            try: ok = c()[0]
            except Exception: ok = False
            if ok: left.append(BAD)
        print("broken copies caught: %d of %d" % (len(CHECKS) - len(left), len(CHECKS)), left, "%.0f s" % (time.time() - t)); return 1 if left else 0
    bad_ = 0
    for c in CHECKS:
        t0 = time.time(); ok, out = c(); bad_ += not ok; print("%s %s %.1fs %s\n      %s" % (c.__name__, "ok  " if ok else "FAIL", time.time() - t0, " ".join(c.__doc__.split()), out))
    print("%d of %d, %.0f s" % (len(CHECKS) - bad_, len(CHECKS), time.time() - t))
    if arg == "--tsv":
        f = lambda v: "" if v is None else v if isinstance(v, str) else "%.4g" % v
        with open(os.path.join(HERE, "..", "STRONG-1098.tsv"), "w") as h:
            h.write("what\tell = 0.667 nm (example), or first value\tell = 10.607 um, or second value\tunit\tcheck\tlabel\tnote\n")
            for r in TSV: h.write("\t".join((r[0], f(r[1]), f(r[2]), r[3], r[4], r[5], r[6])) + "\n")
    return 1 if bad_ else 0
if __name__ == "__main__": sys.exit(main())
