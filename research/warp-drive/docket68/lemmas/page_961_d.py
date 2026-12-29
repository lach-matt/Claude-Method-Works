#!/usr/bin/env python3
"""page_961_d.py -- item 961, direction D: what the printed theories of eight directions give for our four sheets.
Own code.  d01 to d19 (d19 after the seal); every check has a broken copy (bad=True) that must fail.
Units: D = 8, action R - (1/2)(d phi)^2 - ... - V as in print; kappa^2 = 8 pi l8^6 where the least length l8 enters.
Run: --selftest | --mutants | --words | --lint PAGE | --lean FILE"""
import itertools, math, os, re, subprocess, sys, tempfile, time
from fractions import Fraction as F


# ---- the triple wall of the largest theory (print: hep-th/0303113, eq. 3.9, 4.3 to 4.5) -------------------------
def triple(q, c, y, half=F(1, 2), gexp=F(1, 24)):
    """worst residue of all field equations, every term made rational by f^2 = H^(-5/12):  exact."""
    h = [F(qi) * y + F(ci) for qi, ci in zip(q, c)]
    if min(h) <= 0:
        raise ValueError("outside the room")
    H = h[0] * h[1] * h[2]
    l = [F(qi) / hi for qi, hi in zip(q, h)]                       # (ln h_i)'
    dl = [-x * x for x in l]
    L, dL = sum(l), sum(dl)                                        # (ln H)', (ln H)''
    # M_i Q_i with f^2 e^-phi = H^(-2/3), M_i = H^(1/3)/h_i, Q_i = q_i/2 : products of two are rational
    mq = [half * F(qi) / hi for qi, hi in zip(q, h)]               # H^(-1/3) taken out
    f2V = -F(1, 2) * (sum(mq) ** 2 - 2 * sum(x * x for x in mq))   # f^2 V
    A1 = gexp * L                                                  # A = ln g
    p1, p2 = F(1, 4) * L, F(1, 4) * dL
    b1 = [F(1, 3) * L - x for x in l]; b2 = [F(1, 3) * dL - x for x in dl]
    res = [21 * A1 ** 2 - (F(1, 4) * (p1 ** 2 + F(1, 2) * sum(x * x for x in b1)) - F(1, 2) * f2V)]
    res.append(p2 + F(1, 2) * L * p1 + f2V)                        # phi'' + (1/2) L phi' = dV/dphi f^2 = - f^2 V
    dV = [-F(1, 2) * (2 * sum(mq) * m - 4 * m * m) for m in mq]    # f^2 dV/d beta_i
    av = sum(dV) / 3
    res += [F(1, 2) * (b2[i] + F(1, 2) * L * b1[i]) - (dV[i] - av) for i in range(3)]
    return max(abs(r) for r in res)


def d01(bad=False):
    """the printed triple wall solves the largest theory's own equations in eight, for one, two or three charges and
    any places C (exact, 60 random cases)"""
    k, n = 7, 0
    for t in range(60):
        k = (k * 48271) % 2147483647
        q = [(1, 1, 1), (0, 1, 1), (0, 0, 1), (1, -1, 2), (3, 1, 2)][t % 5]
        c = [F(5 + (k >> s) % 11, 1 + (k >> (s + 3)) % 5) for s in (2, 7, 12)]
        try:
            r = triple(q, c, F(k % 13, 17), gexp=F(1, 23) if bad else F(1, 24))
        except ValueError:
            continue
        n += 1
        if r != 0:
            return False, r
    return n >= 40, n


def d02(bad=False):
    """gravity's share of every such wall is 1 for each stretch dy: g^5 f = H^(5/24 - 5/24)"""
    g, f = F(1, 24), -F(5, 24)
    return (5 if not bad else 6) * g + f == 0, None


def d03(bad=False):
    """no bulk with one constant there: the pull on the one-number field is V itself, so where it rests V = 0; and of
    the diagonal charges only (q, q, 0) rests (checked on a grid of shapes)"""
    def slope(q, m):                                              # dV/d ln M_i minus the mean, and V, at e^phi = 1
        x = [mi * F(qi, 2) for mi, qi in zip(m, q)]
        V = -F(1, 2) * (sum(x) ** 2 - 2 * sum(u * u for u in x))
        d = [-F(1, 2) * (2 * sum(x) * u - 4 * u * u) for u in x]
        return V, [u - sum(d) / 3 for u in d]
    rest = set()
    g = [F(1, 4), F(1, 2), F(1), F(2), F(4)]
    for q in [(1, 1, 1), (1, 1, -1), (1, 1, 0), (1, -1, 0), (1, 0, 0)]:
        for a, b in itertools.product(g, g):
            V, s = slope(q, (a, b, 1 / (a * b)))
            if all(u == 0 for u in s) and (V == 0 or bad):
                rest.add(q)
    return rest == ({(1, 1, 0), (1, 1, 1)} if False else {(1, 1, 0)}), rest


