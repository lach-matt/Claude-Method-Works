#!/usr/bin/env python3
"""check_link_870.py: a second road to LINK-870 (items 870, 871). Own code; nothing is imported from link_870.py.

    python3 check_link_870.py             the numbers the page quotes
    python3 check_link_870.py --selftest  every check, one a line
    python3 check_link_870.py --mutants   broken copies, each must fail at least one check
Roads: the bulk from 638's own valley (its walls and plane as mirrors of flat space); the atom from its places and pushes
(brackets at random points); the swap of long and short arrows by going through all 384 turns; the held law from the full
bend in eight directions and from tracks; the closed sky from a slightly squashed ball.
"""
import itertools as it, math, os, sys
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_v, '1')
import numpy as np

RNG = np.random.default_rng
com = lambda a, b: a @ b - b @ a


def null(A, tol=1e-9):
    """Columns c with A c = 0."""
    _, s, vt = np.linalg.svd(A); r = int((s > tol * max(1, s[0])).sum()); return vt[r:]


# ---- 1. the bulk: 638's valley, bend factor 1 + |z|/l + (|w1| + |w2| + |w3|)/a, between its sheets -----------------
# flat eight directions sit in ten (8 + 2) as X = (x, (1 - x.x)/2, (1 + x.x)/2); the sheet n.x = c is the direction N
ETA10 = np.diag([-1., 1, 1, 1, 1, 1, 1, 1, 1, -1])                          # t, x, y, z', depth, w1, w2, w3, +, -


def sheet(n, c):
    """N with N.X = n.x - c; N.N = n.n."""
    v = np.zeros(10); v[:8] = n; v[8], v[9] = -c, c; return v               # (0,..,-c,c).X = -c(X8 + X9) = -c


def moves(eta):
    n = len(eta); out = []
    for a, b in it.combinations(range(n), 2):
        m = np.zeros((n, n)); m[a, b] = eta[b, b]; m[b, a] = -eta[a, a]; out.append(m)
    return out


def leave(vectors):
    """The moves that leave every one of these directions alone."""
    G = moves(ETA10); A = np.array([np.concatenate([g @ v for v in vectors]) for g in G]).T
    return [sum(c * g for c, g in zip(v, G)) for v in null(A)]


def valley(l=1., a=.3, walls=3, plane=True):
    e = np.eye(8); out = [sheet((e[4] / l + (e[5] + e[6] + e[7]) / a) / math.sqrt(1 / l ** 2 + 3 / a ** 2),
                                -1 / math.sqrt(1 / l ** 2 + 3 / a ** 2))]    # where the factor would be nought: the face
    out += [sheet(e[5 + i], 0.) for i in range(walls)]
    if plane: out.append(sheet(e[4], 0.))
    return out


def signature(mats):
    """(don't come round, do come round) by the trace form of a set that has no idle part."""
    K = np.array([[np.trace(x @ y) for y in mats] for x in mats]); e = np.linalg.eigvalsh(K); t = 1e-9 * abs(e).max()
    return int((e > t).sum()), int((e < -t).sum())


# ---- 2. the atom from its own places and pushes: 15 functions and their brackets -----------------------------------
# 0-2 space, 3 the fourth, 4 and 5 the two times
G6 = np.array([1., 1, 1, 1, -1, -1])


def atom15(z):
    """L_AB(x, p) of hydrogen; z may be complex (for exact slopes)."""
    x, p = z[:3], z[3:]; r = np.sqrt(x @ x); pp, xp = p @ p, x @ p; L = np.zeros((6, 6), complex)
    for i, j in it.combinations(range(3), 2): L[i, j] = x[i] * p[j] - x[j] * p[i]
    A = x * pp / 2 - p * xp - x / 2; B = x * pp / 2 - p * xp + x / 2
    for i in range(3): L[i, 3], L[i, 4], L[i, 5] = A[i], B[i], r * p[i]
    L[3, 4], L[3, 5], L[4, 5] = xp, (r * pp - r) / 2, (r * pp + r) / 2
    return L - L.T


def slopes(z):
    d = np.zeros((6, 6, 6))
    for k in range(6):
        w = z.astype(complex); w[k] += 1e-30j; d[:, :, k] = atom15(w).imag / 1e-30
    return d


