#!/usr/bin/env python3.11
"""realized_1042: how much of a README is at position n, how much is here, and how much is only in the corridor (item 1042, question 4).
T(X): the bits of the README's list that X by itself tells (unknown list's disorder less known list's).
n's part = (N + T(n) - T(all the rest))/2; ours alike; the corridor's part = what is left of N = half of what the hole adds to n's telling
and to ours. r01 is the one lemma; r02 to r05 what follows; r06 to r11 the courses, by a cut sum and by whole states that stir; r12 the
white face; r13, r14 two whole planes with the one hole between them; r15, r16 the other glow and our face going on; r18 at both at once.
python3.11 -B realized_1042.py [--selftest | --mutants | --curves | --words [docket68's folder]]      numbers from the record are marked (record)"""
import csv, math, os, random, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); D68 = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(HERE)
near = lambda a, b, t=1e-9: abs(a - b) <= t
LN2 = math.log(2)


# ------------------------------------------------------------------------------------------------- small states, exact
def S(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-13]; return float(-(w * np.log2(w)).sum())


def part(psi, dims, keep):
    """the state of the places in keep, from a whole in one pure state"""
    t = np.moveaxis(psi.reshape(dims), keep, range(len(keep))).reshape(int(np.prod([dims[i] for i in keep] or [1])), -1)
    return t @ t.conj().T


def told(states, p, dims, keep):
    """bits of the list that the places in keep tell; states[s] is the whole when the list is s"""
    if not keep: return 0.0
    r = [part(x, dims, keep) for x in states]; return S(sum(a * b for a, b in zip(p, r))) - sum(a * S(b) for a, b in zip(p, r))


def rnd(rng, n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n); return v / np.linalg.norm(v)


BELL = [np.array(v, complex) / 2 ** .5 for v in ([1, 0, 0, 1], [1, 0, 0, -1], [0, 1, 1, 0], [0, 1, -1, 0])]


def r01(m=0):
    """THE LEMMA. Let a piece of q bits lie between two parts A and B. What it adds to what A tells and what it adds to what B tells come to
    between 0 and 2q together, for any whole, one that loses something too. 300 wholes by chance, and two that reach the top. (Proof: the sum is
    S(H|A)+S(H|B) less S(H|A,s)+S(H|B,s); the first is 2q at most, the second never below nought, strong subadditivity.)"""
    rng, low, top = np.random.default_rng(1), 9., -9.
    for k in range(300):
        q = 1 + k % 2; dims = (2, 2, 2 ** q, (1, 2, 4)[k % 3]); n = 2 + k % 7                              # A, B, piece, what is lost
        st = [rnd(rng, int(np.prod(dims))) for _ in range(n)]; p = rng.dirichlet(np.ones(n)); t = lambda K: told(st, p, dims, K)
        g = t([0, 2]) - t([0]) + t([1, 2]) - t([1]); low = min(low, g); top = max(top, g - 2 * q * (1 if not m else .2))
    pair = [np.kron(b, [1, 0]) for b in BELL]                                                              # piece and A are one full pair
    st = [x.reshape(2, 2, 2).transpose(1, 2, 0).reshape(-1) for x in pair]; t = lambda K: told(st, [.25] * 4, (2, 2, 2), K)
    a = t([0, 2]) - t([0]), t([1, 2]) - t([1]); st = [np.eye(8)[4 * 0 + 2 * 0 + s] for s in (0, 1)]
    b = [told(st, [.5, .5], (2, 2, 2), [i, 2]) - told(st, [.5, .5], (2, 2, 2), [i]) for i in (0, 1)]
    return low > -1e-9 and top < 1e-9 and near(a[0], 2, 1e-9) and near(a[1], 0) and near(sum(b), 2, 1e-9), \
        "least %.3f, nowhere over 2q (nearest %.2f under); tops reached: with a pair at A %.0f + %.0f, a bare bit %.0f + %.0f" % ((low, -top) + a + tuple(b))


