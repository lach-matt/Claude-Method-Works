#!/usr/bin/env python3
"""LINK-943: is the two skies' weight on each other part of the answer?  Own code, own sums.
   --selftest: every check;  --mutants: every check has a broken copy that must fail;  --words: the page's numbers stand
   in the page;  --lean: Link943.lean passes, and its broken copies are refused.  Pairs: smallest; largest l."""
import itertools, math, os, subprocess, sys, tempfile
import numpy as np
from scipy.integrate import quad
from scipy.special import jv, yv, j1

HERE = os.path.dirname(os.path.abspath(__file__))
G, C, HB, YR = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 3.156e7
ELL = (0.667e-9, 10.607e-6)
RH = (8.5e-18, 2.1e-16)
E = (1.5e19, 6.1e17)                                   # the README's energy, J (rec, ENERGY-785)
N = 2.5e28
GLOW = 0.236                                           # of E, on each plane (rec, 850, CHECK-886)
OUT = ((0.23e-6, 0.45e-6), (0.24e-3, 0.46e-3))         # the running out, s (rec, EDGE-850)


def two(v, f="%.2g"):
    return "; ".join(f % x for x in v)


# ---------------------------------------------------------------- 1. one law, two faces
def l01(bad=False):
    """two places, up to three gravities, ties 0 to 2: E may go over just if the ties are alike; then a unit at n weighs
    on us as our own does; the way back fails only where a place has a gravity more; with one gravity a place it holds"""
    goes = weighs_not_goes = 0
    ok = True
    for m in (1, 2, 3):
        for a in itertools.product(range(3), repeat=m):
            for b in itertools.product(range(3), repeat=m):
                if not any(a):
                    continue
                before = [x * 5 + y * 7 for x, y in zip(a, b)]
                after = [x * 4 + y * 8 for x, y in zip(a, b)]
                may = before == after if not bad else sum(before) == sum(after)
                w, own = sum(x * y for x, y in zip(a, b)), sum(x * x for x in a)
                if may:
                    goes += 1
                    ok &= w == own > 0
                elif w:
                    weighs_not_goes += 1
                    ok &= sum(1 for x in b if x) > 1 or sum(1 for x in a if x) > 1 or a != b
    # one gravity a place, all of one strength
    for m in (1, 2, 3):
        for i in range(m):
            for j in range(m):
                a, b = [int(k == i) for k in range(m)], [int(k == j) for k in range(m)]
                ok &= (sum(x * y for x, y in zip(a, b)) != 0) == (a == b)
    return ok and goes == 2 + 8 + 26 and weighs_not_goes > 0, "may go in %d of the cases, and in each weighs as ours; " \
        "weighs and may not go in %d, all with unlike ties" % (goes, weighs_not_goes)


def spread(zp, r):
    """gravity in a depth with one plane: what a unit of weight at depth zp (units of l, plane at 1) draws at our
    plane at
    distance r, over the plain 1/r; one wave with no weight and all the heavier ones"""
    def f(m):
        h = jv(1, m) ** 2 + yv(1, m) ** 2
        return zp * zp * (yv(1, m) * jv(2, m * zp) - jv(1, m) * yv(2, m * zp)) / h * math.exp(-m * r) / math.pi
    return quad(f, 1e-9, 60 / r, epsrel=1e-11, epsabs=0, limit=800)[0]


def l02(bad=False):
    """a unit of amount draws the same from afar, however deep it lies; what's left over dies as 1.5 (d l/r^2)^2"""
    out = []
    for d, r in ((0.1, 60.), (0.3, 60.), (0.3, 120.)):
        diff = spread(1 + d, r) - spread(1., r)
        u = (1 + d) ** 2
        out.append(diff / (-0.375 * (u - 1) ** 2 / r ** (4 if not bad else 3)))
    lead = spread(1., 200.) * 2 * 200. ** 2
    ok = all(abs(x - 1) < 0.03 for x in out) and abs(lead - 1) < 0.02
    left = [1.5 * (1.2 * r * l / 1.0) ** 2 for r, l in zip(RH, ELL)]
    return ok, "left over against its law: %s; near part %.3f of l^2/2r^2; at a metre %s of the pull" % (
        ", ".join("%.3f" % x for x in out), lead, two(left, "%.0e"))


def l03(bad=False):
    """what a far pull tells: weight, three pushes, six turns: ten numbers, each to 1 in 4e28, against N bits"""
    bits = (10 if not bad else 1e26) * math.log2(4e28)
    return 900 < bits < 1000 and 3e-26 < bits / N < 5e-26, "%.0f bits, %.1e of N" % (bits, bits / N)


