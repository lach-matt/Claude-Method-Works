#!/usr/bin/env python3
"""CHECK-CHAINRUN-1043: second reader of the chain page (item 1043, F). Own code, own roads; nothing is taken from the page's
program. One process, one thread. Amounts and counts only.

N bits of the README; r, E, beat, T radius, weight, light's time over r, warmth of the lightest hole with room for N, far
narrower than l. x: pace of clocks far off in n's sky over ours. mu: how many times ours n's grains weigh.
Closed, not worked: how a share is found, sorted or read; how two sides are tied.

python3.11 -B check_chainrun_1043.py --selftest | --mutants | --tables | --words | --lean"""
import glob, os, subprocess, sys, time
sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
from math import atanh, exp, log, pi, sqrt
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.environ.get("DOCKET68") or next((d for d in [os.path.dirname(HERE)] + glob.glob("/home/*/*/research/*/docket68")
                                          if os.path.exists(os.path.join(d, "STATEMENT-998.md"))), os.path.dirname(HERE))
LEAN = "/root/sci/bin/lean/lean"
G, HB, C, Q, MU0 = 6.67430e-11, 1.054571817e-34, 299792458.0, 1.602176634e-19, 4e-7 * pi
GEV, L2, LP2 = 1e9 * Q, log(2), HB * G / C**3
ELL = (0.667e-9, 10.607e-6)
BODY, CRUMB = 1.4e28, 1e17
LINE = 2 * pi * HB / (2 * Q) * 2                                 # one whole magnetic line of a pole of one step, h/e
TAT, ME, JOINS, MOST = 2.4188843e-17, 0.51099895e-3, 1.2e10, 6.2e16
PLACES = {"2.1": (exp(-13), .65, 1.0, 1.0), "5.1": (exp(-20), 1.25, 2.3, 1.0), "7.1": (exp(-30), .30, 3.5, 1.0), "2.3": (exp(-50), 1.0, 1.0, 7000.0)}
BROKEN = set()
bad = lambda k: k in BROKEN
near = lambda a, b, t=.01: abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
two = lambda v, f="%.3g": "; ".join(f % q for q in v)


# ------------------------------------------------------------------------------------------------------ the hole, by own road
def hole(N, l):
    """from heat's law: S = N ln2 = 2 pi^2 r^3/(4 G5 hbar/c^3), dE = T dS with T = hbar c/(2 pi r); E summed up by numbers"""
    a = 2 * pi**2 / (4 * G * l * HB / C**3)
    r = (N * L2 / a)**(1 / 3)
    k = 2 * pi if not bad("heat") else 4 * pi
    E = quad(lambda q: HB * C / (k * q) * 3 * a * q * q, 0, r)[0]
    return dict(r=r, E=E, beat=r / C, T=HB * C / (k * r), sig=3 * C**4 / (4 * pi * G * l * l))


def lines(N, i):
    """fewest that hold it against its own warmth (the record's rule, EMLINES-1020) and most that it bears; whole steps if few"""
    h = hole(N, ELL[i]); face = 4 * pi * h["r"]**2; B1 = sqrt(MU0 * h["sig"])
    e = sqrt(5 * log(.15 * .28 * N) * h["T"] / (12 * pi * h["sig"] * h["r"]**3))
    lo, hi = face * sqrt(2 * e) * B1 / (HB * pi / Q * 2), face * 1.418 * B1 * (1.23, 1.20)[i] / (2 * pi * HB / Q)
    return lo, hi


FREE = .4 * (106.75 + 1.9)                                       # the free glow as so many lanes, by rays: 16 pi r^2 of face, pi^2/120 a kind


def glow(K, Kin=None, planes=1):
    """bits that glow out for one that comes in, if what comes in keeps the hole's size. K lanes glow, Kin of them bring. Lane:
    power pi T^2/12, disorder 2 P/T; free waves: disorder 4/3 P/T"""
    Kin = Kin or K
    p = planes * K + (FREE if not bad("free") else 0)
    w = sqrt(p / Kin)                                            # how much warmer the stream is than the hole
    return (planes * K + FREE * 2 / 3) / (Kin * w), w