def r02(m=0):
    """the row I3s's count, «in full pairs, a mere copy as half», is exactly (N + told by n - told by the rest)/2, for a whole that loses
    nothing and any odds of the lists"""
    rng, worst = np.random.default_rng(2), 0
    for k in range(20):
        n, dims = 4, (2, 3, 4); d = 24; U = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))[0]
        p = rng.dirichlet(np.ones(n)); st = [U[:, s] for s in range(n)]; H = -(p * np.log2(p)).sum()
        psi = np.concatenate([p[s] ** .5 * st[s] for s in range(n)]); D = (n,) + dims                      # the list's twin, n, glow, hole
        full = (S(part(psi, D, [0])) + S(part(psi, D, [1])) - S(part(psi, D, [0, 1]))) / 2
        mine = (H + told(st, p, dims, [0]) - (1 if not m else 0) * told(st, p, dims, [1, 2])) / 2; worst = max(worst, abs(full - mine))
    return worst < 1e-9, "off by %.0e in 20 wholes" % worst


def r03(m=0):
    """a README that goes as one, a times «here» and b times «at n»: n's part is b^2, to the letter; of several pieces each with its own odds it is
    their mean"""
    worst, e = 0, np.eye(5)
    for b2 in (0, .1, .5, .9, 1):
        st = [(1 - b2) ** .5 * np.kron(e[s + 1], e[0]) + b2 ** .5 * np.kron(e[0], e[s + 1]) for s in range(4)]
        t = [told(st, [.25] * 4, (5, 5), [i]) for i in (0, 1)]; worst = max(worst, abs((2 + t[1] - t[0]) / 2 / 2 - (b2 if not m else b2 ** 2)))
    e = np.eye(3); w = lambda s, b2: ((1 - b2) ** .5 * np.kron(e[s + 1], e[0]) + b2 ** .5 * np.kron(e[0], e[s + 1])).reshape(3, 3); odds = (.2, .7)
    st = [np.einsum("ab,cd->acbd", w(s, odds[0]), w(u, odds[1])).reshape(-1) for s in (0, 1) for u in (0, 1)]
    t = [told(st, [.25] * 4, (9, 9), [i]) for i in (0, 1)]; two = (2 + t[1] - t[0]) / 4
    return worst < 1e-9 and near(two, .45, 1e-9), "n's part less b^2: %.0e; two pieces at 0.2 and 0.7: %.3f" % (worst, two)


def r04(m=0):
    """one number, three meanings. n's part is 1 just when n tells all and the rest tells nothing. At a half n can tell all (a copy is left here) or
    nothing (a letter and its key)"""
    def see(st, dims, n, rest):
        p = [1 / len(st)] * len(st); N = math.log2(len(st)); a, b = told(st, p, dims, n), told(st, p, dims, rest); return (1 + (a - b) / N) / 2, a / N, b / N
    e = np.eye(4); copy = see([np.kron(e[s], e[s]) for s in range(4)], (4, 4), [0], [1]); key = see(BELL, (2, 2), [0], [1])
    over = see([np.kron(e[s], rnd(np.random.default_rng(4), 4)) for s in range(4)], (4, 4), [0], [1])
    ok = all(near(x, y, 1e-9) for x, y in zip(copy + key + over, (.5, 1, 1, .5, 0, 0, 1, 1, 0)))
    return ok != bool(m), "copy left here %s; letter and key %s; over there, nothing left here %s" % tuple("%.1f (n tells %.0f, rest %.0f)" % x for x in (copy, key, over))


def r05(m=0):
    """pairs held beforehand tell n nothing, whatever is done with the other halves: n's part is nought till something has come"""
    rng, worst = np.random.default_rng(5), 0
    for _ in range(20):
        st = []
        for s in range(4):                                                      # n: 2 bits; hole with the other halves: 2 bits; the list stays on our side
            U = np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0]; psi = (np.eye(4) @ U.T).reshape(-1) / 2
            st.append(np.kron(psi, np.eye(4)[s]))
        t = [told(st, [.25] * 4, (4, 4, 4), K) for K in ([0], [1, 2])]; worst = max(worst, abs((2 + t[0] - t[1]) / 4), abs(t[0] - (0 if not m else 1)))
    return worst < 1e-9, "n's part with 2 full pairs and nothing passed: %.0e" % worst