def brackets_ok(tries=4, seed=870):
    """Do the atom's 15 obey {L_AB, L_CD} = g_AC L_BD - ... with one time pair? One table for atom and bulk."""
    rng = RNG(seed); signs = None
    for _ in range(tries):
        z = rng.normal(size=6); L, d = atom15(z).real, slopes(z)
        PB = np.einsum('abk,cdk->abcd', d[:, :, :3], d[:, :, 3:]) - np.einsum('abk,cdk->abcd', d[:, :, 3:], d[:, :, :3])
        g = np.diag(G6); want = (np.einsum('ac,bd->abcd', g, L) - np.einsum('ad,bc->abcd', g, L)
                                 - np.einsum('bc,ad->abcd', g, L) + np.einsum('bd,ac->abcd', g, L))
        # the overall and per-letter signs are ours to choose
        if signs is None:
            for s in it.product((1, -1), repeat=6):
                for o in (1, -1):
                    S = np.array(s); f = lambda T: np.einsum('a,b,c,d,abcd->abcd', S, S, S, S, T)
                    w2 = np.einsum('ac,bd->abcd', g, L * np.outer(S, S)); LL = L * np.outer(S, S)
                    w2 = o * (np.einsum('ac,bd->abcd', g, LL) - np.einsum('ad,bc->abcd', g, LL)
                              - np.einsum('bc,ad->abcd', g, LL) + np.einsum('bd,ac->abcd', g, LL))
                    if np.allclose(f(PB), w2, atol=1e-9): signs = (S, o)
                if signs: break
            if not signs: return False
        S, o = signs; LL = L * np.outer(S, S)
        w2 = o * (np.einsum('ac,bd->abcd', g, LL) - np.einsum('ad,bc->abcd', g, LL)
                  - np.einsum('bc,ad->abcd', g, LL) + np.einsum('bd,ac->abcd', g, LL))
        if not np.allclose(np.einsum('a,b,c,d,abcd->abcd', S, S, S, S, PB), w2, atol=1e-8): return False
    return True


def shell_keepers():
    """Of the 15: those that keep a shell (leave the turn of the two times alone), and those our plane leaves of them."""
    g = np.diag(G6); G = moves(g); T = np.zeros((6, 6)); T[4, 5], T[5, 4] = -1, 1
    keep = [sum(c * m for c, m in zip(v, G)) for v in null(np.array([com(T, m).ravel() for m in G]).T)]
    n = np.zeros(6); n[3], n[4] = 1, PLANE_TILT                             # our plane: a light-like direction
    stay = [sum(c * m for c, m in zip(v, G)) for v in null(np.array([m @ n for m in G]).T)]
    both = len(null(np.array([m @ n for m in keep]).T))
    return len(G), len(keep), len(stay), both, len(stay) - sum(signature(stay))


PLANE_TILT = 1.

# ---- 3. the lead: long and short arrows swapped --------------------------------------------------------------------


def arrows(kind, n=4):
    out = []
    for i, j in it.combinations(range(n), 2):
        for s, t in it.product((1, -1), repeat=2):
            v = [0] * n; v[i], v[j] = s, t; out.append(tuple(v))
    for i in range(n):
        for s in (1, -1):
            v = [0] * n; v[i] = s * (1 if kind == 'B' else 2); out.append(tuple(v))
    return set(out)


def swap(v):
    """The partner arrow, 2 v / v.v."""
    q = sum(x * x for x in v)
    w = tuple(2 * x / q for x in v); return tuple(int(x) for x in w) if all(x == int(x) for x in w) else w


def turns(n=4):
    for p in it.permutations(range(n)):
        for s in it.product((1, -1), repeat=n): yield lambda v, p=p, s=s: tuple(s[i] * v[p[i]] for i in range(n))


def closes(sub, all_):
    return all(tuple(a + b for a, b in zip(x, y)) in sub or tuple(a + b for a, b in zip(x,
        y)) not in all_ for x in sub for y in sub)