# ------------------------------------------------------------------------------- whole states: signs of a stabiliser state, GF(2)
class Whole:
    def __init__(s, seed=3): s.r = np.random.default_rng(seed); s.X = np.zeros((0, 0), bool); s.Z = s.X.copy()

    def add(s, x, z):
        n, k = s.X.shape[0], x.shape[0]
        for nm, b in (("X", x), ("Z", z)):
            M = np.zeros((n + k, n + k), bool); M[:n, :n] = getattr(s, nm); M[n:, n:] = b; setattr(s, nm, M)
        return list(range(n, n + k))

    def sure(s, k=1): return s.add(np.zeros((k, k), bool), np.eye(k, dtype=bool))

    def pair(s): return s.add(np.array([[1, 1], [0, 0]], bool), np.array([[0, 0], [1, 1]], bool))

    def cnot(s, a, b): s.X[:, b] ^= s.X[:, a]; s.Z[:, a] ^= s.Z[:, b]

    def cz(s, a, b): s.Z[:, b] ^= s.X[:, a]; s.Z[:, a] ^= s.X[:, b]

    def stir(s, A):
        A = np.array(A)
        for _ in range(3 * len(A) + 8 if not bad("stir") else 0):
            vx, vz = s.r.random(len(A)) < .5, s.r.random(len(A)) < .5
            hit = ((s.X[:, A] & vz).sum(1) + (s.Z[:, A] & vx).sum(1)) % 2 == 1
            s.X[np.ix_(hit, A)] ^= vx; s.Z[np.ix_(hit, A)] ^= vz

    def S(s, A):
        A, piv, rank = list(A), {}, 0
        if not A: return 0
        for row in np.hstack([s.X[:, A], s.Z[:, A]]):
            v = int("".join("1" if q else "0" for q in row), 2)
            while v:
                h = v.bit_length()
                if h not in piv: piv[h] = v; rank += 1; break
                v ^= piv[h]
        return rank - len(A)


def write(N, room, halves=0, carry=0, out=None, known=False, seed=1, grow=0):
    """a blank hole of `room`; first `halves` halves go in beside the README, one glow here for each; then the README of N bits,
    `carry` of it (0, 1, 2) bits on each half whose partner n keeps, and `out` glows here in all; the hole's room grows by `grow` meanwhile. What is left comes out at n.
    Returns what n tells of a settled list, and the hole's size at the end"""
    w = Whole(seed); H, n, us = w.sure(room), [], []
    for _ in range(halves):
        a, b = w.pair(); H.append(a); n.append(b); w.stir(H); us.append(H.pop())
    kin = (N + 1) // 2 if carry == 2 else N
    out, k = kin if out is None else out, 0
    for j in range(kin):
        if carry: a, b = w.pair(); n.append(b)
        else: a, = w.sure()
        for b in range(2 if carry == 2 else 1):
            if not known:                                        # a bit of an unknown list: a coin whose other copy is thrown away
                c, d = w.pair()
                (w.cnot if b == 0 else w.cz)(c, a)
        H.append(a)
        if grow:                                                  # room that the stream's surplus of energy makes: blank places
            size = room + round(grow * (j + 1) / kin)
            while len(H) < size + 1: H += w.sure()
        else: size = room
        w.stir(H)
        while k < round((j + 1) * out / kin):
            if len(H) <= size: H += w.sure()                      # glow beyond what comes in: a blank place of the vacuum goes along
            w.stir(H); us.append(H.pop(w.r.integers(len(H)))); k += 1
    return w, H + n


def told(**k):
    a, A = write(**k); b, B = write(known=True, **k)
    return a.S(A) - b.S(B)


def tied(h, steps, feed, here, there, paired=0, seed=5):
    """full pairs' worth between hole and n's holdings, when a hole of h is fed `feed` a step and gives `here`, `there`"""
    w = Whole(seed); H, U, n = w.sure(h), [], []
    for _ in range(steps):
        H += w.sure(feed - paired) if feed > paired else []
        for _ in range(paired): a, b = w.pair(); H.append(a); n.append(b)
        w.stir(H)
        for o, q in ((U, here), (n, there)):
            for _ in range(q): o.append(H.pop(w.r.integers(len(H))))
    return (w.S(H) + w.S(n) - w.S(U)) / 2


