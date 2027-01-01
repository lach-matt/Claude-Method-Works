#!/usr/bin/env python3
"""CHECK-GEOMSHARE-1010: second reader's own sums on GEOMSHARE-1010. Amounts, counts and maps only; nothing here finds, sorts, reads or uses a share.
python3 check_geomshare_1010.py --selftest | --mutants | --words      reads only, writes nothing, one thread"""
import os, sys, math, random, re
sys.dont_write_bytecode = True
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
W = os.environ.get("GEOMSHARE", os.path.join(os.path.dirname(HERE), "W"))
L2, PI = math.log(2), math.pi
NLONG, NSHORT = 2.5e28, 1.4e28                                    # READ, CODE-939.md
ELL = (.667e-9, 10.607e-6)
MUT = ""
def m(k): return MUT == k
def near(a, b, t=.01): return abs(a - b) <= t * abs(b)

# ---------------------------------------------- looks of whole-number kind: a look is a word of bits, x below, z above
def rank(rows):
    piv, r = [], 0
    for v in rows:
        for p in piv: v = min(v, v ^ p)
        if v: piv.append(v); r += 1
    return r
def meets(a, b, n):
    """1 if the two looks shut each other out"""
    k = (1 << n) - 1
    return (bin((a & k) & (b >> n)).count("1") + bin((a >> n) & (b & k)).count("1")) & 1
def stirring(qs, rng):
    L = []
    for _ in range(6 * len(qs) + 20):
        L.append(("c", *rng.sample(qs, 2)))
        for _ in (0, 1): q = rng.choice(qs); L.append((rng.choice("hs"), q, q))
    return L
def go(v, n, L):
    for g, a, b in L:
        x, z = v >> a & 1, v >> (n + a) & 1
        if g == "h":
            if x != z: v ^= (1 << a) | (1 << (n + a))
        elif g == "s":
            if x: v ^= 1 << (n + a)
        else:
            if v >> (n + b) & 1: v ^= 1 << (n + a)
            if x: v ^= 1 << b
    return v
def entropy(ties, n, part):
    out = sum((1 << q) | (1 << (n + q)) for q in range(n) if q not in part)
    return len(part) - (len(ties) - rank([t & out for t in ties]))
def common(ties, n, a, b): return entropy(ties, n, a) + entropy(ties, n, b) - entropy(ties, n, a | b)

def told(lst, room, glow, x, kind, rng):
    """a list of lst bits and a filling, x of it tied to n's share; stirred; glow goes; what hole and share tell of the list"""
    T = room + glow; n = lst + T + x; U = stirring(list(range(lst, lst + T)), rng)
    ties = [(1 << (n + i)) | (1 << (n + lst + i)) for i in range(lst)]
    for j in range(T - lst):
        q = 2 * lst + j
        if j < x:
            ties.append((1 << (n + q)) | (1 << (n + lst + T + j)))
            if kind == "pairs": ties.append((1 << q) | (1 << (lst + T + j)))
        else: ties.append(1 << (n + q))
    ties = [go(t, n, U) for t in ties]
    return common(ties, n, set(range(lst)), set(range(lst, lst + room)) | set(range(lst + T, n)))