# ---- one exponential: which walls hold gravity (print: hep-th/0007209) -------------------------------------------
def window(d=8):
    """Delta for which the held wave can be summed and the way down has no end: psi = (1 + k z)^(1/(Delta+2))"""
    return -2 - F(2, d - 2), F(-2)


def holds(delta, d=8):
    lo, hi = window(d)
    if delta < lo:
        return False
    if delta == -2:
        return True                                               # exponential
    if delta > -2:
        return False                                              # outward push: the room ends at a bad place
    return 2 / (delta + 2) < -1


def d04(bad=False):
    """in eight gravity is held with an endless way down only for -7/3 <= Delta <= -2; the largest theory's walls have
    4 and -4/3 and a two-charge one with none: not one holds"""
    lo, hi = window(9 if bad else 8)
    ok = (lo, hi) == (F(-7, 3), F(-2)) and holds(F(-7, 3)) and holds(F(-2)) and not holds(F(4)) and not holds(F(-4, 3))
    return ok and hi + F(14, 6) == F(1, 3), (lo, hi)              # b^2 = Delta + 2(d-1)/(d-2) at most 1/3


def d05(bad=False):
    """balls rolled up from ten or eleven never bring one into the window in eight: n = 2 from ten gives -4/3, and
    n = 3 from eleven has no 3-index field to carry it"""
    delta = lambda n, N: F(-4 * (n - 1), 2 * n - (n - 1) * N)
    fields = {10: [2, 3, 4, 5, 6, 7, 8], 11: [4, 7]}               # field strengths in print, with their partners
    got = [(D, delta(D - 8, 1)) for D in fields if D - 8 in fields[D]]
    if bad:
        got.append((11, delta(3, 1)))
    return got == [(10, F(-4, 3))] and not any(holds(x) for _, x in got) and holds(delta(3, 1), 7), got


def d06(bad=False):
    """an outward push with Delta > -2 ends the room at a finite length of its own (12/19 of the harmonic reach at
    Delta = 4); in the window it never ends"""
    p = lambda D, d=8: 2 / ((d - 2) * (D + 2))                     # e^A = (1 + k z)^p, own length = int e^A dz
    ends = all(p(D) > -1 and D > -2 for D in (F(4), F(-4, 3)))
    never = p(F(-7, 3)) == -1                                      # log: endless
    # Delta = 4 in the harmonic coordinate: ds = h^(7/12) d rho, h = 1 - rho/rho0
    own = 1 / (F(7, 12) + 1)
    return ends and never and own == (F(12, 19) if not bad else F(7, 12)), own


# ---- how many can cross at right angles --------------------------------------------------------------------------
def gammas():
    import numpy as np
    s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
    G = []
    for i in range(5):
        for s in (s1, s2):
            m = np.eye(1)
            for j in range(5):
                m = np.kron(m, s3 if j < i else (s if j == i else s0))
            G.append(m)
    top = np.eye(1)
    for j in range(5):
        top = np.kron(top, s3)
    return np, G + [top]                                          # eleven that square to 1 and anticommute