# ------------------------------------------------------------------------------------------------------------------- the checks
def k01():
    """the hole, by heat's law: width, weight; width x weight = 3 N ln2 hbar c/4 pi; flash at most N^3/4 (E R to the 3/4, E as R^2, N as R^3)"""
    a = [hole(N, l) for N in (BODY, CRUMB) for l in ELL]
    ok = all(near(h["r"] * h["E"], 3 * N * L2 * HB * C / (4 * pi), 1e-6) for h, N in zip(a, (BODY, BODY, CRUMB, CRUMB)))
    ok &= all(near(h[k], v, .006) for h, *w in zip(a, (7.0e-18, 1.76e-16, 1.35e-21, 3.39e-20), (1.05e19, 4.16e17, 3.88e11, 1.54e10)) for k, v in zip(("r", "E"), w))
    f = [N / (1.01 * N**((1 + 2) * .75 / 3 if not bad("flash") else .8)) for N in (BODY, CRUMB)]
    return ok and near(f[0], 1.08e7) and near(f[1], 1.76e4), "%s m; %s J; a flash is %s times short" % (two([h["r"] for h in a]), two([h["E"] for h in a]), two(f))


def fall(x):
    """a small hole let go at our plane, its path summed up in ds2 = -e^(-2z)dt2 + dz2 + ..: (pace there, turn there, speed there)"""
    f = lambda z: exp(-z)
    ev = lambda s, y: f(y[0]) - x
    ev.terminal = True
    s = solve_ivp(lambda s, y: [y[1], f(y[0])**2 * y[2]**2 if not bad("fall") else f(y[0])**2 * y[2], 2 * y[1] * y[2]], [0, 60], [0, 0, 1], events=ev, rtol=1e-11, atol=1e-13)
    z, v, t = s.y[:, -1]
    return f(z), f(z) * t, v / (f(z) * t)


def k02():
    """let go: turn 1/x beside n's plane, 0.71 of light's speed at half our gravity; what stops it there takes up 0.41 of its weight"""
    x = sqrt(.5); p, turn, v = fall(x); q = fall(.01)
    return near(turn, 1 / x, 1e-7) and near(v, .7071, 1e-3) and near(turn - 1, .414, .002) and near(q[1], 100, 1e-6), "turn %.4f, speed %.4f, taken up %.3f; at x = 0.01 turn %.3f" % (turn, v, turn - 1, q[1])


def books(x, way, rope="n"):
    """a hole of weight 1 beside it at our plane. (hole by our far clocks, by n's far clocks, standing beside it; what n's sky gets in all by
    n's clocks; what lands elsewhere by ours). Let down: heat's law at fixed room, E_far = sum of T_far dS, T_far = pace x T"""
    S = np.linspace(0, 1, 4001); mid = (S[1:] + S[:-1]) / 2; T = 2 / 3 * mid**(-1 / 3)
    stand = float((T * np.diff(S)).sum()); stand = stand / float((T * np.diff(S)).sum())
    if way == "by us": return 1.0, 1 / x, 1.0, 1 / x, 0.0
    far = float((x * T * np.diff(S)).sum()) / float((T * np.diff(S)).sum())
    if way == "let down": return far, far / x, stand, (1 / x if rope == "n" or bad("rope") else far / x), (0.0 if rope == "n" else 1 - far)
    return 1.0, 1 / x, 1.0, 1 / x, 0.0                           # let go: its motion goes along with it


def k03():
    """three ways, one sum: E/x in n's sky, if what stops the hole or lets it down is n's. If a rope from here lets it down, n gets E and we
    get the rest back. So 1046's «however it gets there» wants that «if». By our clocks n's share lies between x and 1"""
    ok, x = True, PLACES["2.1"][0]
    for q in (x, PLACES["2.3"][0], sqrt(.5)):
        a, b, c, d = books(q, "by us"), books(q, "let down"), books(q, "let go"), books(q, "let down", "ours")
        ok &= near(a[3], b[3], 1e-9) and near(a[3], c[3], 1e-9) and near(d[3], 1, 1e-9) and near(d[3] * q + d[4], 1, 1e-9)
    d = books(x, "let down", "ours")
    return ok, "2.1: E/x = %.2g E each way; with a rope of ours n gets %.3g E and we get %.6f E back" % (1 / x, d[3], d[4])


def k04():
    """rows E2xs and H2txs don't clash: w (ours) is x E once it stands beside n's plane, and w/x = E is what H2txs has on the spot"""
    ok = True
    for x, *_ in PLACES.values():
        w, wn, spot = books(x, "let down")[:3]; ok &= near(w / (x if not bad("rows") else 1), spot, 1e-9) and near(wn, 1, 1e-9)
    return ok, "w = xE, w/x = E at all four places"


