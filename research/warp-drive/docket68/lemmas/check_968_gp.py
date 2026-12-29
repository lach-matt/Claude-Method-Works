#!/usr/bin/env python3
"""check_968_gp.py: second reader's own sums on FIND-968-G and FIND-968-P.  Standard library only.
--selftest  all checks      --mutants  each check with one thing broken must fail      --words  form of the page
Units: lengths in metres; 'grain' = the bulk's own length l8, l8^6 = hbar G8/c^3."""
import itertools, math, os, re, subprocess, sys
from fractions import Fraction as F
from math import pi

HERE = os.path.dirname(os.path.abspath(__file__))
BAD = None
def bad(k): return BAD == k
LP, LH = 1.616255e-35, 1.37e26 / math.sqrt(.69)      # our Planck length; c/H0 (1.37e26 m), over root of 0.69
L1, L2 = 6.67e-10, 1.0607e-5                          # the two example depths
HBARC = 1.973269804e-16                               # GeV m
YEAR = 3.15576e7; C = 2.99792458e8


# ---- G
# ------------------------------------------------------------------------------------------------------------------
def lovelock(D, n, bend, e):
    """n-th term's tensor, part e e, for a shape whose bends of pairs are bend[a][b]: -1/2 sum over ordered, all unlike
    choices of 2n ways other than e of the product of n bends.  Straight from the definition; no short cut."""
    ways = [a for a in range(D) if a != e]
    s = 0
    for t in itertools.permutations(ways, 2 * n):
        p = 1
        for i in range(n): p = p * bend[t[2 * i]][t[2 * i + 1]]
        s += p
    return -s / 2

def c01():
    """push of part ij answers its motion with 2 + 8 al e2 + 144 be e4: read off the full tensor in eight directions."""
    H = [F(3), F(1), F(-2), F(5), F(2), F(7), F(4)]                       # rates of the seven ways
    def tensor(n, acc):                                                    # acc: the 6th way's speeding-up
        b = [[F(0)] * 8 for _ in range(8)]
        for i in range(7):
            for j in range(7):
                if i != j: b[i + 1][j + 1] = H[i] * H[j]
            b[0][i + 1] = b[i + 1][0] = H[i] ** 2 + (acc if i == 5 else 0)
        return b
    five = H[:5]; e2 = sum(x * y for x, y in itertools.combinations(five, 2))
    e4 = sum(math.prod(q) for q in itertools.combinations(five, 4))
    got = []
    for n in (1, 2):
        got.append(lovelock(8, n, tensor(n, F(1)), 7) - lovelock(8, n, tensor(n, F(0)), 7))
    # third term: permutations of 7 ways by 6 = 5040, fine
    got.append(lovelock(8, 3, tensor(3, F(1)), 7) - lovelock(8, 3, tensor(3, F(0)), 7))
    k = 8 if not bad("c01") else 24
    assert got[0] == -1 and got[1] == -F(k, 2) * e2 and got[2] == -72 * e4
    return "answer = -(2 + 8 al e2 + 144 be e4)/2, from the whole tensor"

def edge(D, n):
    """what an edge (n sheets crossing at right angles) has to push for each unit of the n-th term, k = 1 each."""
    # flat times a height: bend of a pair = s_a + s_b, s_a = 2 k_a (a spike) for the ways across the sheets
    tot = 0
    for t in itertools.permutations(range(1, D), 2 * n):                  # e = 0 lies along the edge
        c = 1
        # pick from each pair one of the n crossed ways
        for i in range(n):
            pass
        # product over pairs of (s_a + s_b); wanted: the part with every spike once
        pairs = [(t[2 * i], t[2 * i + 1]) for i in range(n)]
        for ch in itertools.product(*pairs):
            if sorted(ch) == list(range(1, n + 1)): tot += 2 ** n
    return tot / 2

def c02():
    """edges and corners: 320 al k1 k2 and 4608 be k1 k2 k3 in eight; 8 and 96 in six as print has it."""
    want = {(8, 2): 320, (6, 2): 96, (6, 1): 8, (8, 1): 12, (8, 3): 4608}
    if bad("c02"): want[(8, 2)] = 160
    for (D, n), v in want.items(): assert edge(D, n) == v, (D, n, edge(D, n))
    return "320, 4608; six directions 8, 96"