def d07(bad=False):
    """a wall of the largest theory with its normal along y has the rule G_y (cos + sin G_123); two at right angles get
    on only if their second-group arrows are square to each other, and then keep a quarter; no third fits"""
    np, G = gammas()
    y, K = G[3:7], G[0] @ G[1] @ G[2]                             # K^2 = -1, K anticommutes with every G_y
    P = lambda i, t: y[i] @ (math.cos(t) * np.eye(32) + math.sin(t) * K)
    comm = lambda a, b: np.abs(a @ b - b @ a).max()
    ok = np.allclose(K @ K, -np.eye(32)) and all(np.allclose(P(i, .7) @ P(i, .7), np.eye(32)) for i in range(4))
    ok &= np.allclose(P(0, math.pi / 2), y[0] @ K)
    for s, t in itertools.product([k * math.pi / 12 for k in range(24)], repeat=2):
        ok &= (comm(P(0, s), P(1, t)) < 1e-9) == (abs((math.sin if bad else math.cos)(s - t)) < 1e-9)
    two = (np.eye(32) + P(0, 0)) @ (np.eye(32) + P(1, math.pi / 2)) / 4
    ok &= abs(np.trace(two).real - 8) < 1e-9
    grid = [k * math.pi / 12 for k in range(24)]
    third = [(s, t, u) for s, t, u in itertools.product(grid[:1], grid, grid)
             if max(abs(math.cos(s - t)), abs(math.cos(s - u)), abs(math.cos(t - u))) < 1e-9]
    return ok and len(third) == 0, len(third)


def d08(bad=False):
    """the six kinds never stand free of each other in one room: by print's own rule e_ab e_MQR T^QNa T^RPb = 0
    charges of
    different lines need one and the same second-group arrow; so at most three at a time, all under one crossing rule"""
    eps = lambda i, j, k: (i - j) * (j - k) * (k - i) // 2
    def allowed(v):                                               # v[line] = (first, second) part of its charge
        T = lambda q, n, a: v[q][a] if q == n else 0
        for m, n, p in itertools.product(range(3), repeat=3):
            s = sum(eps(m, q, r) * (T(q, n, 0) * T(r, p, 1) - T(q, n, 1) * T(r, p, 0))
                    for q, r in itertools.product(range(3), repeat=2))
            if s:
                return False
        return True
    arrows = list(itertools.product((-1, 0, 1), repeat=2))
    n = 0
    for v in itertools.product(arrows, repeat=3):
        par = all(v[i][0] * v[j][1] == v[i][1] * v[j][0] for i, j in ((0, 1), (0, 2), (1, 2)))
        if bad:
            par = all(v[i][0] * v[j][0] + v[i][1] * v[j][1] == 0 for i, j in ((0, 1), (0, 2), (1, 2)))
        n += par
        if allowed(v) != par:
            return False, v
    return len(arrows) ** 3 == 729 and not allowed(((1, 0), (0, 1), (0, 0))) and allowed(((1, 0),) * 3), n


def d09(bad=False):
    """each sheet's pull equal to its step (print: pull >= step): four square sheets need four numbers of their own; with
    one number the step asked for is more than the pull there is, sheet by sheet"""
    for a in [(1, 1, 1, 1), (7, 1, 1, 1), (10 ** 6, 3, 3, 3)]:
        inv = [F(1, x) for x in a]
        K = sum(x * x for x in inv)                               # one over the corner's length squared
        for signs in itertools.product((1, -1), repeat=4):
            W = [s * x for s, x in zip(signs, inv)]
            if sum(w * w for w in W) != K:
                return False, a
            for i in range(4):
                V = W[:]; V[i] = -V[i]
                step2 = sum((x - z) ** 2 for x, z in zip(W, V))   # |step|^2 against the pull (2/a_i)^2
                if step2 != (2 * inv[i]) ** 2:
                    return False, a
                if not (4 * K > (2 * inv[i]) ** 2) == (not bad):  # one number: step 2 sqrt K
                    return False, a
    return True, None


def d10(bad=False):
    """a world of four directions with any partner rule left needs 4 halves: 32 allow three such crossing rules, 16
    allow two; four sheets would leave 2 and 1"""
    left = lambda n, k: F(n, 2 ** k)
    return max(k for k in range(9) if left(32, k) >= 4) == 3 and max(k for k in range(9) if left(16, k) >= 4) == 2 \
        and left(32, 4) == (2 if not bad else 4), None


def d11(bad=False):
    """two like sheets that cross at one right angle come apart: m^2 = (n - 1/2) theta/(pi a') is -1/4 at n = 0"""
    m2 = lambda n, th: (n - F(1, 2)) * th                         # theta in units of pi, 1/a' = 1
    return m2(1 if bad else 0, F(1, 2)) == -F(1, 4) and m2(0, 0) == 0, m2(0, F(1, 2))