def k05():
    """are (A) and (B) one trip? A count of waves settles it: glow with one wave a tick beside the hole comes to n's far sky as 1/x waves a tick there
    in (A), as 1 in (B). That ratio is found by who stands there, so it is the same for all: two trips, with one total"""
    x = PLACES["2.1"][0]; pace = lambda way: 1.0 if way == "by us" and not bad("one") else x
    r = [pace(w) / x for w in ("by us", "let down")]
    return near(r[0], exp(13)) and near(r[1], 1) and r[0] != r[1], "colour beside the hole over colour far out at n: %.3g and %.3g" % tuple(r)


def k06():
    """PAIRS, by whole states (16 bits, a blank hole of 16, all glow here): halves beside the README: n tells next to nothing; README borne by the
    halves, a bit on each: all but a bit or two; two bits on each half: all, with half the pairs; no pairs and twice the room: all"""
    N = 16; mean = lambda **k: sum(told(N=N, seed=s, **k) for s in (1, 2, 3)) / 3
    c = 1 if not bad("beside") else 0
    a = mean(room=N, halves=2 * N); b = mean(room=N, carry=c); d = mean(room=N, carry=2); e = mean(room=2 * N); f = mean(room=N)
    return a <= 2 and b >= N - 2.5 and d >= N - 2.5 and e >= N - 1.5 and f <= 2, "beside %.1f; borne %.1f; two bits a half %.1f; twice the room %.1f; none %.1f of 16" % (a, b, d, e, f)


def k07():
    """the ledger where more glows out than comes in: told <= room + halves - glow here. 20 bits, room 20, 20 halves, glow 20, 24, 28"""
    N, t = 20, []
    for o in (20, 24, 28): t.append(sum(told(N=N, room=N, carry=1, out=o, seed=s) for s in (1, 2)) / 2)
    want = [N + N - o * (1 if not bad("ledger") else 0) for o in (20, 24, 28)]
    return all(abs(a - b) <= 2.5 for a, b in zip(t, want)) and all(a <= b + 1e-9 for a, b in zip(t, want)), "told %s, the ledger %s" % (two(t), two(want))


def best(g, per=2):
    """the most that n tells with a hole of the README's own size, halves with `per` bits each in the stream: max of min(per P, N - (g - 1)P); and the
    room that it takes to tell all"""
    return per / (per + g - 1), 1 + (g - 1) / per


def lanes(name): return (8, 5) if name == "body" else (9, 9)


def k08():
    """which READMEs pairs can serve at their own size. Body: g - 1 = 2e-5 to 1e-4; 1e-4 to 2e-4. 1e17 bits on the fewest lines 1.11; 1.41. By electrons
    alone 2.83; 2.24: then no number of halves does it at the own size"""
    out, ok = [], True
    for name, N in (("body", BODY), ("crumb", CRUMB)):
        for i in (0, 1):
            lo = max(lines(N, i)[0], 25000 if (name, i) == ("body", 1) else 0); lo = np.ceil(lo) if lo < 1000 else lo
            out.append(glow(lanes(name)[i] * lo)[0])
    el = [glow(k * 1e5, 1e5)[0] for k in (8, 5)]
    ok = out[0] - 1 < 1e-4 and out[1] - 1 < 1e-3 and near(out[2], 1.11, .01) and near(out[3], 1.41, .01) and near(el[0], 2.83, .01) and near(el[1], 2.24, .01)
    b = [best(g if not bad("best") else 1) for g in (out[2], out[3], *el)]
    ok &= near(b[3][0], .618, .01) and near(b[2][1], 1.91, .01)
    return ok, "g - 1: %s; crumb g %s, electrons %s; told at most %s of it at the own size; room for all %s N" % (two([q - 1 for q in out[:2]], "%.1e"), two(out[2:]), two(el), two([q[0] for q in b], "%.2f"), two([q[1] for q in b], "%.2f"))


def k09():
    """the least README whose own-size hole does with pairs: g - 1 <= 0.015 (the flash leaves 1.5 in 100 of room). On the fewest lines; on the most"""
    need = brentq(lambda K: glow(K)[0] - 1 - .015, 5, 1e6)
    N = [brentq(lambda q: lines(10**q, i)[k] - need / 9, 12, 30) for i in (0, 1) for k in (0, 1)]
    say = [10**q for q in N]
    return near(need, 480, .12) and say[1] < CRUMB < say[0] and say[2] > say[3] > CRUMB, "%.0f lanes; fewest lines from %s bits, most lines from %s bits" % (need, two([say[0], say[2]], "%.1g"), two([say[1], say[3]], "%.1g"))