def fill(sub, all_):
    sub = set(sub)
    while True:
        new = {tuple(a + b for a, b in zip(x, y)) for x in sub for y in sub} & all_ - sub
        if not new: return sub
        sub |= new


# the bulk's: three dials, all turns
WALLS15 = {v for v in arrows('B') if v[3] == 0 and sum(abs(x) for x in v) == 2}
# the atom's: one quantum from i to j
ATOM15 = {v for v in arrows('C') if sum(v) == 0 and max(v) == 1}


def matched():
    """Does any turn of the 384 carry the partner of the walls' fifteen onto the atom's fifteen?"""
    img = {swap(v) for v in WALLS15}; return any({t(v) for v in img} == ATOM15 for t in turns())


def letters_forms():
    """Symmetric tables kept by the atom's fifteen on their eight letters (4 complex): how many, and their signature."""
    J = np.diag([1., 1, -1, -1]).astype(complex); X = []
    for i in range(4):
        for j in range(4):
            for c in (1, 1j):
                E = np.zeros((4, 4), complex); E[i, j] = c; E = E - J @ E.conj().T @ J                     # keeps J
                X.append(E - np.trace(E) / 4 * np.eye(4))
    R = [np.block([[x.real, -x.imag], [x.imag, x.real]]) for x in X]
    S = []
    for i in range(8):
        for j in range(i, 8): s = np.zeros((8, 8)); s[i, j] = s[j, i] = 1; S.append(s)
    n = null(np.array([np.concatenate([(x.T @ s + s @ x).ravel() for x in R]) for s in S]).T)
    s = sum(c * m for c, m in zip(n[0],
        S)); e = np.linalg.eigvalsh(s); return len(n), int((e > 1e-9).sum()), int((e < -1e-9).sum())


def level_numbers():
    """Numbers that name the oscillators' states under the atom's 36, and the 'nothing moves' state under nine
    directions."""
    rhoC, rhoB = np.array([4, 3, 2, 1.]), np.array([3.5, 2.5, 1.5, .5]); osc = -np.full(4, OSC)
    return sorted(abs(osc + np.array([4, 3, 2, 1.])).tolist(),
        reverse=True), rhoB.tolist(), float((rhoC ** 2).sum() - (rhoB ** 2).sum())


OSC = .5


def quarter_turn():
    """E -> B, B -> -E on a wave of either hand: by what is it multiplied?"""
    out = []
    for h in (1, -1):
        E = np.array([1, 1j * h, 0]) / math.sqrt(2); B = np.cross([0, 0, 1], E); out.append(complex((E.conj() @ B)))
    return out


def set120():
    """X = A x 1 + A_i x I + A_j x J + A_k x K on 8 x 4 letters that keep w x 1: how many, and signature."""
    w = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]]); wi = np.linalg.inv(w); I4 = np.eye(4)
    I = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0.]]); J = np.array([[0, 0, -1, 0], [0, 0, 0,
        1], [1, 0, 0, 0], [0, -1, 0, 0.]])
    out = []
    for i in range(8):
        for j in range(i, 8):
            s = np.zeros((8, 8)); s[i, j] = s[j, i] = 1; out.append(np.kron(wi @ s, I4))
            if i < j:
                a = np.zeros((8, 8)); a[i, j], a[j, i] = 1, -1; out += [np.kron(wi @ a, q) for q in (I, J, I @ J)]
    W = np.kron(w, I4); ok = all(np.allclose(x.T @ W + W @ x, 0) for x in out)
    return ok, len(out), signature(out)


# ---- 4. the held law -----------------------------------------------------------------------------------------------
LEN = np.array([-1., 0, 0, 0, 1, 0, 0, 0])                                 # the light-like way: time and the depth


def shape(X, H):
    n = LEN * np.array([1, 1, 1, 1, 1, 1, 1, 1.]); return np.diag([-1., 1, 1, 1, 1, 1, 1, 1]) + H(X) * np.outer(n, n)