# ------------------------------------------------------------------------------------- a hole that stirs, by the least cut
def cut(net, A):
    """disorder of the parts A of a whole made step by step, each step stirred well: the least cut through the steps"""
    a = b = None
    for i, (room, legs) in enumerate(net):
        x, y = sum(d for l, d in legs if l in A), sum(d for l, d in legs if l not in A)
        if i: w = net[i - 1][0]; a, b = min(a, b + w) + x, min(b, a + w) + y
        else: a, b = x, y
    w = net[-1][0]; return min(a + (w if "H" in A else 0), b + (0 if "H" in A else w))


def amounts(net, rest=0.0):
    """n's part, ours, the corridor's, and what n tells; the README's N bits are 1; rest: what of it hasn't gone in yet"""
    I = lambda A: (cut(net, {"R"}) + cut(net, A) - cut(net, A | {"R"})) / 2
    known = [(r, [x for x in legs if x[0] != "R"]) for r, legs in net]
    n, us = I({"P", "G"}), I({"U"}) + rest; return n, us, 1 - n - us, cut(net, {"P", "G"}) - cut(known, {"P", "G"})


CASES = {  # room, pairs at n, glow here and at n for each bit while it is written, share of the later glow that comes out at n
    "own size, N pairs, all to n": (1, 1, 1, 0, 1), "own size, no pairs, all to n": (1, 0, 1, 0, 1), "room 2 N, all to n": (2, 0, 1, 0, 1),
    "room 2.41 N, 1.41 of glow here, all to n": (1 + 2 ** .5, 0, 2 ** .5, 0, 1), "one hole, both planes drain alike": (1, 0, .5 ** .5, .5 ** .5, .5),
    "one hole, then all to n": (1, 0, .5 ** .5, .5 ** .5, 1), "own size, N pairs, known law: all here": (1, 1, 1, 0, 0), "room 2 N, known law: all here": (2, 0, 1, 0, 0)}


def course(case, spare=2.0, K=40, L=240, marks=()):
    """follows a case: (phase, how far, room, n's, ours, corridor's, told by n). spare: bits of glow for each bit of room lost (lanes 2, free 4/3)"""
    room, pairs, ku, kn, ton = case; net = [(room, [("P", pairs)])]; out = [("before", 0, 0, 0.0, 1.0, 0.0, 0.0)]
    for k in range(K):
        net.append((room, [("R", 1 / K), ("U", ku / K), ("G", kn / K)]))
        if (k + 1) % 10 == 0: out.append(("write", (k + 1) / K, room) + amounts(net, 1 - (k + 1) / K))
    for l in range(L):
        M = room * (1 - (l + 1) / L); g = spare * room / L; net.append((M, [("U", g * (1 - ton)), ("G", g * ton)]))
        if (l + 1) % 12 == 0 or l + 1 == L: out.append(("leaving", (l + 1) / L, M) + amounts(net))
    return out


RUN = {}
def get(name, spare=2.0):
    if (name, spare) not in RUN: RUN[name, spare] = course(CASES[name], spare)
    return RUN[name, spare]


clip = lambda x: min(1.0, max(0.0, x))


def r06(m=0):
    """own size, N pairs, all to n: nought till the write is done, then 1.5 (1 - M/N), and whole when a third of the room is left. What n tells is 2 f - 1,
    from a half on. Without pairs n never gets over a half and tells nothing at all"""
    a = get("own size, N pairs, all to n"); b = get("own size, no pairs, all to n"); k = 1.5 if not m else 1.0
    ok = all(near(x[3], clip(k * (1 - x[2])) if x[0] == "leaving" else 0, .01) and near(x[6], clip(2 * x[3] - 1), .01) and near(x[4], 1 - x[1] if x[0] != "leaving" else 0, .01) for x in a)
    return ok and max(x[3] for x in b) < .51 and max(x[6] for x in b) < .01, "n's part at M = .9, .7, .5, .3 N: %s; without pairs at most %.2f, told %.2f" % (
        ", ".join("%.2f" % next(x[3] for x in a if x[0] == "leaving" and near(x[2], M, .001)) for M in (.9, .7, .5, .3)), max(x[3] for x in b), max(x[6] for x in b))