def k10():
    """«half at the most in a hole that keeps its size» (730's entry): whole states of 20. Fed with known stuff, both planes alike: half. n's alone: all.
    Halves fed in: all glow here: half; both planes alike: all"""
    h = 20; r = [tied(h, 20, 2, 1, 1), tied(h, 20, 2, 0, 2), tied(h, 20, 2, 2, 0, 2), tied(h, 20, 2, 1, 1, 2)]
    want = (h / 2, h, h / 2 if not bad("half") else h, h)
    return all(abs(a - b) <= 1.5 for a, b in zip(r, want)), "%s of 20 full pairs" % two(r, "%.1f")


def k11():
    """the turn: does a bit that went in first wait? In the empty round inside two crossings lie at one width with (1/f)(c dt)^2 > 0 between them: apart as places,
    so neither is first. A ray that sets out a share d past the edge reaches what comes in some ln(1/d) beats later at the most"""
    ok = all((1 / q**2 - 1) * 1.0 > 0 for q in np.linspace(.01, .99, 50))                # g_tt inside, r0 = 1, per (c dt)^2
    reach = lambda d: 2 * (atanh(1 - d) - (1 - d))                                       # twice the sum of q^2/(1 - q^2) dq, 0 to 1 - d
    a = [reach(d) for d in (1e-6, 1e-12)]; slope = (a[1] - a[0]) / log(1e6)
    beats = a[1] if not bad("wait") else a[1] * 1e17
    return ok and near(slope, 1, .01) and beats < 65, "a ray from 1e-6; 1e-12 past the edge bridges %.1f; %.1f beats; the write lasts 6e18 and more" % tuple(a)


def k12():
    """charges: 6 ln2/pi^2 a nat at any warmth of the stream, so 0.292 N: 4.1e27 and 2.9e16, for the crumb as well; the page's 2.3e16; 1.6e16 have
    the warmth in them once more (their charges times their energy miss the energy told by 1.26; 1.86)"""
    num = quad(lambda u: 1 / (exp(u) + 1), 0, 60)[0] / pi                                # both signs, a lane, T = 1, a beat of r = 1
    ent = pi / 6
    n = num / ent * L2 * (1 if not bad("charges") else .8)
    w = [glow(9 * L)[1] for L in (8, 2)]
    page = [2.3e16 * 3.5e4 * GEV / (.42 * 3.88e11), 1.6e16 * 2.0e3 * GEV / (.62 * 1.54e10)]
    return near(n, .2921, .001) and near(n * BODY, 4.09e27, .005) and all(near(1 / a, b, .03) for a, b in zip(page, w)), "%.4f N: %.2g, %.2g; the page misses by %s, the stream's warmth is %s" % (n, n * BODY, n * CRUMB, two([1 / q for q in page]), two(w))


def out_beats(N, K):
    """beats along K lanes till nothing is left, followed in steps of its weight (own road)"""
    E = np.linspace(0, 1, 20001); m = (E[1:] + E[:-1]) / 2
    E0 = 1.5 * N * L2 / (2 * pi)                                                        # in hbar c/r
    return float((np.diff(E) * E0 / (K * pi / 12 * (1 / (2 * pi))**2 / m)).sum()) * (1 if not bad("leave") else .5)


def place(name, i, N=BODY):
    """a place's numbers, by own road: what n's far clocks read, in joins, in atoms' ticks, and what has to be taken up"""
    x, al, be, mu = PLACES[name]; h = hole(N, ELL[i]); e = mu * al**2 * be
    K = 8 * lines(N, 0)[0] if i == 0 else 5 * 25000
    T = out_beats(N, K) * h["beat"]
    return dict(ns=h["E"] / x, joins=h["E"] / x / (JOINS * e * N / BODY), ticks_us=T * x * e / TAT, ticks_n=T * e / TAT, rest=1 / x - 1, ours_n=T / x, T=T, folds=-log(x))


