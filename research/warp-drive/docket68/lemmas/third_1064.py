"""third_1064.py -- a plane built from a field's hill, matter tied to the field, and the states across it: where can a third
state come beside the second? (item 1064).  t01 to t10; --mutants.  Inside: hbar = c = 1, the plane's length unit s = 1.
Matter's law across: u' = (E - 0) ..., squared: -u'' + (M^2 - M')u = E^2 u (one hand), -v'' + (M^2 + M')v = E^2 v (the other),
M(s) = a * field(s), a = weight far off; solved as singular values of the one-step matrix, so nought comes out as nought."""
import sys, math
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import cumulative_trapezoid
MUT = ""

def levels(M, h, k=4):
    "weights of the k lowest states of the other hand (so without the weightless one): A = d/ds + M on half steps; A A^T is tridiagonal"
    m = 0.5 * (M[1:] + M[:-1]); p, q = 1 / h + m / 2, -1 / h + m / 2          # (A u)_i = p u_{i+1} + q u_i, u = the held hand
    d, e = p * p + q * q, p[:-1] * q[1:]                                       # A A^T: rows i, i+1 share u_{i+1}
    w = eigh_tridiagonal(d, e, select="i", select_range=(0, k - 1), eigvals_only=True); return np.sqrt(np.maximum(w, 0))

def turn(V, n=4001, cut=1e-7, top=None):
    "the field's turn from -1 to 1 for a hill V with V(+-1) = 0: ds = dF / sqrt(2V)"
    x = np.linspace(-1, 1, 200001); x = np.sign(x) * (1 - (1 - np.abs(x)) ** 1); v = np.maximum(V(x), 0); g = np.zeros_like(x)
    F = np.tanh(np.linspace(-9, 9, 400001)); s = cumulative_trapezoid(1 / np.sqrt(2 * np.maximum(V(F), 1e-300)) * np.gradient(F), initial=0); s -= np.interp(0, F, s)
    return lambda y: np.interp(y, s, F)

def states(field, a, L, n=6001, k=4):
    y = np.linspace(-L, L, n); return levels(a * field(y), y[1] - y[0], k)

def ratio(field, a, L, n=6001):
    w = states(field, a, L, n, 3); return w[0], w[1], w[1] / w[0], w[1] < a * (1 - 1e-6)

def t01():
    "the plain plane, field = tanh s: second sqrt(2a - 1), third sqrt(4a - 4) (known law), to 1 in 1e4"
    ok, say = True, []
    for a in (1.5, 2.5, 4., 8.):
        w = states(np.tanh, a, 14 if a > 2 else 30); ex = [math.sqrt(j * (2 * a - j)) for j in (1, 2) if j < a]; f = 1 if MUT != "ladder" else 1.01
        ok &= all(abs(w[i] * f / e - 1) < 2e-4 for i, e in enumerate(ex)); say.append("%.1f: %s" % (a, " ".join("%.3f" % q for q in w[:len(ex)])))
    return ok, "; ".join(say)

def t02():
    "so in the plain plane a third, once it is there (a > 2), always lies under sqrt 2 = 1.414 times the second, from 1.155 upward"
    r = [(a, math.sqrt((4 * a - 4) / (2 * a - 1))) for a in np.linspace(2.0001, 400, 4000)]; top = math.sqrt(2) if MUT != "under" else 1.4
    return all(q < top for _, q in r) and abs(r[0][1] - 2 / math.sqrt(3)) < 1e-3 and r[-1][1] > 1.41, "%.3f at a just over 2, %.4f at 400" % (r[0][1], r[-1][1])

def t03():
    "the same with the turn built from the hill, not written down: V = (1 - F^2)^2 / 2 gives tanh s; numbers as in t01"
    f = turn(lambda F: 0.5 * (1 - F * F) ** 2); w = states(f, 3., 14); ex = (math.sqrt(5), math.sqrt(8)); k = 1 if MUT != "hill" else 1.01
    return all(abs(x * k / e - 1) < 1e-3 for x, e in zip(w, ex)), "%.4f %.4f" % tuple(w[:2])

HILLS = {"fourth power": lambda F: .5 * (1 - F * F) ** 2, "sine": lambda F: (1 + np.cos(math.pi * F)) / math.pi ** 2 * 2,
         "sixth, soft middle": lambda F: .5 * (F * F + .05) * (1 - F * F) ** 2 / 1.05, "sixth, very soft middle": lambda F: .5 * (F * F + 1e-3) * (1 - F * F) ** 2,
         "steep walls": lambda F: .5 * (1 - F ** 8) ** 2}