def bend(H, X, h=4e-3):
    """The full bend (Ricci) of the shape at X by differences, eight directions."""
    E = np.eye(8)
    def Gam(Y):
        d = np.array([(shape(Y + h * e, H) - shape(Y - h * e, H)) / (2 * h) for e in E]); gi = np.linalg.inv(shape(Y, H))
        low = (np.einsum('bac->abc', d) + np.einsum('cab->abc', d) - np.einsum('abc->abc', d)) / 2
        return np.einsum('ad,dbc->abc', gi, low)
    G = Gam(X); dG = np.array([(Gam(X + h * e) - Gam(X - h * e)) / (2 * h) for e in E])
    return (np.einsum('aabc->bc', dG) - np.einsum('caba->bc', dG) + np.einsum('aad,dbc->bc', G,
        G) - np.einsum('acd,dba->bc', G, G))


r3 = lambda X: math.sqrt(X[1:4] @ X[1:4])
r6 = lambda X: math.sqrt(X[1:4] @ X[1:4] + X[5:8] @ X[5:8])
SPREAD = lambda X: .4 / r3(X)                                              # even over the walls' three directions
POINT = lambda X: .4 / r6(X) ** 4                                          # one spot in all six
WRONG = lambda X: .4 / r6(X)                                               # 1/r in all six


def swing(s):
    """Half a track, nearest to farthest, near a round one, for a pull from -1/r^s: in half turns (1: closes at once)."""
    return 1 / math.sqrt(2 - s) if s < 2 else math.inf


def track(carrier, E=.9, k=-1., R=.5, L=None, outside=True):
    """Turn between two nearest points, in full turns, for what is only motion; carrier 0, 1, 2 = its own turning."""
    # push^2 = E^2 - k^2 + R (E - k)^carrier / r (both parts on), or, light without its outside part, (E + R/r)^2 - k^2
    A, B, C = E * E - k * k, R * (E - k) ** carrier * SCALE.get(carrier, 1), 0.
    if not outside: B, C = 2 * E * R, R * R
    L = L or .6 * B / (2 * math.sqrt(-A)) + math.sqrt(C)
    u1, u2 = sorted(np.roots([-(L * L - C), B, A]).real); u = lambda t: (u1 + u2) / 2 + (u2 - u1) / 2 * np.sin(t)
    t = (np.arange(4000) + .5) / 4000 * math.pi - math.pi / 2; w = u(t); f = A + B * w - (L * L - C) * w * w
    return float(np.sum(L * (u2 - u1) / 2 * np.cos(t) / np.sqrt(f)) * math.pi / 4000 / math.pi)


SCALE = {}


def levels(carrier, a=.3, N=3):
    """Steps E/m of shell N for each kind l; what is only motion (hidden push m = 1), carrier's own turning 0, 1, 2."""
    out = []
    # the kinds don't enter: 1 - E^2 = a^2 (1 + E)^(2 c) / N^2
    for _ in range(N):
        lo, hi = 0., 1.
        for _ in range(200):
            m = (lo + hi) / 2; lo, hi = (m, hi) if (1 - m * m) - (a * (1 + m) ** carrier / N) ** 2 > 0 else (lo, m)
        out.append(lo)
    return out


def pull(way, D=8):
    """Pull between two streams whose hidden ways make this angle, over that of two weights at rest in our four."""
    n = np.zeros(8); n[0] = 1; n[4] = 1; m = np.zeros(8); m[0] = 1; m[4], m[5] = math.cos(way), math.sin(way)
    eta = np.diag([-1.] + [1.] * 7); T = np.outer(n, n); src = T - eta * np.trace(eta @ T) / (D - 2)
    low = eta @ m; stream = low @ src @ low; e4 = np.diag([-1., 1, 1, 1]); T4 = np.zeros((4, 4)); T4[0, 0] = 1
    rest = (T4 - e4 * np.trace(e4 @ T4) / 2)[0, 0]; return float(stream / rest)


def bends_light(kind, D=8):
    """Space's share over time's (gamma) for lumps in flat shut directions; light is bent by (1 + gamma)/2 of
    what is seen."""
    eta = np.diag([-1.] + [1.] * (D - 1)); T = np.zeros((D, D)); T[0, 0] = 1
    if kind == 'motion': T[4, 4] = 1
    s = T - eta * np.trace(eta @ T) / (D - 2); return float(s[1, 1] / s[0, 0])