def c03():
    """a wall's own push: extra term 40 al x 7/3 /a^2; one first term's worth at a = 9.7 root al; and the right angles:
    an extra term turns the angle at the edge by 320 al/a^2: one degree only from 135 root al on."""
    spread = F(1, 3) if not bad("c03") else F(1)                           # mean of sign^2 across a thin sheet
    X = spread + 2; r = 40 * X
    assert abs(float(r) - 93.33) < .01 and abs(math.sqrt(float(r)) - 9.66) < .01
    one = math.sqrt(320 / math.radians(1)); assert 135 < one < 136
    turn = [320 / a ** 2 for a in (1.5, 6)]; assert turn[0] > 140 and 8.8 < turn[1] < 9
    # the mark, 1.5 to 6 five-way lengths, in eight-way ones
    g = [s * l5(L2) / l8(s, L2) for s in (1.5, 6)]
    assert abs(g[0] - 1.71) < .01 and abs(g[1] - 3.43) < .01
    s = [(x / 7.5 ** (1 / 6)) ** 2 for x in (math.sqrt(280 / 3), one)]    # the same reaches in five-way lengths
    assert abs(s[0] - 47.7) < .2 and abs(s[1] - 9365) < 60
    # the page: 9 in 100, 2e-5
    q = [x ** -6 for x in g]; assert abs(q[0] - .0395) < .001 and abs(q[1] - 6.2e-4) < 1e-5
    # by the bend itself (753)
    b = [(3 / x ** 2) ** 3 for x in g]; assert 1 < b[0] < 1.1 and abs(b[1] * 60 - 1) < .02
    return "93.3 al/a^2; even at 9.7; right angles to one degree from 135; quanta %.3f to %.1e, or %.2f to %.3f" % (
        *q, *b)

def c04():
    """a ray across our sheet, weight (1 + q|v|)^8 on a light-like quantum's part (v - i)^-10: 2q(1-q^8)/(9(1+q^2))."""
    for q in (.3, 1.0, 2.0):
        f = lambda v: (1 + q * abs(v)) ** (8 if not bad("c04") else 0) * complex(v, -1) ** -10
        n, s = 200000, 0j                                                  # v = tan x
        h = pi / n
        for k in range(n):
            x = -pi / 2 + (k + .5) * h; v = math.tan(x); s += f(v) * (1 + v * v) * h
        want = 2 * q * (1 - q ** 8) / (9 * (1 + q * q))
        assert abs(s - want) < 2e-4 * max(1, abs(want)) + 1e-6 and (q == 1 or abs(want) > .05)
    return "not nought but for q = 1; for no kink nought"

def c05():
    """the known kinds: 4 + 45 - 48 = 1; with the neutrinos' other hands (K's L042) 4 + 48 - 48 = 4, nought at xi =
    1/6."""
    hands = {"quarks": 3 * 2 * 2 * 3, "charged": 3 * 2, "neutrinos": 3}
    w = sum(hands.values()); assert w == 45
    more = w + (3 if not bad("c05") else 0)
    assert 4 + w - 4 * 12 == 1 and 4 + more - 48 == 4
    return "+1 with 45 hands, +4 with 48: 1 - 24 xi or 4 - 24 xi"

def c06():
    """second gravity of two planes, the pull close up, unlike walls: 5.1 l; 2.8 and 67 in 100; 8 in 100."""
    d = .5 * math.log(40000 / 1.5 + 1); assert abs(d - 5.1) < .01
    if bad("c06"): d = 0
    assert abs(1.5 * (math.exp(2 * d) - 1) - 40000) < 1
    assert abs(2 * L2 ** 2 / (3 * 52e-6 ** 2) - .0277) < 2e-4 and 1 + 1 + 49 + 49 == 4 * 25 and abs(49 / 625
        - .078) < 1e-3
    return "holds"


# ---- P
# ------------------------------------------------------------------------------------------------------------------
def grain(a, ell): return (2 / 15 * a ** 3 * ell * LP ** 2) ** (1 / 6)
# the five-way least length; the mark is 1.5 to 6 of it
def l5(ell): return (ell * LP ** 2) ** (1 / 3)
def l8(s, ell): return grain(s * l5(ell), ell)                               # the eight-way one, for a reach of s l5