def k13():
    """the page's numbers at 2.3, 2.1, 5.1, 7.1 by own road: J in n's sky, joins' worth, ticks; and the heat at 2.3"""
    p = {k: [place(k, i) for i in (0, 1)] for k in PLACES}
    want = {"2.1": (4.6e24, 1.8e23, 9e14, 4e13, 5e8, 3e10), "5.1": (5.1e27, 2.0e26, 1e17, 5e15, 4e6, 3e8), "7.1": (1.1e32, 4.5e30, 3e22, 1e21, 14, 1000), "2.3": (5.4e40, 2.2e39, 7e26, 3e25, 7e-4, .05)}
    worst = max(abs(log(a / b)) for k, w in want.items() for a, b in zip([p[k][i][q] for q in ("ns", "joins", "ticks_us") for i in (0, 1)], w))
    hot = [(p["2.3"][i]["ns"] / (4 * pi / 3 * 3.2e4**3) / 7.5657e-16)**.25 for i in (0, 1)]
    return worst < .36 and near(hot[0], 2.7e10, .02) and near(hot[1], 1.2e10, .03), "24 numbers, the worst off by %.2f times (the page has one digit); %s K" % (exp(worst), two(hot))


def k14():
    """1.2: no clock is shared with it, so «E/x», «missing 5,200 E», «one blow», «a trickle» have no content: with the beat chosen s times otherwise they go by s.
    On the spot, no choice needed: 2.8e-14 m, 1.7e15 J, 0.56 MeV, 2,200 times what its electron weighs, so charge isn't shut"""
    Gn, mu = (1e15 if not bad("beat12") else 1e14) * G, 1 / 2000
    r = sqrt(BODY * L2 * HB * Gn / C**3 / pi); E = r * C**4 / (2 * Gn); T = HB * C / (4 * pi * r) / GEV
    free = T / (ME * mu); by = [E * s * sqrt(1e15) / hole(BODY, ELL[0])["E"] for s in (1, 10)]
    ok = near(r, 2.84e-14) and near(E, 1.72e15, .02) and near(r * E, BODY * L2 * HB * C / (2 * pi), 1e-6) and free > 1e3 and near(by[1] / by[0], 10)
    return ok, "%.3g m, %.3g J, %.2g MeV, %.0f times its electron; «missing» %s E with the beat chosen 1; 10" % (r, E, T * 1e3, free, two(by))


def k15():
    """staying together: beats of the leaving on the most and the fewest lines, so slower than c over that; and a hole that only drifts to a plane d off is beside it
    for r/d of the way's time: c(n)'s spot lies 2.4 of its radii off, so drifting alone doesn't do even where x = 1"""
    b = [out_beats(BODY, 8 * lines(BODY, 0)[1]), out_beats(BODY, 8 * lines(BODY, 0)[0]), out_beats(BODY, 5 * lines(BODY, 1)[1]), out_beats(BODY, 5 * 25000)]
    d = [1.7e-17 / hole(BODY, ELL[0])["r"], 4.2e-16 / hole(BODY, ELL[1])["r"]]
    return 4e18 < b[0] < 2e19 and near(d[0], 2.4, .02) and near(d[1], 2.4, .02), "%s beats: under %s m/s; %.2f; %.2f radii" % (two(b, "%.2g"), two([C / q for q in b], "%.1g"), *d)


def k16():
    """how long by our far clocks the leaving lasts for a hole that stands beside n's plane (most telling where x is small): 1/x times, and by n's as at home"""
    p = [place(k, 0) for k in ("2.1", "5.1", "7.1", "2.3")]
    y = [q["ours_n"] / 3.156e7 for q in p]
    return near(p[0]["ours_n"], p[0]["T"] * exp(13), 1e-9) and near(p[0]["T"], .0118, .02) and y[3] > 1e12, "%.2g s beside it; by our far clocks %s years" % (p[0]["T"], two(y, "%.2g"))


def k17():
    """after the last crossing our side may give off 1.5 in 100 of N at the most: that is 1.5 in 100 of the write, in beats: no clock needed"""
    K = 8 * lines(BODY, 0)[0]
    rate = K * pi / 6 / (2 * pi) / L2 * (1 if not bad("after") else 3)                   # bits a beat that the lanes glow at full size
    t = .015 * BODY / rate; w = 12 * BODY * L2 / K
    return near(t / w, .015, 1e-6) and 6e17 * .0001 < t, "%.2g of %.2g beats on the fewest lines" % (t, w)