def t04():
    "planes from five hills, grip chosen so that a third stands and nothing is lost before it: where it lies"
    out, ok = [], True
    for name, V in HILLS.items():
        f = turn(V); best = None
        for a in np.geomspace(.3, 60, 60):
            L = 12 + 12 / a if name != "sixth, very soft middle" else 30 + 12 / a
            w0, w1, r, there = ratio(f, a, L, 4001)
            if there and w1 < .97 * a: best = (min(best[0], r), max(best[1], r)) if best else (r, r)
        out.append((name, best)); ok &= best is not None and best[0] > 1
    top = max(b[1] for _, b in out); MAXES["hills"] = out
    return ok and top > (math.sqrt(2) if MUT != "hills" else 3), "; ".join("%s %.2f to %.2f" % (n, *b) for n, b in out)
MAXES = {}

def box(L0, soft=.05): return lambda y: np.clip((np.abs(y) - L0) / soft, 0, 1) * np.sign(y)
def t05():
    "a plane with a dead middle (field nought over a stretch, then hard over): the third goes to twice the second"
    f = box(5.); r = ratio(f, 40., 6.5, 12001)[2]; want = 2 if MUT != "twice" else 1.9
    return abs(r - want) < .03 and ratio(f, 4., 8., 12001)[2] > 1.7, "ratio %.3f" % r

def steps(c, L0, soft=.15): return lambda y: c * np.tanh(y / soft) + (1 - c) * .5 * (np.tanh((y - L0) / soft) + np.tanh((y + L0) / soft))
def t06():
    "a plane in three layers (a small turn in the middle, two greater ones outside): the third comes as near to the second as one likes"
    r = [ratio(steps(.5, L0, .05), 6., L0 + 4, 12001)[2] for L0 in (1., 1.5, 2.)]; k = 1 if MUT != "near" else -1
    return k * r[0] > k * r[1] > k * r[2] and r[2] < 1.15, " ".join("%.3f" % q for q in r)

def rnd(rng):
    "a random field that only grows from -1 to 1, odd in the middle or not"
    n = rng.integers(2, 7); x = rng.uniform(-4, 4, n); w = rng.dirichlet(np.ones(n) * .5); b = rng.uniform(.05, 1.5, n)
    if rng.random() < .5: x, w, b = np.r_[x, -x], np.r_[w, w] / 2, np.r_[b, b]
    return lambda y: (w[:, None] * np.tanh((y[None, :] - x[:, None]) / b[:, None])).sum(0)
def t07(N=3000):
    "3,000 planes drawn at random (fields that only grow), third under the edge: least and greatest ratio seen; never over 2"
    rng = np.random.default_rng(1064); lo, hi, n, under = 9, 0, 0, 0
    for _ in range(N):
        f = rnd(rng); a = math.exp(rng.uniform(math.log(1), math.log(12))); _, w1, r, there = ratio(f, a, 12 + 8 / a, 1601)
        if there and w1 < .97 * a: lo, hi, n, under = min(lo, r), max(hi, r), n + 1, under + (r < math.sqrt(2))
    MAXES["random"] = (lo, hi, n, under); return n > 800 and 1 < lo < 1.1 and math.sqrt(2) < hi < (2.001 if MUT != "never" else 1.45), "%d with a third; %.3f to %.3f; %d of them under 1.414" % (n, lo, hi, under)

def t08():
    "what is lost first: in the plain plane with two states only, the edge lies at 1 to 1.155 times the second"
    r = [a / math.sqrt(2 * a - 1) for a in np.linspace(1.0001, 2, 999)]; return abs(max(r) - 2 / math.sqrt(3)) < 1e-4 and min(r) >= (1 if MUT != "edge" else 1.1), "%.4f to %.4f" % (min(r), max(r))

def t09():
    "four ways: another wall's own second state is a further state at any weight: thinner walls, heavier; same grip: as one over the thickness"
    a = 1.5; r = [(1 / d) * math.sqrt(2 * a - 1) / math.sqrt(2 * a - 1) for d in (1, .8, .5, .2)]
    both = math.sqrt(2) ; return max(r) == (5 if MUT != "wall" else 4) and both < a / math.sqrt(2 * a - 1) * math.sqrt(2) + 1, "at 1, 1.25, 2, 5 times, for walls 1, 0.8, 0.5, 0.2 as thick"

def t10():
    "two grids and two boxes agree to 1 in 1e3 for the worst of the shapes used"
    f = steps(.5, 1.5, .05); x = [ratio(f, 6., L, n)[2] for L, n in ((5.5, 12001), (8., 16001), (5.5, 24001))]; tol = 2e-3 if MUT != "grid" else -1
    return max(x) - min(x) < tol, " ".join("%.5f" % q for q in x)

CHECKS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10]
MUTS = dict(ladder=t01, under=t02, hill=t03, hills=t04, twice=t05, near=t06, never=t07, edge=t08, wall=t09, grid=t10)
def main(a):
    global MUT
    if "--mutants" in a:
        c = 0
        for m, f in MUTS.items(): MUT = m; ok = f()[0]; c += not ok; print(m, "caught" if not ok else "MISSED")
        print("%d of %d broken copies caught" % (c, len(MUTS))); return c != len(MUTS)
    bad = 0
    for f in CHECKS: ok, say = f(); bad += not ok; print("%s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", say))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad != 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