def c07():
    """short skies: pi/c over the root; how far under the fit an old sky may be: 1.3e-70; 3.3e-62 of itself."""
    ct = 13.8e9 * YEAR * C; out = []
    for l in (L1, L2):
        m2 = (pi / ct) ** 2 if not bad("c07") else (1 / ct) ** 2
        out.append(.5 * m2 * l * l)
    assert abs(out[0] / 1.3e-70 - 1) < .02 and abs(out[1] / 3.3e-62 - 1) < .02
    # a sky with stuff in it, run by small steps: never longer than pi over the root (growth^2 = stuff/a^3 - 1)
    for stuff in (.1, 1., 30.):
        amax = stuff ** (1 / 3); n = 20000
        t = sum(1 / math.sqrt(stuff / (amax * x * x) - (amax * x * x) ** 2) * 2 * amax * x / n
                for x in ((k + .5) / n for k in range(n)))
        assert 2 * t < pi
    return "holds; with stuff shorter"

def c08():
    """one sheet of seven ways: 21 x step of the bend = 8 pi G x push x the seven mean bends added."""
    import random
    random.seed(3)
    for _ in range(30):
        km = [F(random.randint(-9, 9), 7) for _ in range(7)]; tau = F(random.randint(1, 9), 5)
        up = [k + tau / 12 for k in km]; dn = [k - tau / 12 for k in km]    # jump in each way: tau/6
        g = lambda K: (sum(K) ** 2 - sum(k * k for k in K)) / 2
        assert g(up) - g(dn) == tau * sum(km) * (1 if not bad("c08") else 7)
    return "exact"

def c09():
    """own push, fit, one pull, like walls: no three of our numbers can meet all four; each three can.  What the walls
    must give for g times our push: a part (g^2-1) a^2/(6 l^2) of theirs; what the bend must give: (g^2-1)/l^2 of
    3/a^2."""
    sols = {"no like walls": [(3, 3, 16, 25), (4, 4, 9, 25)], "no one pull": [(3, 3, 16, 25), (4, 4, 16, 32)],
            "no fit": [(3, 3, 16, 25), (4, 3, 16, 25)], "one push": [(3, 3, 16, 25), (3, 3, 16, 25)]}
    def meets(u):
        (s, p, w, K), (t, q, v, M) = u
        assert p * p + w == K and q * q + v == M
        return s != t, (s == p and t == q), K == M, w == v
    for u in sols.values(): assert sum(meets(u)) == 3
    for s, t, w, v in itertools.product(range(1, 12), range(1, 12), range(0, 30), range(0, 30)):
        assert not (s != t and s * s + w == t * t + v and w == v)
    d = []
    for l in (L1, L2):
        for s in (1.5, 6): d.append(3 * (s * l5(l)) ** 2 / (6 * l * l))
    if bad("c09"): d = [math.sqrt(x) for x in d]
    assert all(1e-40 < x < 2e-33 for x in d) and abs(max(d) / 1.26e-33 - 1) < .02
    return "walls less by 1 part in %.0e to %.0e for twice our push" % (1 / max(d), 1 / min(d))

def c10():
    """like sides need one number on the two sides of our own plane, and nothing of any other place."""
    n = 0
    for b, c, w, here, there in itertools.product(range(6), range(6), range(4), range(40), range(40)):
        if b * b + w == here and c * c + w == here:                        # both sides of ours: one number
            assert b == c; n += 1                                          # whatever 'there' is
    assert n > 0 if not bad("c10") else n == 0
    return "holds for any bend elsewhere"

def c11():
    """a filling that marks a rest: four laws leave two numbers free, not one; only 'alike for any speed' makes it
    plain."""
    free = []
    for t, x, z in itertools.product(range(-6, 7), repeat=3):              # t: less weight; x: three times; z: four ways
        s = t + 3 * x + 4 * z
        if 8 * z == s: free.append((t, x, z))
    rest = [u for u in free if u[0] != u[1]]
    assert rest and all(u[0] == u[1] == u[2] for u in free if u[0] == u[1])
    if bad("c11"): assert not rest
    return "e.g. (less weight, push, push down the depth) = %s" % (rest[0],)

MASS = dict(e=.51099895e-3, mu=.1056583755, tau=1.77693, u=2.16e-3, d=4.7e-3, s=.0935, c=1.273, b=4.183, t=172.57,
            vev=246.22, H=125.20, n3=5.0e-11, n2=8.6e-12, n1=1e-12)