def bill(g, w, per=1, pairs=True):
    """room over N, and flash and write over E(N), for a README that comes by a stream with g bits out for one in, w times as warm as the hole"""
    B = 1 / per if pairs else 1.0                                                       # bits' worth that comes in, over N
    M = 1 + (g - 1) * B if pairs else 1 + g
    EM = M**(2 / 3)
    return M, 1.01 * EM + w / 3 * B / M * EM * (1 if not bad("bill") else 3)


def k18():
    """QUARKS, kept at one size: electrons and positrons alone do it with pairs, if the hole has 2.83; 2.24 times the README's room (two bits a half:
    1.91; 1.62). Whole states: 8 bits, electrons alone, 8 halves, 23 out: nothing at room 8, nearly all at room 23. All charges: 1.34 E; twice the room 1.87 E"""
    e = [glow(k * 1e6, 1e6) for k in (8, 5)]
    one, twob, none = ([bill(*q, **o) for q in e] for o in ({}, dict(per=2), dict(pairs=False)))
    s = [sum(told(N=8, room=m, carry=1, out=23, seed=q) for q in (1, 2)) / 2 for m in (8, 23)]
    ok = near(bill(1, 1)[1], 1.343, .002) and near(bill(1, 1, pairs=False)[1], 1.868, .004) and near(none[0][0], 3.83, .01) and near(none[1][0], 3.24, .01) and s[0] <= 1 and s[1] >= 6
    return ok, "room %s N for %s E; two bits a half %s N, %s E; no pairs %s N, %s E; small %s of 8" % tuple(two(v) for v in (
        [q[0] for q in one], [q[1] for q in one], [q[0] for q in twob], [q[1] for q in twob], [q[0] for q in none], [q[1] for q in none], s))


def growing(K, per=1):
    """the flash's hole has the README's own size and grows while the README comes in on one lane in K, w times as warm as the hole (bits in w, out K, room
    gained (w^2 - K)/2, each in a lane's bits at the hole's warmth). n tells all if room at the end >= N + K t - halves. By numbers: the least w, the room at
    the end over N, flash and write over E(N)"""
    def short(w):
        tt = 1 / (per * w); return 1 + K * tt - w * tt - (1 + (w * w - K) / 2 * tt * (1 if not bad("grow") else 0))
    w = brentq(short, sqrt(K), 50 * K); tt = 1 / (per * w); end = 1 + (w * w - K) / 2 * tt
    m = np.linspace(1, end, 20001); mid = (m[1:] + m[:-1]) / 2                           # energy in: w^2/(w^2 - K) for each bit of room at T ~ room^(-1/3)
    return w, end, 1.01 + w * w / (w * w - K) * float((2 / 3 * mid**(-1 / 3) * np.diff(m)).sum())


def k19():
    """QUARKS, a better yes: let the hole grow. From the flash's hole of the README's own size, electrons and positrons alone at 4; 3 times the hole's warmth end
    at 2; 5/3 of the room, for 2.2; 1.9 E (w^2 + 2 w = 3 K, by hand); two bits a half: 1.5; 1.33, 1.6; 1.5 E. Whole states: 12 bits, 12 halves, 24 out, room 12 to 24"""
    a, b = [growing(K) for K in (8, 5)], [growing(K, 2) for K in (8, 5)]
    s = sum(told(N=12, room=12, carry=1, out=24, grow=12, seed=q) for q in (1, 2, 3)) / 3; s0 = sum(told(N=12, room=12, carry=1, out=24, seed=q) for q in (1, 2, 3)) / 3
    ok = near(a[0][0], 4, 1e-6) and near(a[1][0], 3, 1e-6) and near(a[0][1], 2, 1e-6) and near(a[1][1], 5 / 3, 1e-6) and near(a[0][2], 2.18, .01) and near(a[1][2], 1.92, .01)
    ok &= near(b[0][1], 1.5, 1e-6) and near(b[1][1], 4 / 3, 1e-6) and s >= 9.5 and s0 <= 1.5
    return ok, "warmth %s, room at the end %s N, %s E; two bits a half %s N, %s E; small %.1f of 12, kept at its size %.1f" % (*(two([q[k] for q in a]) for k in (0, 1, 2)), two([q[1] for q in b]), two([q[2] for q in b]), s, s0)


TESTS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19]
MUTANTS = ["heat", "flash", "fall", "rope", "rows", "one", "stir", "beside", "ledger", "free", "best", "half", "wait", "charges", "leave", "beat12", "after", "bill", "grow"]


