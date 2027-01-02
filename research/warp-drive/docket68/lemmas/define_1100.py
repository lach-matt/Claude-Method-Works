#!/usr/bin/env python3
"""define_1100.py: sums for DEFINE-1100.md (item 1100). Own code.

  python3.11 -B define_1100.py              prints the results
  python3.11 -B define_1100.py --selftest   every check once, yes or no
  python3.11 -B define_1100.py --mutants    every broken copy has to be caught

Units: c = 1, the bulk's gravity kappa = 1, lengths in the reach of gravity (1/k) unless told.
One way in/out is called y. ds2 = W(y)^2 (our four) + dy2, A = ln W, height h = W^2.
"""
import sys
import numpy as np

MUT = None                                   # name of the broken copy at work


def broken(name):
    return MUT == name


# ------------------------------------------------------------------ one wave of gravity along in/out
def profile(kind, y):
    """ln W for five made-up arrangements, all with the null-energy bend A'' <= 0."""
    if kind == "like":
        return -np.abs(y)
    if kind == "unlike":
        return np.where(y < 0, 1.0 * y, -0.6 * y)
    if kind == "smooth":
        return -np.log(np.cosh(1.3 * y)) / 1.3
    if kind == "slope":                      # top at y = -1, we at 0
        return -np.abs(y + 1.0) + 1.0
    if kind == "two planes":                 # a heavy one at 0, a light one at 1.5
        return -0.8 * np.abs(y) - 0.2 * np.abs(y - 1.5) + 0.3
    raise ValueError(kind)


KINDS = ["like", "unlike", "smooth", "slope", "two planes"]


def response(A, dy, q, own=None):
    """G with (-(W^4 h')' + q^2 (W^2 + own terms) h) = source; G[i, j] = answer at i to a push at j.
    own: {index: extra gravity term that sits on a plane there}."""
    n = len(A)
    W2, W4 = np.exp(2 * A), np.exp(4 * A)
    mid = 0.5 * (W4[1:] + W4[:-1]) / dy
    M = np.zeros((n, n))
    i = np.arange(n - 1)
    M[i, i] += mid
    M[i + 1, i + 1] += mid
    M[i, i + 1] -= mid
    M[i + 1, i] -= mid
    w = W2 * dy
    if own:
        for k, v in own.items():
            w[k] += v
    M[np.arange(n), np.arange(n)] += q * q * w
    return np.linalg.inv(M), W2, w


GRID = np.linspace(-6, 6, 241)               # the bulk cut off six reaches down on both sides


def strength(G, W2, i, j, q):
    """Pull between a body at place i and one at place j, each weighed by its own clock, told by i's ruler
    and clock: q^2 G W_i W_j is what gravity's far wave gives; i's own reading is h_i times that."""
    return q * q * G[i, j] * np.sqrt(W2[i] * W2[j])


def d01_place_is_strength():
    """Far off, gravity's strength at a place is its height h = W^2 over the whole room, whoever asks."""
    y = GRID
    dy, worst = y[1] - y[0], 0.0
    for kind in KINDS:
        A = profile(kind, y)
        G, W2, w = response(A, dy, 1e-4)
        for p in (80, 120, 140, 160):
            h = np.sqrt(W2[p]) if broken("height is the pace") else W2[p]
            worst = max(worst, abs(strength(G, W2, p, p, 1e-4) / (h / w.sum()) - 1))
    return worst < 1e-3, worst