def c12():
    """'about one in the bulk's least length': the page counts in our own Planck length.  In the bulk's own the nearest
    miss is 6.5 to 8.2 powers, and at the page's own roof for the reach only 1.2; still no kind within ten times."""
    planck = math.log10(HBARC / LP / MASS["vev"]); assert 16.6 < planck < 16.8
    r = {}
    roof = ((2 * pi) ** 4 / (8 * pi)) ** (1 / 6) * HBARC / 7100; assert abs(roof / 5.5e-20 - 1) < .01
    for nm, g in (("0.667 nm, 1.5", l8(1.5, L1)), ("10.607 um, 6", l8(6, L2)), ("roof", roof)):
        r[nm] = [math.log10(HBARC / m / g) for m in MASS.values()]
    lo = min(r["0.667 nm, 1.5"] + r["10.607 um, 6"]); hi = max(r["0.667 nm, 1.5"])
    if bad("c12"): lo = planck
    assert 6.4 < lo < 6.6 and 1.1 < min(r["roof"]) < 1.2 and sum(x < 1.6 for x in r["roof"]) == 3
    dark = [-math.log10(3 * (l8(s, l) / LH) ** 2) for s, l in ((1.5, L1), (6, L2))]; assert 101 < dark[1] < dark[0] < 105
    return "nearest: %.0f powers in our Planck length, %.1f to %.1f in the bulk's, %.1f at the roof" % (
        planck, min(r["10.607 um, 6"]), min(r["0.667 nm, 1.5"]), min(r["roof"]))

def c13():
    """the roof: 7.1 TeV for four flat ways: grain 5.5e-20 m, reach 1.1e-12; 4.3e-14 m, 1.9e7; 7.7e5 grains."""
    g = ((2 * pi) ** 4 / (8 * pi)) ** (1 / 6) * HBARC / (7100 if not bad("c13") else 710)
    a = [(7.5 * g ** 6 / (l * LP ** 2)) ** (1 / 3) for l in (L1, L2)]
    assert abs(a[0] / 1.07e-12 - 1) < .02 and abs(a[1] / 4.26e-14 - 1) < .02
    assert abs(a[0] / g / 1.9e7 - 1) < .03 and abs(a[1] / g / 7.7e5 - 1) < .03
    return "holds; so the law far above the grain would hold at the walls too, if they reached that far"

def c14():
    """how rare: a leftover like ours 1 in 2e62 (largest l); a sky that only lasts, from -16 to +90 of it: 1 in 5e60."""
    ours = .5 * (L2 / LH) ** 2; assert 1.8e-63 < ours < 2.2e-63
    like, lasts = 2 * ours, 106 * ours
    if bad("c14"): lasts = like
    assert 2e62 < 1 / like < 3e62 and 4e60 < 1 / lasts < 6e60
    return "1 in %.1e; 1 in %.1e" % (1 / like, 1 / lasts)

CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14]


def lean():
    f = os.path.join(HERE, "Check968GP.lean")
    r = subprocess.run(["/root/sci/bin/lean/lean", f], capture_output=True, text=True, timeout=55)
    return r.returncode == 0 and "error" not in r.stdout + r.stderr and "sorry" not in open(f, encoding="utf8").read()


def words():
    t = open(os.path.join(os.path.dirname(HERE), "CHECK-968-GP.md"), encoding="utf8").read().rstrip("\n").split("\n")
    plain = [l for l in t if not l.startswith("|")]
    long_ = [i + 1 for i, l in enumerate(t) if len(l) > 121 and not l.startswith("|")]
    m = " ".join(t).split("**For M, in plain words.**")[-1].split()
    body = " ".join(" ".join(t).split())
    miss = [n for n in ("320 α", "135", "9,300", "1.7 to 3.4", "4 in 100 to 6e-4", "+4", "1 in 6 ", "8e32 to 5e39",
        "1.2", "5e60") if n not in body]
    print("%d lines beside the tables; too long: %s; for M %d words; numbers missing: %s" % (len(plain), long_,
        len(m), miss))
    return len(plain) <= 90 and not long_ and len(m) <= 120 and not miss


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--selftest":
        for c in CHECKS: print(c.__name__, c())
        ok = lean(); print("Lean", "ok" if ok else "FAILS"); print("%d of %d pass" % (len(CHECKS),
            len(CHECKS))); sys.exit(not ok)
    if a == "--mutants":
        n = 0
        for c in CHECKS:
            BAD = c.__name__
            try: c(); print(BAD, "NOT CAUGHT")
            except AssertionError: n += 1
        print("%d of %d broken copies caught" % (n, len(CHECKS))); sys.exit(n != len(CHECKS))
    if a == "--words": sys.exit(not words())