def selftest(quiet=False):
    good = True
    for f in TESTS:
        t = time.time()
        try: ok, say = f()
        except Exception as e: ok, say = False, repr(e)
        good &= bool(ok)
        if quiet and not ok: return False
        if not quiet: print("%s %-4s %4.1f s  %s" % (f.__name__, "ok" if ok else "FAIL", time.time() - t, say), flush=True)
    return good


def mutants():
    left = []
    for k in MUTANTS:
        BROKEN.clear(); BROKEN.add(k); hit = not selftest(True); BROKEN.clear()
        print("%-8s %s" % (k, "caught" if hit else "NOT CAUGHT"), flush=True); left += [] if hit else [k]
    print("%d of %d broken copies caught" % (len(MUTANTS) - len(left), len(MUTANTS)))
    return not left


def tables():
    """the numbers of the two tables that are redrawn"""
    for name, N in (("body", BODY), ("crumb", CRUMB)):
        h = [hole(N, l) for l in ELL]; li = [lines(N, i) for i in (0, 1)]
        few = [li[0][0], 25000 if name == "body" else li[1][0]]; few = [np.ceil(q) if q < 1000 else q for q in few]; most = [np.floor(q[1]) for q in li]
        k = lanes(name); print(name, "quanta at the most %.2g; face %.3g; bits by the flash %.2g" % (1.01 * 3 * N * L2 / (4 * pi) / 3.57, 4 * N * L2, 1.01 * N**.75))
        for tag, L in (("most", most), ("fewest", few)):
            g = [glow(k[i] * L[i]) for i in (0, 1)]; w = [12 * N * L2 / (k[i] * L[i] * g[i][1]) for i in (0, 1)]
            o = [1 / (1 / out_beats(N, k[i] * L[i]) + 108.75 / (45 * L2 * N)) for i in (0, 1)]
            print("  %-6s lines %s; write %s beats, %s s; E in %s; out per in %s; leaving %s beats, %s s" % (tag, two(L), two(w, "%.2g"), two([w[i] * h[i]["beat"] for i in (0, 1)], "%.2g"), two([q[1] / 3 for q in g], "%.2f"), two([q[0] for q in g], "%.5g"), two(o, "%.2g"), two([o[i] * h[i]["beat"] for i in (0, 1)], "%.2g")))
    for n in PLACES:
        p = [place(n, i) for i in (0, 1)]
        print(n, "x %.2g; E/x %s J; joins %s; taken up %.2g E; ticks by us %s, beside n's plane %s; by our clocks there %s s" % (PLACES[n][0], two([q["ns"] for q in p], "%.2g"), two([q["joins"] for q in p], "%.1g"), p[0]["rest"], two([q["ticks_us"] for q in p], "%.1g"), two([q["ticks_n"] for q in p], "%.1g"), two([q["ours_n"] for q in p], "%.1g")))
    return True


def words():
    """every old text of the table stands once in its file"""
    ok, n = True, 0
    for q in open(os.path.join(HERE, "..", "CHECK-CHAINRUN-1043.tsv"), encoding="utf8").read().rstrip("\n").split("\n")[1:]:
        f = q.split("\t")
        if f[2] in ("", "-"): continue
        here = os.path.join(HERE, "..", "..", "F", f[1]); p = here if f[1].startswith("CHAINRUN") and os.path.exists(here) else os.path.join(D68, f[1])
        if f[1].startswith("CHAINRUN") and not os.path.exists(here): continue                       # the page is seated mended
        s = open(p, encoding="utf8").read(); k = s.count(f[2]); n += 1
        if k != 1 and " ".join(f[3].replace("\u23ce", " ").split()) in " ".join(s.split()): continue     # carried since
        if k != 1: ok = False; print("row", f[0], f[1], "stands", k, "times:", f[2][:90])
    print(n, "old texts looked up:", "each once" if ok else "NOT so")
    return ok


def lean():
    r = subprocess.run([LEAN, os.path.join(HERE, "CheckChainrun1043.lean")], capture_output=True, text=True, timeout=100)
    print(r.stdout + r.stderr + ("lean: clean" if r.returncode == 0 and "sorry" not in r.stdout else "lean: FAIL"))
    return r.returncode == 0


if __name__ == "__main__":
    f = {"--selftest": selftest, "--mutants": mutants, "--tables": tables, "--words": words, "--lean": lean}.get((sys.argv[1:] or [""])[0])
    if not f: print(__doc__); sys.exit(1)
    sys.exit(0 if f() else 1)