def quanta_beyond(R, d, e, l):
    """how many quanta of gravity, all longer than R, tell 'E at our plane' from 'E a gap d down', near field (R < l):
    pull -(4/3 pi) G l e e'/(c^4 r^2), four ways of room"""
    g2 = 4 * math.pi ** 2 * 4 * G * l / (3 * math.pi * C ** 4)

    def f(k):
        x = k * d
        turn = 2 * (1 - 2 * j1(x) / x) if x > 1e-3 else x * x / 4
        return turn * 2 * math.pi ** 2 / (2 * math.pi) ** 4
    return g2 * e * e / (2 * HB * C) * quad(f, 1e-12 / d, 1 / R, epsrel=1e-9, limit=400)[0]


def l04(bad=False):
    """beyond which distance less than one quantum tells here from there"""
    out, at_l = [], []
    for l, r, e in zip(ELL, RH, E):
        d = 1.2 * r
        lo, hi = r, 1e-2
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if quanta_beyond(mid, d, e, l) > 1 else (lo, mid)
        out.append(lo)
        at_l.append(quanta_beyond(l, d, e, l))
        rough = r * (0.0104 * e * r / (HB * C) * 1.44) ** (1 / 3) * (1 if not bad else 100)
        if not 0.8 < rough / lo < 1.3:
            return False, "closed form off: %.2g against %.2g" % (rough, lo)
    # two gravities apart: as many more with each factor e of width (READ REACH-907, 2: 6.6e18 for 70 kg)
    more = [2 / math.pi * G * (e / C ** 2) ** 2 / (HB * C) for e in E]
    return 1e-9 < out[0] < 1e-8 and 3e-8 < out[1] < 3e-7, "less than one beyond %s m (smallest l: past l it falls " \
        "faster still; %.0f at l); gravities apart: %s more for each factor e" % (two(out), at_l[0], two(more))


def l05(bad=False):
    """between the faces: two gravities tied so that what tells them apart reaches L. In the plain linear law a weight E
    that changes sides in a time t sheds 0.28 G E^2 L^4/(c^9 t^5) of its own; and to hide a warm sky's weight L has to be
    wider than the sky was, both at the helium and at the oldest light"""
    num = 4 / (3 * math.pi) * quad(lambda w: w ** (4 if not bad else 3) * math.exp(-w * w), 0, 40)[0]
    ok = abs(num - 4 / (3 * math.pi) * 3 * math.sqrt(math.pi) / 8) < 1e-9
    rows = []
    for e, (t, _), in zip(E, OUT):
        most = (C ** 9 * t ** 5 / (num * G * e)) ** 0.25                        # the L at which the cost is E
        rows.append(most)
    need = C * 3.8e5 * YR                              # at the oldest light the sky was 380,000 years old
    cost = [num * G * e * need ** 4 / (C ** 9 * t[1] ** 5) for e, t in zip(E, OUT)]
    return ok and all(m < need for m in rows) and min(cost) > 1, "0.28 is %.3f; all of E gone from L = %s m on; to " \
        "hide till the oldest light L over %.1e m, cost %s E" % (num, two(rows), need, two(cost))


# ---------------------------------------------------------------- 2. before, during, after
def l06(bad=False):
    """the mark: weight that goes by without light"""
    kg = [e / C ** 2 for e in E]
    all_ = [(1 + 2 * GLOW) * x for x in kg]
    g1 = [G * x for x in (all_ if not bad else [70, 70])]
    share = GLOW / (1 + 2 * GLOW)
    far = [math.sqrt(x / 1e-11) for x in g1]
    thick = [[C * t for t in o] for o in OUT]
    ok = 160 < kg[0] < 170 and 6.5 < kg[1] < 7 and 0.15 < share < 0.17 and 1.6e-8 < g1[0] < 1.7e-8
    return ok, "E weighs %s kg, with its glow %s; pull a metre off %s m/s2; %.0f in 100 goes as our light; 1e-11 m/s2 " \
        "at %s m; stream %.0f to %.0f m; %.0f to %.0f km long" % (two(kg, "%.3g"), two(all_, "%.3g"), two(g1),
            100 * share,
                                                             two(far), *thick[0], *[x / 1e3 for x in thick[1]])