def fitted(lst, room, glow, rng, blind=False):
    """plain copies, laid out beforehand in the looks that fit a known stirring: how much of the list do hole and copies tell?"""
    n = room + glow; U = stirring(list(range(n)), rng); inv = U[::-1]
    rows = [go(1 << q, n, inv) for q in range(room)] + [go(1 << (n + q), n, inv) for q in range(room)]
    for b in range(lst):                                          # looks of the hole that leave the list's own look alone
        k = next((i for i, r in enumerate(rows) if r >> b & 1), None)
        if k is not None: p = rows.pop(k); rows = [r ^ p if r >> b & 1 else r for r in rows]
    V = []
    for b in range(lst):
        k = next((i for i, r in enumerate(rows) if r >> (n + b) & 1), None)
        if k is not None: p = rows.pop(k); f = lambda r: r ^ p if r >> (n + b) & 1 else r; rows = [f(r) for r in rows]; V = [f(r) for r in V] + [p]
    def split(K):
        pr = []; K = K[:]; lone = []
        while K:
            a = K.pop(); j = next((i for i, r in enumerate(K) if meets(a, r, n)), None)
            if j is None: lone.append(a); continue
            b = K.pop(j); pr.append((a, b)); K = [r ^ (b if meets(r, a, n) else 0) ^ (a if meets(r, b, n) else 0) for r in K]
        return pr, lone
    spare, _ = split(rows)
    for a, b in spare: V = [r ^ (b if meets(r, a, n) else 0) ^ (a if meets(r, b, n) else 0) for r in V]
    pr, done = split(V)
    for a, b in pr:
        if spare: p, q = spare.pop(); done += [a ^ p, b ^ q]
        else: done.append(a)
    if blind: done = [1 << (n + lst + i) for i in range(len(done))]
    N = lst + n + len(done); k = (1 << n) - 1; listz = ((1 << lst) - 1) << n
    lift = lambda v: ((v & k) << lst) | ((v >> n) << (N + lst))
    ties = [(1 << (N + i)) | (1 << (N + lst + i)) for i in range(lst)] + [lift(v & ~listz) | (1 << (N + lst + n + i)) for i, v in enumerate(done)]
    ties = [go(t, N, [(g, a + lst, b + lst) for g, a, b in U]) for t in ties]
    return common(ties, N, set(range(lst)), set(range(lst, lst + room)) | set(range(lst + n, N))), len(done)

def k01():
    """relations between a universe's own conditions: as many as amounts less rulers; move the amounts and keep them, and every one stays"""
    dim = {"hbar": (1, 2, -1), "pull": (1, 3, -2), "electron": (1, 0, 0), "core": (1, 0, 0), "c": (0, 1, -1), "G": (-1, 3, -2), "warmth": (1, 2, -2)}
    M = np.array(list(dim.values()), float); free = len(dim) - np.linalg.matrix_rank(M)
    rel = np.array([[-1, 1, 0, 0, -1, 0, 0], [0, 0, 1, -1, 0, 0, 0], [2, -2, -1, 0, 0, 0, 1], [0, -1, 0, 2, 0, 1, 0]], float)     # light; weight beside weight; warmth over light^2 x electron; gravity beside light
    if m("k01"): rel[2, 1] = -1
    u = np.random.default_rng(1).normal(size=(50, 3)) @ M.T        # fifty universes, all seven amounts moved
    return free == 4 and np.linalg.matrix_rank(rel) == 4 and np.abs(u @ rel.T).max() < 1e-9 and np.abs(u).min(1).max() > 0, \
        "seven conditions, %d relations: light's strength, weight beside weight, warmth over light^2 x electron's weight, gravity beside light; fifty sets of conditions, one set of relations" % free
def k02():
    """by hand, one bit: list l, filling f; the hole keeps one of two. Its three looks are ZX, XX, YI"""
    X, Z = 1, 2; looks = [(Z, X), (X, X), (X | Z, 0)]
    def can(known): return any(l == Z and (f == 0 or f in known) for l, f in looks)
    r = [can(()), can((Z,)), can((X,)), can((X, Z, X | Z))]
    if m("k02"): r[1] = can((X,))
    return r == [False, False, True, True], "blank no, a copy in the plain look no, a copy in the look that fits yes, a full pair yes"
def k03():
    """a hole at its list's own size: pairs tell list + ties - glow, blind copies nothing"""
    rng = random.Random(2); p = [told(40, 40, 56, x, "pairs" if not m("k03") else "copies", rng) for x in (0, 40, 48, 56)]; c = [told(40, 40, 56, x, "copies", rng) for x in (40, 48, 56)]
    return all(abs(a - b) <= 2 for a, b in zip(p, (0, 24, 32, 40))) and max(c) <= 1, "pairs 0, 40, 48, 56 tell %s of 40; blind copies 40, 48, 56 tell %s" % (p, c)
def k04():
    """the counter-case: copies laid out to fit a known stirring of whole-number kind tell room - list/2: half at own size, all from 1.5"""
    rng = random.Random(4); r = [fitted(40, R, 56, rng, m("k04")) for R in (40, 48, 60, 64)]
    return all(abs(t - w) <= 2 for (t, _), w in zip(r, (20, 28, 40, 40))), "room 40, 48, 60, 64 of a list of 40, glow 56: told %s with %s copies" % ([t for t, _ in r], [c for _, c in r])