def r07(m=0):
    """more room and no pairs: n gets nothing at all till a third of the room is gone (2 N: from M = 4/3 N to 2/3 N; 2.41 N with 1.41 of glow here:
    from 1.47 to 0.80), then it goes three halves as fast as the room"""
    ok, say = True, []
    for name, M0, k in (("room 2 N, all to n", 2, 1), ("room 2.41 N, 1.41 of glow here, all to n", 1 + 2 ** .5, 2 ** .5)):
        lo, hi = (1 + 2 * M0 - k) / 3, (2 * M0 - 1 - k) / 3; say.append("%.2f to %.2f" % (lo, hi))
        ok &= all(near(x[3], clip((1.5 if not m else 1) * (lo - x[2])) if x[0] == "leaving" else 0, .02) and near(x[6], clip(2 * x[3] - 1), .02) for x in get(name))
    return ok, "; ".join(say)


def r08(m=0):
    """one hole that both planes drain alike: the corridor's part is just M/N, its very top, and n's and ours are alike all the time; at the end a half each, and
    neither tells anything. If all goes to n after the write, the course is that of own size with pairs, without a pair"""
    a = get("one hole, both planes drain alike"); ok = all(near(x[5], x[2], .01) and near(x[3], x[4], .01) and x[6] < .01 for x in a if x[0] == "leaving"); e = a[-1]
    b, c = get("one hole, then all to n"), get("own size, N pairs, all to n"); ok &= all(near(x[3], y[3], .01) for x, y in zip(b, c))
    return ok and near(e[3], .5 if not m else 1, .01) and near(e[5], 0, .01), "at the end n %.2f, here %.2f, told at n %.2f" % (e[3], e[4], e[6])


def r09(m=0):
    """ONLY WHILE: in every course the corridor's part lies between 0 and M/N, nought before the hole is there and once it is gone; n's part never falls and
    rises by no more than what has passed to n; and the three parts make one"""
    worst, bad = 9., 0
    for name in CASES:
        last = None
        for x in get(name):
            bad += x[5] < -1e-9 or x[5] > x[2] * (1 if not m else .5) + 1e-9 or not near(x[3] + x[4] + x[5], 1)
            if last and x[0] == "leaving" == last[0]: bad += x[3] < last[3] - 1e-9 or x[3] - last[3] > 2 * (last[2] - x[2]) * CASES[name][4] + 1e-9
            last = x
        bad += not near(last[5], 0, 1e-9) or not near(get(name)[0][5], 0)
    return bad == 0, "%d courses, %d breaks" % (len(CASES), bad)


# ------------------------------------------------------------------------ whole states that stir, run (yes-no algebra)
class Whole:
    """pure states that whole-number moves make: a row a check, two columns a bit; disorder of a part = rank of its columns less its size"""
    def __init__(s, n, seed): s.t = np.zeros((n, 2 * n), np.uint8); s.n, s.used, s.rng = n, 0, np.random.default_rng(seed)
    def blank(s): a = s.used; s.used += 1; s.t[a, s.n + a] = 1; return a
    def pair(s):
        a, b = s.blank(), s.blank(); s.t[a], s.t[b] = 0, 0; s.t[a, [a, b]] = 1; s.t[b, [s.n + a, s.n + b]] = 1; return a, b
    def stir(s, H):
        H = np.array(H); c = np.concatenate([H, s.n + H]); sub = s.t[:, c]; h = len(H)
        for _ in range(3 * h + 4):
            a = s.rng.integers(0, 2, 2 * h, dtype=np.uint8); k = (sub @ np.concatenate([a[h:], a[:h]])) & 1; sub ^= np.outer(k, a)
        s.t[:, c] = sub
    def disorder(s, A):
        if not A: return 0
        c = list(A) + [s.n + a for a in A]; basis, size = {}, 0
        for row in s.t[:, c]:
            v = int("".join(map(str, row)), 2)
            while v:
                b = v.bit_length()
                if b not in basis: basis[b] = v; size += 1; break
                v ^= basis[b]
        return size - len(A)