# ---------------------------------------------------------------- 3. the questions
def l07(bad=False):
    """question 3: how much of the need the skies' weight pulls: weight over our plane's push"""
    push = [3 * C ** 2 / (4 * math.pi * G * l * l) for l in ELL]
    h = 68.17e3 / 3.0857e22
    crit = 3 * h * h / (8 * math.pi * G)
    sky, earth = 0.303 * crit, 5514.
    a, b = [sky / p for p in push], [earth / p for p in push]
    if bad:
        a = [x * 1e9 for x in a]
    return abs(a[0] / 3.7e-72 - 1) < 0.05 and abs(a[1] / 9.2e-64 - 1) < 0.05 and b[1] < 1e-32, "all our sky %s of the " \
        "need; inside the Earth %s" % (two(a), two(b))


def l08(bad=False):
    """question 1: by how much a sky's or the Earth's weight bends what the bulk's fields share under the hole"""
    push = [3 * C ** 2 / (4 * math.pi * G * l * l) for l in ELL]
    depth = [5514 / p for p in push]
    own = [G * 5514 * r * r / C ** 2 for r in RH]
    most = max(depth + own) * (1 if not bad else 1e32)
    return most < 1e-32, "0.02 bits change by %.0e of themselves at the most, in the Earth's own rock" % most


def l09(bad=False):
    """question 11: their matter at the spot, as little as weight leaves it"""
    dens = 4e-9 * 5.972e24 / (4 * math.pi / 3 * 3.844e8 ** 3)      # READ 784: 4e-9 Earths inside the Moon's path
    ball = (3 * 70 / (4 * math.pi * dens)) ** (1 / 3)
    weak = 0.12
    ball2 = ball * (math.sqrt(weak) if not bad else weak ** 4) ** (1 / 3)
    lump = G * 70 / 1.0 ** 2
    return 5e3 < ball < 6e3 and 3.5e3 < ball2 < 4.5e3, "70 kg fill a ball of %.1f km, at R = 0.12 of %.1f; at a " \
        "metre 70 kg " \
        "of theirs would draw with %.1e m/s2" % (ball / 1e3, ball2 / 1e3, lump)


# ---------------------------------------------------------------- 4. who can be reached
def l10(bad=False):
    """the list's budget: warmth of the eight, if all lie near us; each alone; by their own thermometer"""
    cap = 0.107
    kinds = dict.fromkeys(("x", "c", "d", "y", "e", "b", "a"), 7.45)
    kinds["z"] = 4.40
    alone = {k: (cap / v) ** 0.25 for k, v in kinds.items()}
    all8 = (cap / sum(kinds.values())) ** (0.25 if not bad else 0.5)
    d_own = alone["d"] / math.sqrt(0.5)
    ok = abs(alone["x"] - 0.346) < 1e-3 and abs(alone["z"] - 0.394) < 2e-3 and abs(all8 - 0.21) < 0.004
    full = 100 * 0.12 ** 2 / 5.36                                  # a sky as full as ours at R = 0.12, of the unseen
    ok = ok and abs(math.sqrt(0.12) - alone["x"]) < 2e-3 and 0.25 < full < 0.3
    return ok, "alone %.3f, z(n) %.3f; d(n) by its own thermometer %.2f; all eight at once %.2f each; at R = 0.12 as " \
        "warm as we by its own, and full %.2f in 100 of the unseen" % (alone["x"], alone["z"], d_own, all8, full)


def l11(bad=False):
    """a private gravity as strong as the shared one hides only among many: each world draws its own kind alone, so the
    mean extra pull is one over their number (all laid out alike)"""
    rng = np.random.default_rng(3)
    lim = 1.7e-3
    n = 1 / lim
    pts = rng.normal(size=(4000, 3))
    kind = rng.integers(0, 4, 4000)                                # four worlds, drawn, not summed by formula
    at = np.array([2.5, 0., 0.])
    d = pts - at
    f = d / (np.sum(d * d, 1) ** 1.5)[:, None]
    extra = f[kind == 0].sum(0)[0] / f.sum(0)[0]
    return abs(extra - (0.25 if not bad
        else 1.0)) < 0.03 and 580 < n < 600, "four worlds: extra %.3f of the pull; under " \
        "0.0017 asks over %.0f worlds" % (extra, n)


def l12(bad=False):
    """weight names nobody: with sums and with any split of them the pull at every spot is the same; a turned sign too"""
    rng = np.random.default_rng(5)
    a, b = rng.random((2, 50))
    x = rng.normal(size=(50, 3))
    spots = rng.normal(size=(7, 3)) * 5
    def pull(w):
        return [np.sum(w / np.linalg.norm(x - s, axis=1)) for s in spots]
    one, twain = np.array(pull(a + b)), np.array(pull(a)) + np.array(pull(b if not bad else -b))
    return np.allclose(one, twain), "one sky or two: alike to %.0e" % np.max(np.abs(one - twain))