def k05():
    """for nearly every stirring no layout of copies helps: the filling has to leave so many bits free, and the list leaves far more (READ, quant-ph/0407049, Th. IV.1)"""
    d = NSHORT; a = 1.0; spare = math.log2(1753 * (d / a) ** 2.5) if not m("k05") else d * 2
    return spare < 1e3 < NSHORT, "%.0f bits free are enough for 'each state is full to a bit or two'; the list leaves 1.4e28" % spare
def k06():
    """ties = told + glow - room. On all lines a stream that keeps the size is root 2 as warm as the hole: glow root 2 for each bit written, whatever the hole's size"""
    both, one = 2.0, 1.0; warm = math.sqrt(both / one); glow = both / (one * warm)        # power goes as warmth^2, bits as warmth; glow leaves on two sides
    need = lambda n, room, g: max(0.0, n + g - room)
    own, lng, held = need(NSHORT, NSHORT, glow * NSHORT), need(NSHORT, NLONG, glow * (NSHORT if not m("k06") else NLONG)), need(NSHORT, NLONG, glow * NLONG)
    return near(glow, 1.414) and near(own, 1.98e28) and near(lng, .88e28, .02) and near(held, 2.43e28) and near(need(1, 1 + glow, glow) + 1, 1), \
        "own hole %.2e, the long code's hole %.2e (the page's %.2e is for a write as long as the long code's); none from %.1e of room" % (own, lng, held, NSHORT * (1 + glow))
def k07():
    """whose doing is 3.5e28 -> 2.0e28: the code's alone; and what the short N makes of the page's figures with the long one"""
    f = NSHORT / NLONG; new = (112 * f, 4.5e14 * f, 2.37e-11 * f ** (-1 / 3 if not m("k07") else 1 / 3), 12000 / NSHORT)
    return near(1.98 / 3.54, f, .01) and near(new[0], 63, .01) and near(new[2], 2.87e-11, .01), "x %.2f; N in %.0f; %.1e m3; within %.1e m; 12,000 bits %.0e of N; E x %.2f" % (f, *new, f ** (2 / 3))
def k08():
    """the 26 of paper/constants26 D1, sorted again; dark energy has two walls; the strong angle isn't among them"""
    D1 = dict(couplings=3, dark=1, higgs=2, quarkmix=4, leptonmix=4, quarks=6, leptons=6)
    count = ["light (of two couplings)", "strong pull beside gravity", "electron", "up+down", "down-up", "strange", "dark energy"]
    free = 1 + D1["higgs"] + D1["quarkmix"] + D1["leptonmix"] + 3 + 2 + 3
    life = lambda g, ell: PI * ell / 2.998e8 / math.sqrt(g * g - 1)                       # READ, ANYN-1001.md: the push too weak for the pull
    small = [life(2, e) for e in ELL]
    d = lambda th: -.58 + 1.87 / (math.cos(th / 2) * math.sqrt(1 + .36 ** 2 * math.tan(th / 2) ** 2))         # n - p over the strong angle (READ, 2006.12321, eq. 2.10)
    hi = d(3.1)
    if m("k08"): free -= 1
    return sum(D1.values()) == 26 and free == 19 and free + len(count) == 26 and near(small[0], 4.0e-18, .05) and .51 < d(0) < d(2) < hi < 7.6, \
        "26 = 7 + 19; with twice our pull and our push the sky falls in after %.0e; %.0e s; n - p %.2f, %.2f, %.1f MeV at strong angle 0, 2, 3.1" % (*small, d(0), d(2), hi)
def k09():
    """'not by 1 in 1e11': the muon's mark grows as charge squared"""
    a = 7.2973525693e-3; h = 8 / (15 * PI) * a ** 3 / 206.768 ** 2; z = {k: h * v ** (2 if not m("k09") else 0) for k, v in (("hydrogen", 1), ("iron", 26), ("iodine", 53))}
    return near(h, 1.5e-12, .05) and z["iodine"] > 1e-9, ", ".join("%s %.1e" % x for x in z.items()) + " of the innermost depth"