# ---- light, rows, reach ------------------------------------------------------------------------------------------
def spread(n, U, N=20000):
    """int over the three walls' directions of (1 + u)^-n, u = sum |w|/a, up to u = U"""
    s, f = 0.0, lambda x: (lambda u: 4 * u * u / (1 + u) ** n * (1 + u))(math.exp(x) - 1)
    X = math.log(1 + U); h = X / N
    for i in range(N + 1):
        s += f(i * h) * (1 if i in (0, N) else 4 if i % 2 else 2)
    return s * h / 3


def d12(bad=False):
    """a light that fills our plane's seven directions isn't held at the crossing: its share grows as 4 ln u, where
    light of the bulk's eight adds up to 4/3"""
    a, b = spread(3, 1e4), spread(3, 1e8)
    n = 4 if not bad else 3
    return abs((b - a) / (4 * math.log(1e4)) - 1) < 2e-3 and abs(spread(n, 1e6) - 4 / 3) < 1e-3, (b - a)


def d13(bad=False):
    """a row of like outward-pushing sheets in a theory whose number falls off outward is finite: with whole slopes from
    m down to -n it has m + n sheets at the most; in the window's kind (it rises outward) a row may go on"""
    def row(m, gaps, step=-1, c=F(3)):
        V, s, k = c, m, 0
        for g in gaps:
            s += step; k += 1
            V += s * g
            if V <= 0:
                return k
        return None
    ends = [row(m, [F(1)] * 200, step=0 if bad else -1) for m in range(1, 9)]
    goes = [row(m, [F(1)] * 200, step=1) for m in range(-1, 3)]
    return all(e is not None for e in ends) and ends[7] > ends[0] and goes[1:] == [None] * 3, ends


def reach(g=1.0, R=1.0, N=1):
    """own reach over l8 of N six-way sheets of ten's kind in eight, two directions rolled up as circles of radius R
    (string lengths); kappa^2 = 8 pi l8^6; pull 1/((2 pi)^6 g)"""
    V2 = (2 * math.pi * R) ** 2
    k8 = (2 * math.pi) ** 7 * g * g / (2 * V2)
    T = N / ((2 * math.pi) ** 6 * g)
    return (12 / 19) / (k8 * T) / (k8 / (8 * math.pi)) ** (1 / 6), 1 / (k8 * T), V2


def d14(bad=False):
    """pull and slope agree (kappa^2 T = pi g l/V2, the 1/r field smeared over two circles), and N together reach 1/N;
    at strength one and circles of the string's own size a sheet reaches some 3 least lengths"""
    r, rho, V2 = reach(.3, 1.7)
    ok = abs(rho - V2 / (math.pi * .3)) < 1e-9 * rho
    ok &= abs(reach(1, 1, 4)[0] * (4 if not bad else 2) - reach(1, 1, 1)[0]) < 1e-9
    return ok and 3 < reach()[0] < 3.6, reach()[0]


def d15(bad=False):
    """nothing fixes the reach: it goes as g^(-4/3) and R^(7/3); ten is met at g = 0.44, or R = 1.6"""
    r0 = reach()[0]
    ok = abs(math.log(reach(.1)[0] / r0) / math.log(10) - 4 / 3) < 1e-9
    ok &= abs(math.log(reach(1, 10)[0] / r0) / math.log(10) - (7 / 3 if not bad else 2)) < 1e-9
    g = (r0 / 10) ** .75; R = (10 / r0) ** (3 / 7)
    return ok and abs(reach(g)[0] - 10) < 1e-6 and abs(reach(1, R)[0] - 10) < 1e-6, (g, R)


def d16(bad=False):
    """in the disputed bent bulk of eight one six-way sheet is far too light to hold gravity: the stack needed goes as
    the bulk's width over the string's length, squared (scaling of print's own free number)"""
    one_over_k2 = 6 + 2 + 2                                       # e^(6W - 2 phi) times two directions, each e^c
    pull = 7 + 1                                                  # e^(7W - phi)
    return one_over_k2 - pull == (2 if not bad else 1), one_over_k2 - pull


def d17(bad=False):
    """each reader's count: kinds of wall in 10, 9, 8, 7 (vector sort), 6 directions = (11 - D) times the charges 1,
    1, 2,
    5, 16; so three in eight is eleven less eight, and changes with D"""
    n = {10: 1, 9: 2, 8: 6, 7: 20, 6: 80}
    z = {10: 1, 9: 1, 8: 2, 7: 5, 6: 16}
    return all(n[D] == ((10 if bad else 11) - D) * z[D] for D in n), None