# ---- 5. a closed sky -----------------------------------------------------------------------------------------------
def squash_beat():
    """Beat (in light's units, sky of radius 1) of gravity's first step on a closed sky, from a slightly
    squashed ball."""
    def R3(b, L=.5):
        l = [L * math.exp(x) for x in b]; p = l[0] * l[1] * l[2]
        return .5 * (2 * sum(1 / x ** 2 for x in l) - sum(x ** 4 for x in l) / p ** 2)
    e = 1e-3; b = np.array([1, 1, -2.]) * e; c = -(R3(b) + R3(-b) - 2 * R3([0, 0,
        0])) / 2 / float(b @ b); return math.sqrt(c), R3([0, 0, 0])


count = lambda n, h: int(round(n * n - h * h))
gapdials = lambda kinds: [(2 * (kinds ** 2 - held ** 2), held) for held in range(1,
    kinds) for _ in range(1 if held == 1 else 2)]

# ---- 6. numbers ----------------------------------------------------------------------------------------------------
AL, ME, HP = 1 / 137.035999, 510998.95, 4.135667696e-15
MPE, MDE = 1836.152673, 3670.482967


def stretch_error(L=.305, seed=3):
    """Atoms and molecules with moving nuclei of any weights: push^2 and pull after a stretch by 1/L, over L^2
    of ours."""
    rng = RNG(seed); q = np.array([-1, -1, -1, 1, 2.]); m = np.array([1, 1, 1, MPE,
        7294.]); x, p = rng.normal(size=(5, 3)), rng.normal(size=(5, 3))
    kin = lambda p: float((p * p).sum(1) @ (1 / (2 * m)))
    pot = lambda x, s: s * sum(q[i] * q[j] / np.linalg.norm(x[i] - x[j]) for i, j in it.combinations(range(5), 2))
    k = STEP; return abs(kin(p * L) / kin(p) - L * L) + abs(pot(x / L ** k, L) / pot(x, 1) - L * L)


STEP = 1