CHECKS = [l01, l02, l03, l04, l05, l06, l07, l08, l09, l10, l11, l12]

# numbers on the page, each with the check that gives it
WORDS = ["1.5 (gap × ℓ/distance²)²", "7e-53; 1e-41", "950 bits", "4e-26", "3e-9; 8e-8 m", "4e19; 6e16", "167; 6.8 kg",
         "1.6e-8; 6.7e-10", "16 in 100", "40; 8 m", "69 to 135 m; 72 to 138 km", "4e-72; 9e-64", "8e-42; 2e-33",
         "5e8; 6e12 m", "4e21", "5.5 km", "3.9 km", "4.7e-9", "0.35", "0.39", "0.49", "0.21", "590"]

LEAN_MUTANTS = [
    ("c g theirs = c g ours := by\n  constructor\n  · intro h g\n    have k := far_change c E g (fun _ => 0)",
     "c g theirs = c g ours + 1 := by\n  constructor\n  · intro h g\n    have k := far_change c E g (fun _ => 0)"),
    ("  | theirs => s theirs + E", "  | theirs => s theirs"),
    ("    (hw : c g ours ≠ 0) (h : Allowed c E) :", "    (hw : c g ours = 0) (h : Allowed c E) :"),
    ("fun g p => if g = own p then k else 0", "fun g p => if g = own p then k else 1"),
    ("{k : Int} (hk : k ≠ 0) (own : Place → G) (gs", "{k : Int} (hk : k = k) (own : Place → G) (gs"),
    ("| false, theirs => 1, by decide, ?_⟩", "| false, theirs => 0, by decide, ?_⟩"),
    ("far c g (go (-E) (go E s)) = far c g s", "far c g (go E (go E s)) = far c g s"),
    ("(keep : ∀ g x y, hand x y → d g x * (- f x y) + d g y * f x y = 0)",
     "(keep : ∀ g x y, hand x y → d g x * (- f x y) + d g y * f x y = 1)"),
    ("(hf : ∀ x y, hand x y → f x y ≠ 0)", "(hf : ∀ x y, hand x y → f x y = f x y)"),
]


def lean(path):
    r = subprocess.run(["/root/sci/bin/lean/lean", path], capture_output=True, text=True, timeout=50)
    return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    bad = 0
    if arg in ("--selftest", "--mutants"):
        for f in CHECKS:
            ok, say = f(arg == "--mutants")
            good = ok if arg == "--selftest" else not ok
            bad += not good
            print("%s %s  %s" % ("ok  " if good else "FAIL", f.__name__, say if arg == "--selftest" else "broken copy " +
                                 ("caught" if good else "NOT caught")))
        print("%d checks, %d wrong" % (len(CHECKS), bad))
    elif arg == "--words":
        t = " ".join(open(os.path.join(HERE, "..", "LINK-943.md")).read().split())
        for w in WORDS:
            if w not in t:
                bad += 1
                print("missing:", w)
        long_ = [i + 1 for i, s in enumerate(open(os.path.join(HERE, "..", "LINK-943.md")).read().split("\n"))
                 if len(s) > 121 and not s.startswith("|")]
        lines = open(os.path.join(HERE, "..", "LINK-943.md")).read().rstrip("\n").count("\n") + 1
        m = open(os.path.join(HERE, "..", "LINK-943.md")).read().split("**For M, in plain words.**")
        words = len(m[1].split())
        print("%d numbers looked for, %d missing; %d lines; too long: %s; for M: %d words" % (len(WORDS), bad, lines,
                                                                                          long_ or "none", words))
        bad += bool(long_) + (lines > 175) + (words > 150)
    elif arg == "--lean":
        src = open(os.path.join(HERE, "Link943.lean")).read()
        ok = lean(os.path.join(HERE, "Link943.lean"))
        print("Link943.lean", "passes" if ok else "FAILS")
        bad += not ok
        with tempfile.TemporaryDirectory() as d:
            for i, (a, b) in enumerate(LEAN_MUTANTS):
                assert src.count(a) == 1, (i, src.count(a))
                p = os.path.join(d, "m%d.lean" % i)
                open(p, "w").write(src.replace(a, b))
                ref = not lean(p)
                bad += not ref
                print("broken copy %d %s" % (i, "refused" if ref else "NOT refused"))
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
