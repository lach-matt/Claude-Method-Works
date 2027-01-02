"Second reader's own sums on STICK-1077: k01 to k11. --selftest, --mutants. SI; pairs 0.667 nm; 10.607 um"
import math, random, sys
G, C, QE, EPS, MU, H = 6.6743e-11, 2.99792458e8, 1.602177e-19, 8.854188e-12, 1.256637e-6, 6.62607e-34
CASE = [(0.667e-9, 7.0e-18, 1.05e19), (10.607e-6, 1.8e-16, 4.2e17)]; X = math.sqrt(.5); MUT = None
near = lambda a, b, t: abs(a - b) <= t * abs(b)
m = lambda k: MUT == k
tau = lambda l: 3 * C ** 4 / (4 * math.pi * G * l * l)
pull = lambda l, q, e: q * math.sqrt(2 * tau(l) / e)          # least energy a length of a tie with flux q
LINE = H / QE
def k01():
    "charges for 1/x times the slope 3 E/l, against the README's 4.1e27: 1 in 4e16; 1e18"
    n = [(1 / X) * 3 * E / l / pull(l, QE, EPS) for l, r, E in CASE]; s = [4.1e27 / a * (10 if m("k01") else 1) for a in n]
    return near(s[0], 3.9e16, .1) and near(s[1], 9.9e17, .1), "charges %.2g; %.2g, one in %.2g; %.2g" % (*n, *s)
def k02():
    "what lets go here (p < 1) against an n down our slope: gap (1 + 2q)/sqrt q, 2.83 at the least, for any gravity there (own energy at n is never under one weight)"
    g = min((1 + 2 * q) / math.sqrt(q) for q in (i / 1000 for i in range(1, 9000))); g *= (1.2 if m("k02") else 1)
    return near(g, 2 * math.sqrt(2), 1e-5), "%.4f, in passing %.4f" % (g, g / X)
def k03():
    "a top: slope past it q, pull sqrt q, so it holds what we let go if sqrt q < x: a push under a half of ours at half our gravity, not over twice"
    def holds(q, p=.999999): return p * math.sqrt(q) > (q if not m("k03") else 1) / X
    return holds(.49) and not holds(.51) and not holds(2.1), "threshold q = %.2f" % X ** 2
def k04():
    "n up our slope (the hole thrown to it): slope past it 2q - 1, so any push under ours holds what we let go"
    f = lambda q: math.sqrt(q) * .999999 > (2 * q - 1 if not m("k04") else 2 * q + 1)
    return all(f(q) for q in (.1, .5, .9, .99)) and not f(1.01), "threshold q = 1"
def run(u, end):
    "one wave number, sheet crossed at pace u (its own pace 1), plain steps; kept in units of the body's own field energy"
    dt = 2e-4 * min(1, 1 / u); T = 12 / u; n = int(T / dt); w = 0.
    b = (-1 / (1 + u) if not end else -u / (1 + u)) * math.exp(-u * T)
    for i in range(-n, n):
        t = (i + .5) * dt; src = math.exp(-u * abs(t))
        if not end: db = -(b + src)
        else: db = -b - u * src                       # both ways alike: the end's own stream takes up the jump
        mid = b + .5 * dt * db; f = mid * src
        w += f * u * dt * 2 * ((1 if t < 0 else -1) if not end else 1); b += dt * db
    return -w if end else w
def k05():
    "the brake, by own steps: a charge keeps 2u/(1+u)^2, an end 2u(1+2u)/(1+u)^2"
    o = []; ok = True
    for u in (.3, 1., 4.):
        a, b = run(u, 0), run(u, 1); o.append((u, a, b)); ok &= near(a, 2 * u / (1 + u) ** 2 * (1.1 if m("k05") else 1), .01) and near(b, 2 * u * (1 + 2 * u) / (1 + u) ** 2, .01)
    return ok, "; ".join("u %.1f: %.3f, %.3f" % a for a in o)
def k06():
    "second road to «short by 1e6; 7e8»: four times the field of the most ends a smooth plane bears (3.5e9; 1.3e8, record) against 0.41 E"
    s = []
    for (l, r, E), n in zip(CASE, (3.5e9, 1.3e8)): s.append((1 / X - 1) * E / (4 * (n * LINE) ** 2 / (8 * math.pi * MU * r)) * (100 if m("k06") else 1))
    return near(s[0], 1.2e6, .2) and near(s[1], 7.4e8, .3), "%.2g; %.2g" % tuple(s)
def k07():
    "but 5e14 charges do hold 0.41 E as field: «whatever the charge» is too wide"
    n = [math.sqrt((1 / X - 1) * E * 8 * math.pi * EPS * r) / QE for l, r, E in CASE]
    return all(near(a, 5.1e14 * (2 if m("k07") else 1), .1) for a in n), "%.2g; %.2g" % tuple(n)
def k08():
    "the throw: to n with pull F costs (F - 1)(1 - x) E; there at no speed, so held if F > 1 + 2q = 3: 0.586 E"
    t = (3 - 1) * (1 - X) * (1.1 if m("k08") else 1); s = sum((3 - 1) * math.exp(-(i + .5) * 1e-4) * 1e-4 for i in range(int(.5 * math.log(2) / 1e-4)))
    return near(t, s, 1e-3), "%.3f E" % t
def k09():
    "what the threads take up: F(1 - x) = 0.88 E, thrown 0.59 and fallen 0.29"
    a = 3 * (1 - X); return near(a, 2 * (1 - X) + (1 - X) * (2 if m("k09") else 1), 1e-9), "%.3f E, %.1e; %.1e J" % (a, *(a * c[2] for c in CASE))
def k10():
    "so thrown it turns at n: the pull back is 2 weights; within r of the turn 2 sqrt(r/l) l/c"
    b = [2 * math.sqrt(r / l) * l / C / (r / C) * (1e-4 if m("k10") else 1) for l, r, E in CASE]
    return all(a > 1e3 for a in b), "%.1g; %.1g beats; within l %.1g; %.1g" % (*b, *(c[0] / c[1] for c in CASE))
def k11():
    "no net line, no surplus; a broken thread adds +1 and -1 to n: n's count stays nought, and joined again it is one thread from us to the hole"
    rnd = random.Random(3); ok = True
    for _ in range(500):
        th = rnd.randint(1, 9); br = rnd.randint(0, th); again = rnd.randint(0, br)
        on_n = br * (+1) + br * (-1 if not m("k11") else 0); ours = th - br + again; ns = br - again
        ok &= on_n == 0 and ours + ns == th and ((ours == 0) == (br == th and again == 0))
    return ok, "500 drawings: ours lets go only if all break and none joins again"
ALL = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11]
if "--mutants" in sys.argv:
    c = 0
    for f in ALL: MUT = f.__name__; r = not f()[0]; c += r; print(MUT, "caught" if r else "NOT CAUGHT")
    print(c, "of", len(ALL)); sys.exit(c != len(ALL))
res = [(f.__name__, *f()) for f in ALL]
for r in res: print(r[0], "ok  " if r[1] else "FAIL", r[2])
print(sum(r[1] for r in res), "of", len(res)); sys.exit(not all(r[1] for r in res))