def k10():
    """going on the same, by the page's own rule (speeds within twice: barrier over warmth within 1.7 in 100)"""
    a = 7.2973525693e-3; T = 310.15; tol = L2 / math.log(1.380649e-23 * T / 6.62607015e-34 * 86400)
    w = {k: [math.sqrt(1 + s * tol / (a * z) ** 2) for s in (-1, 1)] for k, z in (("iron", 26), ("iodine", 53))}
    alone = (5 / T / 2, 5 / T) if not m("k10") else (5 / T, 5 / T)
    fast = math.exp(.01 * L2 / tol)
    return near(tol, .0168, .02) and near(w["iron"][0], .73, .02) and near(w["iron"][1], 1.21, .01) and near(w["iodine"][1], 1.055, .01) and near(alone[0], .0081, .02), \
        "iron %.2f to %.2f, iodine %.2f to %.2f; the page's 1 in 100 is %.1f times the speed; with warmth held, light %.1f and electron %.1f in 100" % (*w["iron"], *w["iodine"], fast, 100 * alone[0], 100 * alone[1])
def k11():
    """the electron's weight by another road: a hydrogen's hop, whose swing (0.18 eV, stretch 2,900/cm) goes as the root of the weights' ratio"""
    s = .5 * 2900 * 1.4388 / 310.15; f = lambda r: s * (math.sqrt(r) - 1)
    lo, hi = (1 - L2 / s) ** 2, (1 + L2 / s) ** 2
    if m("k11"): lo, hi = 1 - L2 / s, 1 + L2 / s
    h = math.exp(s * (1 - 1 / math.sqrt(2)))
    return near(lo, .81, .02) and near(hi, 1.22, .02) and 6 < h < 8, "twice or half the speed at %.2f and %.2f; at the page's 0.87 and 1.15 it is %.2f and %.2f; the same swing gives %.1f for heavy hydrogen (seen: some 7)" % (lo, hi, math.exp(f(.87)), math.exp(f(1.15)), h)

def nats(X, P):
    L = np.linalg.cholesky(X); v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ P @ L), .25)); a, b = v + .5, np.maximum(v - .5, 1e-300)
    return float(np.sum(a * np.log(a) - b * np.log(b)))
def k12():
    """the bulk's wave, own road: what a slab shares with all the rest, and so what the two halves share; then the page's figures"""
    def I(x, n):
        mu = x / n; k = 2 * PI * np.arange(1 << 14) / (1 << 14); w = np.sqrt(mu * mu + 4 * np.sin(k / 2) ** 2); cx, cp = np.fft.ifft(1 / (2 * w)).real, np.fft.ifft(w / 2).real
        def S(q): i = np.arange(q); d = np.abs(i[:, None] - i); return nats(cx[d], cp[d])
        return S(min(int(n + 6 / mu), 420)) - S(n)
    xs = np.linspace(.15, 5, 24); c = np.trapezoid(xs ** (2 if not m("k12") else 1) * np.array([I(x, 12) for x in xs]), xs) / (2 * PI ** 2)
    bits = c / 2 * 5 / L2; gap = [(math.sqrt(2) - 1) * e for e in ELL]; body = [bits * .07 / g ** 3 for g in gap]; room = [NLONG * g ** 3 / bits for g in gap]; d = (bits * .07 / NLONG) ** (1 / 3)
    return near(c, 1.31e-3, .03) and near(body[0], 1.57e25, .03) and near(room[0], 112, .03) and near(d, 2.37e-11, .02), \
        "%.2e nats for a volume of gap cubed; %.1e; %.1e bits in a body's room, all the depth behind counted; N in %.0f; %.1e m3; within %.1e m" % (c, *body, *room, d)
def k13():
    """two thin places in a plain closed room, own modes: in common ever more, hardly a full pair; and summed over all waves"""
    D = math.sqrt(2) - 1; out = []
    for wd, h in ((.2, .0125), (.1, .00625)):
        n = int(round(2 / h)) | 1; j = np.arange(n); U = np.cos(PI * (j[:, None] + .5) * j / n) * math.sqrt(2 / n); U[:, 0] /= math.sqrt(2); wj = 2 * np.sin(PI * j / (2 * n)) / h
        z = (j - n // 2) * h; A, B = (np.where(abs(z - c) <= wd / 2 + 1e-9)[0] for c in (0, D)); a = len(A); s = np.r_[np.ones(a), -np.ones(len(B))]
        def both(k):
            w = np.sqrt(wj ** 2 + k * k); V = U[np.r_[A, B]]; X, P = (V / (2 * w)) @ V.T, (V * (w / 2)) @ V.T; L = np.linalg.cholesky(X)
            Q = P * s[:, None] * s if not m("k13") else P; v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ Q @ L), 1e-30))
            return nats(X[:a, :a], P[:a, :a]) + nats(X[a:, a:], P[a:, a:]) - nats(X, P), float(np.sum(np.maximum(0, -np.log(2 * v))))
        ks = np.geomspace(.05, 20, 16); r = np.array([both(k) for k in ks]); t = [np.trapezoid(ks ** 3 * r[:, i], np.log(ks)) for i in (0, 1)]
        out.append((both(.1), t[1] / (t[0] / 2)))
    (p, sp), (q, sq) = out
    return .5 < p[0] < 1.2 and .005 < p[1] < .02 and 1e-5 < q[1] < 2e-4 and sq < .01 < sp, \
        "long waves: %.2f nats in common, pairs %.3f; half as thick %.2f and %.0e; over all waves pairs are %.2f and %.0e of the most they could be" % (*p, *q, sp, sq)