def d02_one_place_one_law():
    """Two planes, each with a gravity term of its own, brought together: as the gap shuts, the pull in the one,
    in the other and between them become one, at every distance; far off they part as 2 x bend x gap."""
    near, far = {}, {}
    for n in (241, 481):
        y = np.linspace(-6, 6, n)
        dy, a = y[1] - y[0], n // 2
        gap = 4 if broken("the gap stays as it is") and n == 241 else 2
        if broken("the gap stays as it is") and n == 481:
            gap = 8
        for kind in KINDS:
            A = profile(kind, y)
            for q in (1e-4, 0.1, 1.0, 10.0):
                for g in (0, gap):
                    b = a + g
                    own = {a: 0.9} if g == 0 else {a: 0.7, b: 0.2}
                    G, W2, _ = response(A, dy, q, own)
                    s = [strength(G, W2, i, j, q) for i, j in ((a, a), (a, b), (b, b))]
                    key = (n, kind, q)
                    (near if g else far)[key] = (max(s) - min(s)) / max(s)
    shut = max(far.values())
    halves_too = all(near[(481, k, q)] < 0.75 * near[(241, k, q)] + 1e-3 for k in KINDS for q in (1e-4, 0.1))
    gap0 = near[(241, "like", 1e-4)] / 0.1
    return shut < 1e-12 and halves_too and 1.7 < gap0 < 2.0, (shut, gap0)


def d03_counter_cases():
    """Where 'different gravity at one place' can be told after all.
    (i) two waves of gravity held apart: strengths unlike, no pull between the two.
    (ii) gravity told as a pure number G m^2: unlike grains, one G."""
    G1, G2 = 1.0, 0.25                           # two waves, one each, with no tie
    mix = 0.0 if not broken("the two waves are one") else 1.0
    between = mix * np.sqrt(G1 * G2)
    i_ok = G1 != G2 and between == 0.0
    G = 1.0
    g_ours, g_theirs = 1.0, 1.0 if broken("grains all alike") else 0.3
    ii_ok = abs(G * g_ours**2 - G * g_theirs**2) > 0.1
    return i_ok and ii_ok, (between, G * g_theirs**2)


# ------------------------------------------------------------------ the law of a plane's kink
def kink(S):
    """Jump of the bend across a place: -(S_ab - g_ab S/3), flat four, signs (-,+,+,+)."""
    g = np.diag([-1.0, 1, 1, 1])
    return -(S - g * np.trace(np.linalg.inv(g) @ S) / 3)


def d04_only_the_sum():
    """Two planes at one place: the bulk feels their sum only; whose share is whose can't be told."""
    rng = np.random.default_rng(1)
    worst = 0.0
    for _ in range(50):
        S = rng.normal(size=(2, 4, 4))
        S = S + S.transpose(0, 2, 1)
        D = rng.normal(size=(4, 4))
        D = D + D.T
        one = kink(S[0]) + kink(S[1])
        two = kink(S[0] + D) + kink(S[1] - (0.5 * D if broken("the share moves, the sum too") else D))
        worst = max(worst, np.abs(one - two).max(), np.abs(one - kink(S[0] + S[1])).max())
    return worst < 1e-12, worst


def growth(pushes, k=1.0):
    """H^2 of an empty plane with like sides: (sum/6)^2 - k^2; one push that keeps a flat sky is 6k."""
    return (pushes * 6 * k / 6) ** 2 - k * k


def d05_two_whole_pushes():
    """Equal gravity at one place: one whole push between the two keeps the sky flat, two whole ones make it
    grow with H^2 = 3 k^2. Checked against the bent space itself: W = (H/k) sinh(k(c - |y|)), W(0) = 1."""
    total = 1.0 if broken("two pushes counted once") else 2.0
    H2 = growth(total)
    H = np.sqrt(max(H2, 1e-12))
    c = np.arcsinh(1 / H)
    slope = -np.cosh(c) / np.sinh(c)             # W'/W just beside the plane
    push = -6 * slope                            # the kink law for an empty plane with like sides
    return abs(H2 - 3) < 1e-12 and abs(push - 12) < 1e-9 and growth(1.0) == 0, (H2, push)