# ---- the checks ----------------------------------------------------------------------------------------------------
def checks():
    c = []; a = lambda n, ok, s='': c.append((n, bool(ok), s))
    fam = [(l, w) for l, w in ((1., .3), (2., .01), (1., 5.))]
    dims = [[len(leave(valley(l, w, k, False))) for k in range(4)] + [len(leave(valley(l, w, 3, True)))] for l, w in fam]
    s15 = signature(leave(valley(1., .3, 3, False)))
    a('c1 638\'s own valley at any l and a: 36, 28, 21, 15 with the walls, 10 with our plane; the fifteen are (8, 7)',
      all(d == [36, 28, 21, 15, 10] for d in dims) and s15 == (8, 7) and signature(leave(valley(1., .3, 0,
          False))) == (14, 22), f'{dims[0]} {s15}')
    a('c2 hydrogen\'s own fifteen, from places and pushes, obey the same table, four like space and two like time',
      brackets_ok() and signature(moves(np.diag(G6))) == (8, 7))
    sk = shell_keepers()
    a('c3 of the atom\'s 15 seven keep a shell; our plane leaves 10 of the 15, four of them shifts, and 3'
      ' of the seven', sk == (15, 7, 10, 3, 4), str(sk))
    B, C = arrows('B'), arrows('C'); img = {swap(v) for v in WALLS15}
    a('c4 the swap: 32 arrows and 4 dials each, long for short', len(B) == len(C) == 32 and {swap(v) for v in B} == C)
    a('c5 so it is for any number of dials: 3, 10, 21, 36, 55 on both sides', all(len(arrows('B',
        n)) == len(arrows('C', n)) and
      len(arrows('B', n)) + n == n * (2 * n + 1) for n in range(1, 6)), str([len(arrows('B', n)) + n for n in range(1,
          6)]))
    a('c6 it doesn\'t carry the fifteen: the walls\' go to arrows that don\'t close and fill up to 21; no'
      ' turn of 384 matches them',
      closes(WALLS15, B) and closes(ATOM15, C) and len(WALLS15) == len(ATOM15) == 12 and not closes(img,
          C) and len(fill(img, C)) + 3 == 21
      and not matched(), f'{len(fill(img, C)) + 3}')
    lf = letters_forms()
    a('c7 the partner of the atom\'s fifteen needs four directions like time; our bulk\'s nine have two', lf == (1, 4,
        4), str(lf))
    ln = level_numbers()
    a('c8 but the oscillators\' states and the bulk\'s "nothing moves" have the same four numbers; 7 + 2'
      ' is among the five sets of the theorem',
      np.allclose(ln[0], ln[1]) and [(9 - q, q) for q in range(10) if (-1) ** q == 1] == [(9, 0), (7, 2), (5, 4), (3,
          6), (1, 8)], str(ln[0]))
    q = quarter_turn()
    a('c9 electric for magnetic is a quarter turn of the dial\'s own move: by -i and +i for light\'s two hands',
      abs(q[0] + 1j) < 1e-12 and abs(q[1] - 1j) < 1e-12, str([complex(np.round(x, 6)) for x in q]))
    s = set120(); a('c10 the larger set: 36 + 3 x 28 = 120, (56, 64), the one named SO*(16) in print', s == (True,
        120, (56, 64)), str(s))
    X = np.array([0, 1.1, .7, -.8, .3, .6, -.5, .9]); v = [float(abs(bend(H, X)).max()) for H in (SPREAD, POINT, WRONG)]
    a('c11 empty law in eight: 1/r solves it only if the stream is even over the walls; one spot in all gives 1/r^4',
      v[0] < 1e-4 and v[1] < 2e-3 and v[2] > 2e-2, str(['%.1e' % x for x in v]))
    a('c12 tracks close for 1/r (and for a spring), and nothing is held at 1/r^4',
        swing(1) == 1 and swing(-2) == .5 and swing(4) == math.inf)
    tr = [track(s_) for s_ in (0, 1, 2)] + [track(2, E=.3), track(2, E=.999, R=.05)]; w = track(1, E=.98, R=.2,
        outside=False)
    a('c13 the held law with the carrier\'s own turning as a power, 0, 1, 2: tracks close for all three;'
      ' light\'s time part alone turns them',
      all(abs(x - 1) < 1e-6 for x in tr) and w > 1.01, f'{[round(x, 7) for x in tr]} {w:.4f}')
    lv = [levels(s_) for s_ in (0, 1, 2)]
    a('c14 and its shells are level for all three, 1, 4, 9 seats',
        all(max(x) - min(x) < 1e-12 and 0 < x[0] < 1 for x in lv), str([round(x[0], 5) for x in lv]))
    pl = [round(pull(w_), 9) for w_ in (0, math.pi / 2, math.pi)]; a('c15 pulls of 0, 2, 8', pl == [0, 2, 8], str(pl))
    g = [bends_light('motion'), bends_light('rest')]
    a('c16 lumps in flat shut directions: only motion bends light by half of what is seen, weights by 0.6;'
      ' seen: 1 to 2.3e-5',
      abs(g[0]) < 1e-12 and abs(g[1] - .2) < 1e-12, str([(1 + x) / 2 for x in g]))
    b, r0 = squash_beat()
    a('c17 on a closed sky gravity\'s first step beats 2.828 = sqrt(9 - 1) and not 3; light\'s beats n;'
      ' the atom\'s depths go as 1/n^2',
      abs(b - math.sqrt(8)) < 1e-4 and abs(r0 - 6) < 1e-9, f'{b:.4f}')
    a('c18 seats and ways to swing: n^2 - h^2', [count(n, 0) for n in (1, 2, 3)] == [1, 4, 9] and [count(n,
        1) for n in (2, 3, 4)] == [3, 8, 15]
      and [count(n, 2) for n in (3, 4, 5)] == [5, 12, 21] and all(sum(2 * l + 1 for l in range(h, n)) == count(n,
          h) for n in range(1, 9) for h in range(n)))
    a('c19 the gaps run on past gravity: with f drawn in line 30, 24, 24, 14, 14, dials 1, 2, 2, 3, 3',
        gapdials(3) == [(16, 1), (10, 2), (10, 2)]
      and gapdials(4) == [(30, 1), (24, 2), (24, 2), (14, 3), (14, 3)] and count(3, 1) * 2 == 16 and count(3,
          2) * 2 == 10)
    a('c20 the stretch is exact with moving nuclei too, whatever they weigh', stretch_error() < 1e-12)
    hd = 2466061413187035. * ((1 + 1 / MPE) / (1 + 1 / MDE) - 1) / 1e9
    a('c21 one neutron more: 671.013 GHz by the stretch, 670.994 seen',
        abs(hd - 671.013) < 2e-3 and abs(hd / 670.994334606 - 1) < 3e-5, f'{hd:.3f}')
    fs = AL ** 4 * ME / 32 / HP / 1e9; a('c22 hydrogen\'s second shell isn\'t level: 10.95 GHz',
        abs(fs - 10.95) < .01, f'{fs:.2f}')
    L = .305; nums = [1 / L, L * L, 1 / L ** 2, (26 * AL) ** 2, (79 * AL) ** 2, 240 * L]
    a('c23 3.28, 0.093, 10.75; iron 0.036, gold 0.33; 240 as fast as 73', np.allclose(nums, [3.279, .0930, 10.75,
        .0360, .3323, 73.2], rtol=2e-3), str([round(x, 4) for x in nums]))
    return c