def k14():
    """280 and 12,000 again: errors as printed in PDG (recalled), and the bulk's finest steps (READ, CELLS-872.md)"""
    err = [1.5e-10, 1.7e-4, 7.6e-3, 2.2e-5, 2e-2, 2.6e-7, 9e-4, 3e-3, 2e-2, 3e-2, 2e-2, 4e-2, 3e-2, 3e-2, .2, 3e-2, 1e-2, .5, 3e-10, 2.2e-8, 7e-5, 4e-2, 1e-2, 8e-3, 4e-3, 2e-3]
    b = sum(math.log2(1 / e) for e in err); rng = sum(math.log2(50) for _ in err); fine = [30 * math.log2(s * e) for s, e in ((2.2e61, 50), (3e122, 200))]
    if m("k14"): b *= 2
    return len(err) == 26 and 230 < b < 330 and 6000 < fine[0] < 6500 and 12000 < fine[1] < 12600, "%.0f bits by the errors alone, %.0f with room to roam over 50 e-folds each; %.0f to %.0f by the bulk" % (b, b + rng, *fine)
def k15():
    """charge for charge is no whole number by itself: off by e, a body's spare charge pushes it apart; held if the push stays under 1e5 Pa"""
    n, R = 2.2e28, .5; q = math.sqrt(1e5 * 32 * PI ** 2 * 8.8541878128e-12 * R ** 4); e = q / (n * 1.602176634e-19)
    if m("k15"): e = q / 1.602176634e-19
    return 1e-13 < e < 1e-11, "off by up to %.0e a body holds together; so this amount, too, has walls, only very near ones" % e

CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15]

def words():
    print("the changes of words have been carried (WORDS-1010.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    page = open(os.path.join(HERE, "CHECK-GEOMSHARE-1010.md"), encoding="utf-8").read(); bad = n = 0
    for f, cell in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\*\* \| (.*) \|$", page, re.M):
        path = next(p for p in (os.path.join(W, f), os.path.join(D68, f)) if os.path.exists(p)); txt = open(path, encoding="utf-8").read()
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)
        if cell.count("«") != 2 * len(pairs) or cell.count("»") != 2 * len(pairs): bad += 1; print("odd marks", f)
        for old, new in pairs:
            old, new = old.replace("¦", "|"), new.replace("¦", "|"); n += 1; k = txt.count(old)
            if k != 1 or new in txt or old == new: bad += 1; print("  %s: stands %d times: %s" % (f, k, old[:90]))
    lines = [l for l in page.rstrip("\n").split("\n") if not l.startswith("|")]; far = [(i, len(l)) for i, l in enumerate(lines, 1) if len(l) > 121]; last = page.split("**For M, in plain words.**")[-1]
    print("%d old texts, %d wrong; %d lines outside tables, too long: %s; last paragraph %d words, questions %d" % (n, bad, len(lines), far, len(last.split()), last.count("?")))
    return not bad and not far and len(lines) <= 75 and len(last.split()) <= 130 and "?" not in last

def main():
    global MUT
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--words": sys.exit(not words())
    good = 0
    for f in CHECKS:
        if a == "--mutants":
            MUT = f.__name__
            try: ok = not f()[0]
            except Exception: ok = True
            print(f.__name__, "caught" if ok else "MISSED")
        else: ok, say = f(); print("%s %s  %s\n      %s" % (f.__name__, "ok  " if ok else "FAIL", " ".join(f.__doc__.split()), say))
        good += bool(ok)
    print("%d of %d" % (good, len(CHECKS))); sys.exit(good != len(CHECKS))

if __name__ == "__main__": main()