# ------------------------------------------------------------------ one top, and who shares a height
def made_up(rng, n=400, negative=False):
    """A random still arrangement: A'' = -(pushes + field's slope squared)/3, all >= 0 (or one below)."""
    y = np.linspace(-10, 10, n)
    bend = 0.02 * rng.random(n) ** 2
    for _ in range(rng.integers(1, 5)):
        bend[rng.integers(100, 300)] += rng.random() * 1.5
    if negative:
        i = int(rng.integers(190, 210))
        bend[100:300] = 0.01
        bend[i - 60] += 1.2
        bend[i + 60] += 1.2
        bend[i] -= 1.8
    slope = bend.sum() * rng.uniform(0.35, 0.65) - np.cumsum(bend)
    A = np.cumsum(slope) * (y[1] - y[0])
    return y, A - A.max()


def meets(A, level):
    s = np.sign(A - level)
    s = s[s != 0]
    return int((s[1:] != s[:-1]).sum())


def d06_one_top():
    """Nothing below nought, a flat (or growing) sky: one top; every lower height is met once on each side."""
    rng = np.random.default_rng(2)
    most, least = 0, 9
    for _ in range(100):
        _, A = made_up(rng, negative=broken("a push below nought"))
        floor = max(A[0], A[-1])
        for lev in np.linspace(0.97 * floor, 0.02 * floor, 9):
            m = meets(A, lev)
            most, least = max(most, m), min(least, m)
    # a growing sky bends the same way: A = ln sinh(c - y), A'' = -1/sinh^2 < 0
    y = np.linspace(0, 1.5, 200)
    grow = np.diff(np.log(np.sinh(2 - y)), 2).max() < 0
    return most == 2 and least == 2 and grow, (least, most)


def d07_no_ring():
    """In/out can't come round on itself, for the bends would have to add up to nought (flat or growing sky)."""
    rng = np.random.default_rng(3)
    worst = 9.0
    for _ in range(100):
        bends = rng.random(6) * (rng.choice([-1, 1], 6) if broken("pushes of both signs") else 1)
        worst = min(worst, abs(bends.sum()) if (bends > 0).all() else 0.0)
    return worst > 0.1, worst


def twins(kind, y0):
    """Other places on in/out with the height of the place y0."""
    y = np.linspace(-9, 9, 18001)
    A = profile(kind, y)
    lev = np.interp(y0, y, A)
    if abs(lev - A.max()) < 1e-9:
        return []
    s = np.sign(A - lev)
    x = [0.5 * (y[i] + y[i + 1]) for i in np.where(s[1:] * s[:-1] < 0)[0]]
    x += [y[i] for i in np.where(s == 0)[0]]
    return [v for v in x if abs(v - y0) > 2e-3]


def d08_who_has_our_height():
    """At the one top nobody else along in/out; on a slope just one other place, across the top."""
    top = twins("like", 0.0), twins("unlike", 0.0)
    place = 0.0 if not broken("we sit at the top") else -1.0
    slope = twins("slope", place)
    return top == ([], []) and len(slope) == 1 and abs(slope[0] + 2) < 2e-3, (top, slope)


def d09_depths():
    """Depth of the place with half our gravity: ln(2)/2k on each side; unlike sides, unlike depths."""
    y = np.linspace(-3, 3, 120001)
    out = []
    for kind in ("like", "unlike"):
        h = np.exp((1 if broken("height is the pace (depth)") else 2) * profile(kind, y))
        i = np.where(np.sign(h - 0.5)[1:] != np.sign(h - 0.5)[:-1])[0]
        out.append((-y[i[0]], y[i[-1]]))
    want = np.log(2) / 2
    ok = abs(out[0][0] - want) < 1e-4 and abs(out[0][1] - want) < 1e-4
    ok = ok and abs(out[1][1] - want / 0.6) < 1e-4 and out[1][0] != out[1][1]
    return ok, out


def d10_skin():
    """Four hidden ways, size 1/(1 + sum |x_i|/a_i): one height is a closed skin round the top, one piece."""
    a = np.array([1.0, 0.7, 0.4, 0.3])
    n = 11
    ax = np.linspace(-1, 1, n)
    X = np.stack(np.meshgrid(ax, ax, ax, ax, indexing="ij"), -1)
    h = (1 + (np.abs(X) / a).sum(-1)) ** -2.0
    low = h < h.max() * (0.0 if broken("nothing is lower") else 0.3)
    high = ~low
    edge = high[0].any() or high[-1].any() or high[:, 0].any() or high[..., 0].any()
    return pieces(low) == 1 and pieces(high) == 1 and not edge, (pieces(low), pieces(high))