def mutants():
    G = globals(); res = []
    def run(name, **kw):
        old = {k: G[k] for k in kw}; G.update(kw)
        try: bad = [n.split()[0] for n, ok, _ in checks() if not ok]
        except Exception as e: bad = ['raises ' + type(e).__name__]
        G.update(old); res.append((name, bad))
    b = dict(G)
    run('one time in the bulk', ETA10=np.diag([-1., 1, 1, 1, 1, 1, 1, 1, 1, 1]))
    run('two walls and one twice', valley=lambda l=1., a=.3, walls=3, plane=True: b['valley'](l, a, min(walls, 2),
        plane) + [sheet(np.eye(8)[5], 0.)] * (walls > 2))
    run('atom with one time', G6=np.array([1., 1, 1, 1, 1, -1]))
    run('our plane bent', PLANE_TILT=.5)
    run('no swap', swap=lambda v: v)
    run('the walls\' fifteen taken as the atom\'s',
        WALLS15={v for v in arrows('B') if sum(v) == 0 and sum(abs(x) for x in v) == 2})
    run('oscillators without their ground motion', OSC=0.)
    run('stream not along light', LEN=np.array([-1., 0, 0, 0, 0, 0, 0, 0]))
    run('1/r in all six', SPREAD=WRONG)
    run('a point that falls as the square', POINT=lambda X: .4 / r6(X) ** 2)
    run('light with no outside part taken for the whole', track=lambda c, **k: b['track'](1, E=.98, R=.2, outside=False))
    run('kinds with levels of their own', levels=lambda c, a=.3, N=3: [x - 1e-3 * i for i,
        x in enumerate(b['levels'](c, a, N))])
    run('streams in four directions', pull=lambda w: b['pull'](w) / 2)
    run('light bent as seen', bends_light=lambda k, D=8: 1.)
    run('gravity beats like light', squash_beat=lambda: (3., 6.))
    run('dial by one', count=lambda n, h: n * n - h)
    run('gaps one row each', gapdials=lambda k: [(2 * (k * k - h * h), h) for h in range(1, k)])
    run('sizes as light squared', STEP=2)
    run('deuteron as heavy as three', MDE=5496.9)
    run('light twice as strong', AL=2 / 137.035999)
    run('quarter turn of nothing', quarter_turn=lambda: [1, 1])
    return res


def main():
    if '--mutants' in sys.argv:
        r = mutants(); n = sum(bool(x) for _, x in r)
        for name, x in r: print(('caught  ' if x else 'MISSED  ') + name + ': ' + ', '.join(x))
        print(f'{n} of {len(r)} caught'); sys.exit(n != len(r))
    r = checks()
    for n, ok, s in r:
        print(('ok    ' if ok else 'FAIL  ') + n + (f'   [{s}]' if s and '--selftest' not in sys.argv else ''))
    print(f'{sum(o for _, o, _ in r)} of {len(r)}'); sys.exit(any(not o for _, o, _ in r))


if __name__ == '__main__': main()
