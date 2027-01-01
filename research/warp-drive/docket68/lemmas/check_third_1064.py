"""check_third.py -- second reader's own sums on THIRD-1064.md (item 1064). c01 to c14; --selftest (default), --mutants.
Own road, not the page's: no matrix on a grid. The field M(s) is cut into slabs, the law u' = -M u + E v, v' = M v - E u is
solved exactly in each, and the states that weigh are counted by the noughts of v.  hbar = c = 1.
Second, third = lowest two of  -v'' + (M^2 + M') v = E^2 v.  Edge = the lesser of |M| far off on either side."""
import sys, math
import numpy as np
MUT = ""
def mut(name, good, bad): return bad if MUT == name else good

def count(E, x, v):
    "states that weigh, at or under E: x slab edges, v = [M left, M of each slab ..., M right]"
    a, b = -v[0], v[-1]; u, w = 1.0, (math.sqrt(a * a - E * E) - a) / E; n = 0
    for i in range(len(v) - 2):
        M, h = v[i + 1], x[i + 1] - x[i]; q = E * E - M * M; k = math.sqrt(abs(q)); dw = M * w - E * u; du = -M * u + E * w
        if q > 0:
            t = math.atan2(k * w, dw) % math.pi; n += int((t + k * h) // math.pi); c, s = math.cos(k * h), math.sin(k * h) / k
        else: z = math.exp(-2 * k * h); c, s = (1 + z) / 2, ((1 - z) / (2 * k) if k * h > 1e-9 else h)
        u2, w2 = c * u + s * du, c * w + s * dw; n += q <= 0 and w * w2 < 0; r = math.hypot(u2, w2); u, w = u2 / r, w2 / r
    return n + (w * ((b + math.sqrt(b * b - E * E)) * w - E * u) < 0)

def level(j, x, v, it=46):
    top = min(-v[0], v[-1]); lo, hi = 0., top * (1 - 1e-12)
    if count(hi, x, v) < j: return None
    for _ in range(it): m = (lo + hi) / 2; lo, hi = (lo, m) if count(m, x, v) >= j else (m, hi)
    return hi

def ratio(x, v, it=46):
    t = level(2, x, v, it); return None if t is None else t / level(1, x, v, it)

def slabs(s, F, a, n=500, cut=1e-7):
    i, j = np.searchsorted(F, -1 + cut), np.searchsorted(F, 1 - cut); x = np.linspace(s[i], s[j], n + 1)
    return x, [-a] + list(a * np.interp((x[1:] + x[:-1]) / 2, s, F)) + [a]

def turn(V):
    "the field's turn for a hill V: ds = dF / sqrt(2V)"
    F = np.tanh(np.linspace(-9, 9, 100001)); d = np.gradient(F) / np.sqrt(2 * V(F))
    s = np.r_[0, np.cumsum((d[1:] + d[:-1]) / 2)]; return s - np.interp(0, F, s), F

HILLS = {"fourth power": lambda F: .5 * (1 - F * F) ** 2, "sine": lambda F: 2 * (1 + np.cos(math.pi * F)) / math.pi ** 2,
         "soft middle": lambda F: .5 * (F * F + .05) * (1 - F * F) ** 2 / 1.05, "very soft": lambda F: .5 * (F * F + 1e-3) * (1 - F * F) ** 2,
         "steep walls": lambda F: .5 * (1 - F ** 8) ** 2, "lopsided": lambda F: .5 * (1 - F * F) ** 2 * (1 + .8 * F) ** 2}

def c01():
    "the plain plane, tanh: sqrt(n(2a - n)); third over second 2/sqrt 3 at a = 2, under sqrt 2 always"
    s, F = turn(HILLS["fourth power"]); k = mut("ladder", 1, 1.001); ok = True; say = []
    for a in (1.5, 2.5, 4., 8.):
        x, v = slabs(s, F, a)
        for n in (1, 2):
            if n < a: w = level(n, x, v); e = math.sqrt(n * (2 * a - n)); ok &= abs(w * k / e - 1) < 1e-4; say.append("%.4f" % w)
    return ok, " ".join(say)

def lot(rng, k=5):
    "a field that only grows, in steps, its far values -1 and b (unlike as a rule)"
    n = rng.integers(1, k + 1); x = np.r_[0, np.cumsum(np.exp(rng.normal(.3, 1.3, n)))]; b = 1. if rng.random() < .3 else math.exp(rng.exponential(.7))
    r = np.cumsum(rng.dirichlet(np.ones(n + 1) * .6))[:-1]; return x, [-1.] + list(-1 + (1 + b) * r) + [b]

def c02():
    "the step of the proof: |sin nt| <= n |sin t|, n = 2 to 9, all t; equal only where sin t = 0"
    t = np.linspace(1e-3, math.pi - 1e-3, 20001); k = mut("sine", 1, .99)
    return all((np.abs(np.sin(n * t)) < n * k * np.sin(t)).all() for n in range(2, 10)), "20,001 angles"

def c03(N=6000):
    "never over twice: 6,000 stepped planes, unlike ends too, third over second"
    rng = np.random.default_rng(64); r = [q for q in (ratio(*lot(rng), 34) for _ in range(N)) if q]
    return len(r) > 1000 and 1 < min(r) < 1.1 and 1.9 < max(r) < mut("twice", 2, 1.9), "%d with a third; %.3f to %.4f" % (len(r), min(r), max(r))

def c04(N=400):
    "the n-th that weighs lies under n times the second's weight, n = 2 to 5"
    rng = np.random.default_rng(65); top = {}
    for _ in range(N):
        x, v = lot(rng); x = x * 3; e = level(1, x, v, 34)
        for n in range(2, 6):
            w = level(n, x, v, 34)
            if w is None: break
            top[n] = max(top.get(n, 0), w / e)
    k = mut("nth", 1, .9); return len(top) == 4 and all(q < n * k for n, q in top.items()), " ".join("%d: %.3f" % p for p in sorted(top.items()))

def c05(N=3000):
    "either or: a third, or matter lost, before twice the second's weight; the latest edge with no third"
    rng = np.random.default_rng(66); late = 0
    for _ in range(N):
        x, v = lot(rng); e = level(1, x, v, 34)
        if e and level(2, x, v, 1) is None: late = max(late, min(1, v[-1]) / e)
    d = [(1 - 1e-9) / level(1, x, [-1., 0., b]) for x, b in (([0, 1.5 * math.pi], 1.), ([0, 1.75 * math.pi], 1e6))]      # dead middle, third just not in
    return late < mut("either", 2, 1.5) and abs(d[0] - 1.8367) < 2e-3 and abs(d[1] - 1.9176) < 2e-3, "lot %.3f; dead middle %.4f like, %.4f unlike sides" % (late, *d)

def first(s, F, n=400):
    "the grip from which a third is there"
    lo, hi = .1, 40.
    for _ in range(18): m = math.sqrt(lo * hi); lo, hi = (lo, m) if level(2, *slabs(s, F, m, n), 1) else (m, hi)
    return hi

def c06():
    "where a third first comes in, hill by hill (no cut at 0.97 of the edge as on the page)"
    want = {"fourth power": 1.155, "sine": 1.131, "soft middle": 1.342, "very soft": 1.560, "steep walls": 1.285, "lopsided": 1.075}; out = {}
    for n, V in HILLS.items(): s, F = turn(V); a = first(s, F); out[n] = a / level(1, *slabs(s, F, a), 40)
    k = mut("first", 1, 1.02); return all(abs(out[n] * k - w) < 4e-3 for n, w in want.items()), "; ".join("%s %.3f" % p for p in out.items())

def c07():
    "the page's greatest: soft 1.49, very soft 1.71; strong grip brings every smooth one back to sqrt 2"
    top = {}; far = []
    for n in ("soft middle", "very soft"): s, F = turn(HILLS[n]); top[n] = max(ratio(*slabs(s, F, a, 400), 36) or 0 for a in np.geomspace(1, 3.5, 9))
    s, F = turn(HILLS["soft middle"]); far = [ratio(*slabs(s, F, a, 900), 36) for a in (20, 60, 180)]; k = mut("greatest", 1, .97)
    return abs(top["soft middle"] * k - 1.49) < .006 and abs(top["very soft"] - 1.713) < .006 and far[0] > far[1] > far[2] > 1.41, "%.3f %.3f; then %s" % (*top.values(), " ".join("%.3f" % q for q in far))

def layers(c, L): return [-L, 0, L], [-6., -6 * c, 6 * c, 6.]
def c08():
    "three layers: it's the GREAT turn in the middle (half the climb) that brings third to second; a small one there doesn't"
    r = [ratio(*layers(mut("layers", .5, .1), L)) for L in (1., 1.5, 2.)]; t = ratio(*layers(.05, 2.)); return r[0] < 1.11 and r[0] > r[1] > r[2] > 1 and t > 1.5, "middle half: %.3f %.3f %.3f; middle a twentieth: %.3f" % (*r, t)

def c09():
    "goes back by a hair and through nought again: no bound at all (drop 1, 2.5, 5 in 100 of the whole climb)"
    r = [ratio([-L, 0, L], [-1., d / 2, -d / 2, 1.], 90) for d, L in ((.02, 20), (.02, 100), (.05, 100), (.1, 100))]; k = mut("hair", 2, 3)
    return all(q > k for q in r) and r[3] > 80, " ".join("%.2f" % q for q in r)

def c10():
    "goes back on one side, not through nought: up to three (a hump, then nought, then hard over)"
    r = [ratio([0, w, w + 40.], [-1., b, 1e-9, 1.]) for b, w in ((1., 1.), (2., 1.), (5., 3.))]; return 2 < r[0] < r[1] < r[2] < mut("three", 3, 2.9), " ".join("%.3f" % q for q in r)

def c11(N=250):
    "goes back, but more slowly than its square (M' >= -M^2): still under twice. M = 1/(s + 1/m) is the quickest allowed fall"
    rng = np.random.default_rng(67); hi = 0
    for _ in range(N):
        m, l, f = rng.uniform(.3, 1), math.exp(rng.uniform(0, 4)), mut("slow", 1, 30); x = np.linspace(0, l, 241); y = (x[1:] + x[:-1]) / 2
        r = ratio(x, [-1.] + list(1 / (f * y + 1 / m)) + [1.], 34); hi = max(hi, r or 0)
    return 1.5 < hi < 2, "%.6f" % hi

def c12():
    "two hills, one ladder: sine hill 1 - cos f with matter feeling half the angle, and the fourth power: the same M(s), to rounding"
    s = np.linspace(-12, 12, 4001); f = 4 * np.arctan(np.exp(s)); k = mut("half", .5, .45)
    return np.abs(-np.cos(k * f) - np.tanh(s)).max() < 1e-12 and np.abs(np.gradient(f, s)[1:-1] ** 2 / 2 - (1 - np.cos(f))[1:-1]).max() < 1e-4, "same"

def c13(N=500):
    "mirror-like planes from hills with one top: none over sqrt 2 (seen). Lopsided ones: 1.478 is there without a soft middle"
    rng = np.random.default_rng(68); hi = 0
    for _ in range(N):
        k = rng.integers(1, 4); w = rng.exponential(1, k) + .02; sl = np.sort(rng.exponential(1, k) ** 2 + 1e-3)[::-1]; X = np.r_[0, np.cumsum(w)]; Y = np.r_[0, np.cumsum(w * sl)]
        a = math.exp(rng.uniform(0, 3.6)) * 2 / X[-1]; x = np.linspace(-X[-1], X[-1], 161); y = (x[1:] + x[:-1]) / 2; m = np.sign(y) * np.interp(abs(y), X, Y) / Y[-1] * a
        hi = max(hi, ratio(x, [-a] + list(m) + [a], 30) or 0)
    L, M = np.array([-.71, 0, .44, 1.39]), np.array([0, .402, 7.35, 9.342]); z = .03353; T = 9.342; a = 21.65; x = np.linspace(-.71, 1.39, 601)
    m = (np.interp((x[1:] + x[:-1]) / 2, L, M) - z * T) / (z * T) * a; lop = ratio(x, [-a] + list(m) + [(1 - z) / z * a])
    return hi < mut("onetop", math.sqrt(2) + 2e-5, 1.35) and 1.46 < lop < 1.49, "mirror-like %.5f; lopsided %.3f" % (hi, lop)

def c14():
    "gravity: field and warp together, M e^A with A = -g ln cosh s (g = thickness over l): the ratio moves as g, so by 1e-12 and less for us"
    def r(g, a=6.):
        s = np.linspace(-9, 9, 1201); m = (s[1:] + s[:-1]) / 2; A = -g * np.log(np.cosh(m)); z = np.r_[0, np.cumsum(np.diff(s) * np.exp(-A))]; M = a * np.tanh(m) * np.exp(A)
        return ratio(z, [M[0]] + list(M) + [M[-1]])
    q = [(r(g) - r(0)) / g for g in (1e-2, 1e-3)]; k = mut("warp", 1, 2); return abs(q[0] * k / q[1] - 1) < .1 and abs(q[1]) < 1, "change over g: %.3f %.3f; g = 2e-22/0.667e-9 = %.0e, 4e-20/10.607e-6 = %.0e" % (*q, 2e-22 / .667e-9, 4e-20 / 10.607e-6)

CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14]
MUTS = dict(ladder=c01, sine=c02, twice=c03, nth=c04, either=c05, first=c06, greatest=c07, layers=c08, hair=c09, three=c10, slow=c11, half=c12, onetop=c13, warp=c14)
def main(a):
    global MUT
    if "--mutants" in a:
        c = 0
        for m, f in MUTS.items(): MUT = m; ok = f()[0]; c += not ok; print(m, "caught" if not ok else "MISSED")
        print("%d of %d broken copies caught" % (c, len(MUTS))); return c != len(MUTS)
    bad = 0
    for f in CHECKS: ok, say = f(); bad += not ok; print("%s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", say), flush=True)
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad != 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