# ------------------------------------------------------------------ does our place part the bulk in two?
def pieces(mask):
    """Number of connected pieces of a grid."""
    left = mask.copy()
    found = 0
    while left.any():
        seed = np.zeros_like(left)
        seed[tuple(np.argwhere(left)[0])] = True
        while True:
            grown = seed.copy()
            for d in range(mask.ndim):
                lo = [slice(None)] * mask.ndim
                hi = [slice(None)] * mask.ndim
                lo[d], hi[d] = slice(None, -1), slice(1, None)
                lo, hi = tuple(lo), tuple(hi)
                grown[lo] |= seed[hi]
                grown[hi] |= seed[lo]
            grown &= left
            if (grown == seed).all():
                break
            seed = grown
        left &= ~seed
        found += 1
    return found


def d11_sides():
    """One way: taking our place out leaves two pieces. Four ways: a place taken out leaves one; only a sheet
    across the other three leaves two. So 'the other side' needs in/out as one way, or a sheet."""
    line = np.ones(9, bool)
    line[4] = False
    point = np.ones((7,) * 4, bool)
    point[3, 3, 3, 3] = False
    sheet = np.ones((7,) * 4, bool)
    sheet[3] = False
    if broken("a hole in the sheet"):
        sheet[3, 3, 3, 3] = True
    got = pieces(line), pieces(point), pieces(sheet)
    return got == (2, 1, 2), got


def d12_every_n():
    """Every place along in/out is ours, or on the one side, or on the other; the stretch to it starts on that
    side. And a side is no single place: it holds every lower height of that side."""
    rng = np.random.default_rng(4)
    ok = True
    for v in np.append(rng.uniform(-9, 9, 200), 0.0):
        said = [v < 0, v == 0, v > 0]
        if broken("a place on both sides"):
            said = [v <= 1, v == 0, v > 0]
        ok = ok and sum(said) == 1
    y = np.linspace(1e-3, 9, 500)
    return ok and len(set(np.round(np.exp(-2 * y), 12))) == 500, ok


# ------------------------------------------------------------------ the tie of the two halves
def halves(n, cut, warm, seed=5):
    """A row of n unlike springs tied to their neighbours, quanta counted in; the spread of each half."""
    rng = np.random.default_rng(seed)
    K = np.diag(rng.uniform(0.2, 3.0, n))
    for i in range(n - 1):
        t = rng.uniform(0.3, 2.0)
        K[i, i] += t
        K[i + 1, i + 1] += t
        K[i, i + 1] -= t
        K[i + 1, i] -= t
    w2, U = np.linalg.eigh(K)
    w = np.sqrt(w2)
    c = 1 / np.tanh(w / (2 * warm)) if warm else np.ones(n)
    X, P = (U * (c / (2 * w))) @ U.T, (U * (c * w / 2)) @ U.T

    def nu(s):
        return np.sort(np.sqrt(np.abs(np.linalg.eigvals(X[s, s] @ P[s, s]))))[::-1]
    return nu(slice(0, cut)), nu(slice(cut, n)), X


def bits(nu):
    a, b = nu + 0.5, np.maximum(nu - 0.5, 1e-300)
    return float((a * np.log2(a) - b * np.log2(b)).sum())


def d13_two_halves():
    """The whole in one sure state: the two halves carry the same list of odds and the same bits, however
    unlike they are and however unequal their lengths."""
    a, b, _ = halves(14, 5, 0.8 if broken("the whole is warm") else 0.0)
    short = a[:5] - b[:5]
    rest = np.abs(b[5:] - 0.5).max()
    return np.abs(short).max() < 1e-6 and rest < 1e-6 and bits(a) > 0.01, (np.abs(short).max(), bits(a), bits(b))