def trip(N, room, pairs, alike, known, seed=3, stir=True):
    """N bits in, one bit of glow for each; then two bits for each bit of room lost. alike: every second bit of glow comes out at n all along; else the first
    N here and all the rest at n. Yields (room left, n's disorder, n's with the list, ours, ours with the list) while it leaves"""
    w = Whole(4 * N + 3 * room, seed); H, n, us, ref, out = [], [], [], [], []
    for i in range(room):
        if i < pairs: a, b = w.pair(); H.append(a); n.append(b)
        else: H.append(w.blank())
    for k in range(N):
        if known: H.append(w.blank())
        else: a, b = w.pair(); H.append(a); ref.append(b)
        if stir: w.stir(H)
        (n if alike and k % 2 else us).append(H.pop())
    left = room
    while left >= 1:
        H.append(w.blank())
        if stir: w.stir(H)
        n.append(H.pop()); (us if alike else n).append(H.pop()); left -= 1
        if left % 4 == 0: out.append((left, w.disorder(n), w.disorder(n + ref), w.disorder(us), w.disorder(us + ref)))
    return out


def r10(m=0):
    """run on whole states of 24 README bits that stir: own size with pairs, and room 2 N: the same courses as by the least cut, and what n tells"""
    N, worst, say = 24, 0, []
    for room, pairs, lo in ((N, N, 1.0), (2 * N, 0, 4 / 3)):
        a, b = trip(N, room, pairs, False, False, stir=not m), trip(N, room, pairs, False, True, stir=not m)
        for (M, n, nr, _, _), (_, nk, _, _, _) in zip(a, b):
            f = (N + n - nr) / 2 / N; law = clip(1.5 * (lo - M / N)); worst = max(worst, abs(f - law), abs((n - nk) / N - clip(2 * law - 1))); say.append("%.2f/%.2f" % (f, law))
    return worst < .09, "n's part, run/law: %s; worst %.3f" % (" ".join(say[:5] + say[6:14]), worst)


def r11(m=0):
    """the same run for one hole that both planes drain alike: the corridor's part is M/N, and at the end both have a half"""
    N, worst = 24, 0; a = trip(N, N, 0, True, False, stir=not m)
    for M, n, nr, u, ur in a:
        fn, fu = (N + n - nr) / 2 / N, (N + u - ur) / 2 / N; worst = max(worst, abs(1 - fn - fu - M / N), abs(fn - fu))
    return worst < .09, "worst %.3f; at the end n %.2f, here %.2f" % (worst, fn, fu)


def r12(m=0):
    """in time. Room falls as (1 - t)^(3/4) of the leaving, for its pace per beat stays and a beat shrinks with the hole. So n starts at once with pairs, at 0.42 of the
    leaving without (2 N); a half at 0.42, 0.60; whole at 0.77 both; the hole lasts on to 1. The leaving is 1.5 writes at own size, 3 at 2 N (record).
    While the face is white under a millionth of it is out (RL), in some 65 beats of 4e18 or more"""
    def when(M): return 1 - M ** (4 / 3)
    M, t, dt = 1.0, 0.0, 1e-5; seen = {}
    while M > 1e-3:
        M -= dt * .75 * M ** (-1 / 3); t += dt
        for k in (2 / 3, .5, 1 / 3):
            if k not in seen and M <= k: seen[k] = t
    ok = all(near(seen[k], when(k), 1e-3) for k in seen) and near(t, 1, 2e-3)
    white = (8 * 106.75 * 65 / (45 * LN2)) ** .25 * (1.3e28) ** (-.25) * (1 if not m else 10)
    return ok and near(when(2 / 3), .418, .001) and near(when(.5), .603, .001) and near(when(1 / 3), .769, .001) and white < 1e-6, \
        "M = 2/3, 1/2, 1/3 of the start at %.3f, %.3f, %.3f; out while white %.1e of N; 65 beats are %.0e of the leaving" % (
            when(2 / 3), when(.5), when(1 / 3), white, 65 / 4e18)