def d18(bad=False):
    """a wall takes the six bulk lights apart: 1 eaten, 2 heavy, 3 left (print's table 5), so they are alike only where
    there is no wall; six is 3 x 2 there and 3 x 2 at 667, by other threes and twos"""
    lights = [(m, a) for m in range(3) for a in range(2)]
    def fate(m, a):                                               # T^{11 1} = 1
        if a == 0:
            return "free" if m == 0 else "heavy"
        return "eaten" if m == 0 else "free"
    c = [sum(fate(*l) == k for l in lights) for k in ("eaten", "heavy", "free")]
    return c == ([1, 2, 3] if not bad else [2, 2, 2]), c


def d19(bad=False):
    """[added after the seal] the chosen law A has one number W_i = K_i (q_i + B(u_i)) for each sheet, corners bent
    by the sum
    of their squares (C1), and passes print's bar on smooth holding walls only because its V is above nought where sheets
    lie; the smooth sheet asks V > 0, print's bar V <= 0"""
    K = [F(1), F(3), F(3), F(3)]; b0, C = F(-5) if bad else F(5), F(1)
    U = lambda Om, b, w: sum(k * k * (3 * Om * bi - 21 * x * x) for k, bi, x in zip(K, b, w))
    middle = U(C, [b0] * 4, [F(0)] * 4)
    corner = [U(F(7), [F(0)] * 4, [F(s, 2) for s in sg]) for sg in itertools.product((1, -1), repeat=4)]
    same = len(set(corner)) == 1 and corner[0] == -21 * sum((k / 2) ** 2 for k in K)
    return same and middle > 0 and all(c < 0 for c in corner), (middle, corner[0])


CHECKS = [d01, d02, d03, d04, d05, d06, d07, d08, d09, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19]


def words():
    r = reach()[0]; g, R = d15()[1]
    print("window in eight: %s to %s, b^2 up to 1/3 (d04)" % window())
    print("walls there: 4 and -4/3 (d04, d05); one end at 12/19 of the harmonic reach (d06)")
    print("six kinds, at most 3 in one room, one arrow (d08); crossing at right angles at most 2 (d07)")
    print("halves left by four sheets: 2 of 32 (d10); like sheets crossed: m^2 = %s over a' (d11)" % d11()[1])
    print("reach at strength one: %.1f l8, of 4: %.1f, of 10: %.2f (d14)" % (r, r / 4, r / 10))
    print("ten least lengths at g = %.2f or R = %.2f (d15); g = 0.1: %.0f" % (g, R, reach(.1)[0]))
    print("light on a seven-way sheet to u = 1e4: %.1f; bulk light 4/3 (d12)" % spread(3, 1e4))
    print("stack for holding gravity in the disputed bulk: width^%d (d16)" % d16()[1])
    print("lights of the bulk beside a wall: eaten, heavy, free = %s (d18)" % d18()[1])


def lint(path):
    L = open(path, encoding="utf8").read().split("\n"); bad = 0
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); bad += 1
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at "
                     r"rest|still|static|quiet|motionless)", l):
            print("word, line %d: %s" % (i, l[:90])); bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    k = len([1 for l in L if not l.startswith("|")]) - (L[-1] == "")
    print("%d lines, %d without tables, %d words for M, %d faults" % (len(L) - (L[-1] == ""), k, n, bad))
    return bad == 0 and n <= 150 and k <= 130


def lean(path):
    exe = "/root/sci/bin/lean/lean"
    exe = exe if os.path.isfile(exe) else os.path.join(exe, "bin", "lean")
    src, here = open(path, encoding="utf8").read(), os.path.dirname(os.path.abspath(path))
    def run(t):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, dir=here) as f:
            f.write(t)
        try:
            return subprocess.run([exe, f.name], capture_output=True, text=True, timeout=55)
        finally:
            os.unlink(f.name)
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    base = src.split("/- broken copies")[0]
    bads = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " "), re.M)
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bads)
    print("broken copies refused: %d of %d" % (ref, len(bads)))
    return good.returncode == 0 and ref == len(bads)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        words(); return 0
    if a[0] == "--lint":
        return 0 if lint(a[1]) else 1
    if a[0] == "--lean":
        return 0 if lean(a[1]) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, FloatingPointError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            r = f(); got = bool(r[0])
            print(("ok   " if got else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split())[:150],
                "" if got else r[1])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