def d14_warm_whole():
    """If the whole is only warm (STATE allows it), the two lists differ: then it isn't number for number."""
    a, b, _ = halves(14, 5, 0.0 if broken("the whole is sure") else 0.8)
    return np.abs(a[:5] - b[:5]).max() > 1e-3, np.abs(a[:5] - b[:5]).max()


def d15_never_nought():
    """Between any two springs of the row the swings go together, at every distance: fading, never nought.
    (Going together; that it is a tie that no warning could make is T1079's, not run here.)"""
    _, _, X = halves(14, 5, 0.0)
    r = np.abs(X / np.sqrt(np.outer(np.diag(X), np.diag(X))))
    far = r[0, 1:]
    if broken("a cut row"):
        far = far.copy()
        far[8:] = 0
    return far.min() > 1e-12 and far[0] > far[-1], (far[0], far[-1])


# ------------------------------------------------------------------ one place in two arrangements
def d16_two_arrangements():
    """Two arrangements have no place in common by themselves: two fair rules (as deep; as high) name two."""
    y = np.linspace(0, 9, 90001)
    one, two = np.exp(-2 * y), np.exp(-2 * (y if broken("the same arrangement twice") else 0.6 * y))
    i = np.searchsorted(y, 1.0)
    as_deep = y[i]
    as_high = y[np.argmin(np.abs(two - one[i]))]
    return abs(as_deep - as_high) > 0.1, (as_deep, as_high)


def d17_whose_bulk():
    """Every universe's gravity is made from the whole room, the part across our plane with it: shut that part
    off and every place's strength goes up by one and the same share, whichever side the place lies on."""
    y = GRID
    dy, worst, shares = y[1] - y[0], 0.0, []
    for kind in KINDS:
        W2 = np.exp(2 * profile(kind, y))
        whole, here = W2.sum() * dy, W2[y >= -1e-9].sum() * dy
        up = []
        for p in (130, 150, 180):
            room = W2[p:].sum() * dy if broken("each one its own room") else here
            up.append((W2[p] / room) / (W2[p] / whole))
        worst = max(worst, max(up) - min(up))
        shares.append(round(1 - here / whole, 2))
    return worst < 1e-9 and min(shares) > 0.05, (worst, shares)


CHECKS = [(k, v) for k, v in sorted(globals().items()) if k[0] == "d" and k[1:3].isdigit()]
MUTANTS = {
    "height is the pace": "d01", "the gap stays as it is": "d02", "the two waves are one": "d03",
    "grains all alike": "d03", "the share moves, the sum too": "d04", "two pushes counted once": "d05",
    "a push below nought": "d06", "pushes of both signs": "d07", "we sit at the top": "d08",
    "height is the pace (depth)": "d09", "nothing is lower": "d10", "a hole in the sheet": "d11",
    "a place on both sides": "d12", "the whole is warm": "d13", "the whole is sure": "d14", "a cut row": "d15",
    "the same arrangement twice": "d16", "each one its own room": "d17",
}


def run(show=True):
    bad = []
    for name, f in CHECKS:
        ok, val = f()
        if show:
            print(("yes " if ok else "NO  ") + name, val)
        if not ok:
            bad.append(name)
    return bad


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught = 0
        for m, want in MUTANTS.items():
            MUT = m
            try:
                bad = run(show=False)
            except Exception as e:                       # a broken copy that falls over is no catch
                bad = ["fell over: " + repr(e)]
            hit = [b[:3] for b in bad] == [want]
            caught += hit
            print(("caught " if hit else "MISSED ") + m, "->", bad)
        MUT = None
        print(f"{caught} of {len(MUTANTS)} broken copies caught, each by its own check")
        sys.exit(caught != len(MUTANTS))
    bad = run(show=True)
    print(f"{len(CHECKS) - len(bad)} of {len(CHECKS)} checks hold")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