# -------------------------------------------------------------------------------- two whole planes, the one hole between them
def plane(th0, far=3000.0):
    """a thin plane at rest in the field of a round hole of radius 1 in five directions, from the face at the angle th0 off the axis:
    (R^4 f sin^2 th th'/w)' = 2 R^2 sin th cos th w, w = sqrt(1 + f R^2 th'^2), f = 1 - 1/R^2. Gives its height far off, and A in height = h + A/rho"""
    def rhs(R, y):
        th, P = y; f = 1 - 1 / R ** 2; s = math.sin(th); q = P / (R ** 3 * math.sqrt(f) * s * s)                   # P = R^4 f s^2 th'/w; q = sqrt(f) R th'/w
        g = q / math.sqrt(1 - q * q); return [g / (R * math.sqrt(f)), 2 * R * R * s * math.cos(th) * math.sqrt(1 + g * g)]
    e = 1e-7; c = math.cos(th0) / math.sin(th0)
    sol = solve_ivp(rhs, (1 + e, far), [th0 + c * e, 2 * e * math.sin(th0) * math.cos(th0)], rtol=1e-10, atol=1e-13, method="LSODA", dense_output=True)
    z = lambda R: R * math.cos(sol.sol(R)[0]); rho = lambda R: R * math.sin(sol.sol(R)[0]); a, b = far / 30, far
    A = (z(a) - z(b)) / (1 / rho(a) - 1 / rho(b)); low = min(z(R) for R in np.geomspace(1 + 2 * e, far, 400)); return z(b) - A / rho(b), A, low


def r13(m=0):
    """both can run into the one hole and not touch: a plane that starts above the middle stays above it all the way out. To first order it lies flat (exact: the
    angle off the middle goes as 1/R), so the hole hardly bends it: height far off up to 1.0 r, A under 0.5 r^2"""
    say, ok, top = [], True, 0
    for deg in (89, 75, 60, 45, 30, 20, 12):
        h, A, low = plane(math.radians(deg)); top = max(top, h); ok &= low > 0 and abs(A) < 1; say.append("%d: %.3f, %+.3f" % (deg, h, A))
    h, A, _ = plane(math.radians(89)); d = math.radians(1); ok &= near(h / d, 1 if not m else 1.1, 2e-3) and abs(A / d) < 1e-2
    return ok, "degrees off the axis: height, A: " + "; ".join(say)


def r14(m=0):
    """farther out they cut each other, hole or no hole. Gap(rho) = D + 2A/rho - rho^2/l: each quiet plane bends toward the other (exact in an empty bulk: they meet at
    l sqrt(e^(D/l) - 1)), and what stands at one spot pulls as 1/rho only. So for no A at all does it stay open; to double the distance takes A of a million r^2"""
    say, ok = [], True
    for ell, r in ((.667e-9, 8.5e-18), (10.607e-6, 2.1e-16)):
        for deg in (60, 30):
            h, A, _ = plane(math.radians(deg)); D, a = 2 * h * r, A * r * r; gap = lambda x: D + 2 * a / x - x * x / ell * (1 if not m else 0)
            bare = math.sqrt(ell * D)
            try: x = brentq(gap, r, 1e6 * bare, xtol=1e-40, rtol=1e-15)
            except ValueError: return False, "never cut"
            ok &= abs(x / bare - 1) < 1e-4 and near(ell * math.sqrt(math.expm1(D / ell)) / bare, 1, 1e-6); need = 1.5 * D * 2 * bare / r ** 2
            say.append("D %.2f r: %.1e m, moved by %.0e; to double it A = %.0e r^2" % (D / r, x, x / bare - 1, need))
    return ok, "; ".join(say)


def r15(m=0):
    """by free waves (4/3 bits of glow for each bit of room): own size with pairs 7/6 (1 - M/N), whole at a seventh of the room; the one hole M/N again"""
    a = get("own size, N pairs, all to n", 4 / 3); b = get("one hole, both planes drain alike", 4 / 3); k = 7 / 6 if not m else 1.5
    return all(near(x[3], clip(k * (1 - x[2])), .01) for x in a if x[0] == "leaving") and all(near(x[5], x[2], .01) for x in b if x[0] == "leaving"), "as said"


def r16(m=0):
    """if our face goes on first and y N bits of glow come out here, n's part ends at 1 - 3y/4 at most and n tells 1 - 3y/2 (record: each bit costs one and a half)"""
    ok, say = True, []
    for y in (.2, .4):
        net = [(1, [("P", 1)])] + [(1, [("R", 1 / 40), ("U", 1 / 40)])] * 40; M = 1.0; K = 400
        for k in range(K):
            M2 = 1 - (k + 1) / K; g = 2 / K; net.append((M2, [("U" if (k + 1) * g <= y + 1e-9 else "G", g)]))
        n, us, c, t = amounts(net); ok &= near(n, 1 - .75 * y, .01) and near(t, 1 - (1.5 if not m else 1) * y, .01); say.append("y %.1f: n's part %.2f, told %.2f" % (y, n, t))
    return ok, "; ".join(say)


def r17(m=0):
    """p pairs at own size: n's part ends at a half and a half of p/N, and it tells p/N: each pair one bit; no pair, nothing told"""
    ok, say = True, []
    for p in (0, .25, .5, 1):
        e = course((1, p, 1, 0, 1), K=40, L=120)[-1]; ok &= near(e[3], .5 + p / 2, .01) and near(e[6], p if not m else p / 2, .01); say.append("%.2f: %.2f, %.2f" % (p, e[3], e[6]))
    return ok, "pairs: n's part, told: " + "; ".join(say)


def r18(m=0):
    """AT BOTH AT ONCE: when the write is done, in the four ways in which n can still get all, n and we each tell nothing, and either one with the hole tells all.
    Where n can't (own size, no pairs) n tells nothing with the hole either, and we with the hole all"""
    say, ok = [], True
    for name, (room, pairs, ku, kn, _) in list(CASES.items())[:5]:
        net = [(room, [("P", pairs)])] + [(room, [("R", 1 / 40), ("U", ku / 40), ("G", kn / 40)])] * 40
        known = [(r, [x for x in legs if x[0] != "R"]) for r, legs in net]; t = lambda A: cut(net, A) - cut(known, A)
        v = t({"P", "G"}), t({"U"}), t({"P", "G", "H"}), t({"U", "H"}); say.append("%.1f %.1f %.1f %.1f" % v)
        want = (0, 0, 1, 1) if "no pairs, all" not in name or room > 1 else (0, 0, 0, 1); ok &= all(near(x, y if not m else 1 - y, .01) for x, y in zip(v, want))
    return ok, "told by n, by us, by n with the hole, by us with the hole: " + "; ".join(say)


CHECKS = [v for k, v in sorted(globals().items()) if k[0] == "r" and k[1:].isdigit()]


def words():
    """every old text of the proposals stands once in its file"""
    bad = n = 0
    for row in csv.reader(open(os.path.join(HERE, "..", "REALIZED-1042.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        if row and row[0].startswith("W"):
            n += 1; c = open(os.path.join(D68, row[1]), encoding="utf-8").read().count(row[2]); bad += c != 1
            if c != 1: print("stands %d times:" % c, row[1], row[2][:80])
    print("%d words, %d bad" % (n, bad)); return bad == 0 and n > 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if mode == "--words":
        print("the changes of words have been carried or wait for M (CHECK-QUESTIONS-1042.tsv tells what became of each); --words belongs to the pages as first written")
        sys.exit(0)
    if mode == "--curves":
        for name in CASES:
            print(name)
            for x in get(name): print("  %-8s %.2f  room %.3f  n %.3f  here %.3f  corridor %.3f  told at n %.3f" % x)
        sys.exit(0)
    bad = 0
    for c in CHECKS:
        ok, say = c(0 if mode == "--selftest" else 1); good = ok if mode == "--selftest" else not ok; bad += not good
        print(c.__name__, ("ok" if good else "FAILS") if mode == "--selftest" else ("caught" if good else "MISSED"), say if mode == "--selftest" else "")
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); sys.exit(1 if bad else 0)
