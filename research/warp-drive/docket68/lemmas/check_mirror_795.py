#!/usr/bin/env python3
"""check_mirror_795.py -- second reader of MIRROR-795.md (item 795).  Page: CHECK-MIRROR-795.md

Own code, own road; nothing of the record's scripts is imported.  The page counts signs with determinants of gamma
matrices.  Here a glove, a circling charge and a pushed charge are carried over, and one rule gives the charge: *a
lawful thing stays lawful* (their plane holds + with one hand and - with the other, as a wall of the heavy field does).
Units: hole's radius c = 1, light speed 1, a clock = 1.  Round empty hole of the bulk: f = 1 - 1/r^2,
r* = r + ln((r-1)/(r+1))/2; v = t + r* of what goes in, u = t - r* of what comes out.
  exact:    q1 to q6, q8, q9, q12 (given a round still hole and mirror laws)
  computed: q7 (hops, by paths of light and corners: upper bounds), q10 (36 grains in a flat box)
  estimate: q11 (a body's motions turned)
  READ:     l5 = c/1.52e9; writes 3.7e25, 2.2e28, 9.3e28 clocks; radii 2.1e-16, 8.5e-18, 2.1e-16 m (record)
  recalled: neighbours in water forget each other's motion e-fold in 0.1 to 1 ps; sound in water 1500 m/s
  assumed:  Einstein's law in the bulk; matter held by the heavy field; every join put in by hand
Closed here: how shares are found or read, coupled sides, how anything is decoded there, light that keeps a face quiet.
Run: python3 check_mirror_795.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

L5 = 1 / 1.52e9
WRITES = ((3.7e25, 2.1e-16), (2.2e28, 8.5e-18), (9.3e28, 2.1e-16))
MUT = None


def mut(k):
    return MUT == k


def rs(r):
    return r + 0.5 * math.log((r - 1) / (r + 1))


# ----------------------------------------------------------------------------------------- carrying things over (q1-q4)
LAT = math.radians(40)
EZ = np.eye(4)[3]


def frame(lat):
    """outward n, sideways a and b, and N, the side of the plane that looks away from the hole's middle"""
    n = np.array([math.cos(lat), 0, 0, math.sin(lat)])
    N = np.array([-math.sin(lat), 0, 0, math.cos(lat)])
    return n, np.eye(4)[1], np.eye(4)[2], N


def eye(n, a, b, N):
    """right (+1) or left (-1) handed, for one who takes the side N of the plane as 'up'"""
    return round(np.sign(np.linalg.det(np.column_stack([n, a, b, N]))))


def carry(order, spot, planes, goes="out"):
    """one way out.  order: 'first' or 'last' part first.  spot: 'same' or 'opposite'.
    planes: 'back' (their wall is ours turned over), 'alike' (their wall turns the same way), 'one' (our own plane)"""
    lat = 0.0 if planes == "one" else LAT
    n, a, b, N = frame(lat)
    if spot == "same":
        S = np.eye(4) if planes == "one" else np.diag([1.0, 1, 1, -1])
    else:
        S = -np.eye(4)
    tau, rho = (1, -1) if order == "first" else (-1, 1)      # does the clock turn; does front-to-back turn over in r
    rho = rho if goes == "out" else -rho
    M = S @ (np.eye(4) + (rho - 1) * np.outer(n, n))
    n2 = S @ n
    bulk_up = EZ - n2 * (EZ @ n2)                                   # the side of their plane that looks up in the bulk
    up = -bulk_up if planes == "back" else bulk_up                    # the side their wall turns to
    glove = eye(M @ n, M @ a, M @ b, up) * eye(n, a, b, N)            # by their own law's eye
    bulk = eye(M @ n, M @ a, M @ b, bulk_up) * eye(n, a, b, N)        # by the bulk's eye: 'up' is up for both
    q = glove if not mut("q1") else tau                               # a lawful thing stays lawful
    side = eye(n2, S @ a, S @ b, up) * eye(n, a, b, N)
    # a charge that circles the line: B along n = -(sense)(charge); the image circles the image way, by the turned clock
    pole = tau * side * q
    # a charge that is pushed outward: the push doesn't mind the clock
    pull = rho * q
    way = -tau * rho                                                  # +1 out, -1 in
    clock = tau
    return dict(out=way > 0, hand=glove, bulk=bulk, charge=q, pole=pole, pull=pull, clock=clock,
                name={(1, 1): "as it was", (1, -1): "CP", (-1, -1): "CPT", (-1, 1): "T"}[(tau, glove)])


WAYS = [(o, s) for o in ("first", "last") for s in ("same", "opposite")]


def q1():
    want = {("first", "same"): ("as it was", 1, 1, -1), ("first", "opposite"): ("CP", -1, -1, -1),
            ("last", "same"): ("CPT", -1, -1, -1), ("last", "opposite"): ("T", 1, 1, -1)}
    got = {w: carry(*w, "back") for w in WAYS}
    ok = all((g["name"], g["hand"], g["charge"], g["pole"]) == want[w] and g["out"] for w, g in got.items())
    return ok, "planes back to back: " + "; ".join("%s part first/%s: %s, hand by the bulk's eye %+d, by their own "
        "%+d, charge %+d, pole %+d, electric pull %+d, own clock %+d" % (
            w[0], w[1], g["name"], g["bulk"], g["hand"], g["charge"], g["pole"], g["pull"], g["clock"])
                                                   for w, g in got.items())


def q2():
    """the other two placements: which spot gives what swaps, the two rules stay"""
    al = {w: carry(*w, "alike")["name"] for w in WAYS}
    one = {w: carry(*w, "one")["name"] for w in WAYS}
    if mut("q2"):
        al = {w: carry(*w, "back")["name"] for w in WAYS}
    want = {("first", "same"): "CP", ("first", "opposite"): "as it was", ("last", "same"): "T",
            ("last", "opposite"): "CPT"}
    return al == want and one == want, "walls that turn the same way: %s; our own plane, both ends: the same: %s" % (
        "; ".join("%s first/%s %s" % (*w, v) for w, v in al.items()), one == want)


def q3():
    """pole turned if and only if out; charge with the hand; in the twelve that come out and the twelve that go in"""
    ok, two = True, {}
    for p in ("back", "alike", "one"):
        for w in WAYS:
            g, h = carry(*w, p), carry(*w, p, "in")
            ok &= g["out"] and not h["out"] and g["pole"] == -1 and h["pole"] == 1
            ok &= g["charge"] == g["hand"] and h["charge"] == h["hand"]
            two.setdefault(p, []).append(g["charge"])
    if mut("q3"):
        two["one"] = [-1] * 4
    even = all(sorted(v) == [-1, -1, 1, 1] for v in two.values())
    pulls = {carry(*w, "back")["pull"] for w in WAYS}
    return ok and even and pulls == {1, -1}, "both rules hold in all 24; each placement lets our kind through two " \
        "ways and the turned kind two ways: %s; the electric pull has no such rule: %s" % (even, sorted(pulls))


def q4():
    """what the rule stands on: a wall and its turned-over twin hold opposite hands of one charge (five dimensions)"""
    s0 = np.eye(2)
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]
    z = np.zeros((2, 2))
    G0 = np.block([[z, s0], [s0, z]]).astype(complex)
    G = [np.block([[z, -k], [k, z]]) for k in s]
    G5 = 1j * np.diag([1, 1, -1, -1]).astype(complex)                 # squares to -1, like the others
    ok = all(np.allclose(A @ B + B @ A, 0) for i, A in enumerate([G0, *G, G5]) for B in [G0, *G, G5][i + 1:])
    out = {}
    for wall in (1, -1):                                              # m = wall * tanh(y): held if -i G5 u = wall u
        p = 1.0                                                       # runs along x3, + of the clock's turning
        A = np.vstack([-1j * G5 - wall * np.eye(4), G0 * p - G[2] * p])
        u = np.linalg.svd(A)[2][-1].conj()
        ok &= np.linalg.norm(A @ u) < 1e-12 and np.linalg.svd(A)[1][-2] > 1e-6
        spin = 1j / 2 * G[0] @ G[1]
        out[wall] = (u.conj() @ spin @ u).real * 2
    if mut("q4"):
        out[-1] = out[1]
    return ok and abs(out[1] + out[-1]) < 1e-9 and abs(abs(out[1]) - 1) < 1e-9, \
        "one charge, light along the plane: spin along the way %+.0f on a wall, %+.0f on its twin" % (out[1], out[-1])


# ------------------------------------------------------------------------------ one place or one moment (q5), wait (q6)
def q5():
    v = np.linspace(0, 40, 9)
    m, A = 50.0, 60.0
    last, first = 2 * m - v, v + A                                    # the label u with which each part comes out
    when = lambda u: (u + v) / 2                                      # where the way in and the way out cross
    high = lambda u: (v - u) / 2
    if mut("q5"):
        last = first
    ok = np.ptp(when(last)) < 1e-12 < np.ptp(high(last)) and np.ptp(high(first)) < 1e-12 < np.ptp(when(first))
    return ok, "last part first: all parts turn at one moment, at heights r* from %.0f to %.0f; first part first: " \
        "all at one height, at moments from %.0f to %.0f" % (
            high(last)[0], high(last)[-1], when(first)[0], when(first)[-1])


def q6():
    rows, ok = [], True
    for W, a in WRITES:
        sec = W * a / 299792458.0
        v = np.linspace(0, 1, 101)
        held = v + 1.0 if not mut("q6") else v                        # in order, held whole: out from W to 2 W
        last = 2.0 - v
        ok &= abs(held.max() - last.max()) < 1e-12 and abs((held - v).mean() - (last - v).mean()) < 1e-9
        ok &= min(held.min(), last.min()) >= 1.0
        rows.append(2 * sec)
    ok &= abs(rows[0] - 52) < 1 and abs(rows[1] / 60 - 21) < 0.5 and abs(rows[2] / 3600 - 36) < 0.5
    return ok, "held whole, both orders end after two writes: %.0f s, %.0f min, %.0f h, and the parts wait one write " \
        "on the mean in both" % (rows[0], rows[1] / 60, rows[2] / 3600)


# ----------------------------------------------------------------------------------- hops at the face, time turned (q7)
def hop(x):
    """v in less u out for a path of light: up to r, round by x at r, down again; best r.  An upper bound."""
    best = min((2 * rs(1 + h) + (1 + h) * x / math.sqrt(1 - 1 / (1 + h) ** 2), h)
               for h in (x * x * 10 ** k for k in np.linspace(-3, 1, 400)))
    return best[0]


def q7():
    m = 100.0                                                     # in till m, out after m, in a hole that stands still
    found = {}
    for left in (0.0, 5.0, 10.0):                                     # the part that goes in this long before m
        v0, x = m - left, math.radians(38)
        while hop(x) > v0 - m - 0.1:
            x /= 1.1
            if x < 1e-6:
                break
        u0 = 2 * m - v0
        v1 = u0 + hop(x) + 0.1                                        # hop, a trifle slower than need be
        u1 = 2 * m - v1                                               # through again, out near where it first went in
        v2 = u1 + hop(x)                                              # hop back to the very spot
        if mut("q7"):
            v2 = v0 + 1
        found[left] = (math.degrees(x), v1 <= m and u1 >= m and v2 < v0)
    near = 2 * math.log(L5) + 2 - 2 * math.log(2)                     # exact close to the face: x^2 = 4 e^-2 e^(v-u)
    ok = all(f[1] for f in found.values()) and hop(1e-3) >= 2 * math.log(1e-3) + 2 - 2 * math.log(2) and \
        abs(near + 41.7) < 0.1
    return ok, "a part that goes in 0, 5, 10 clocks before the middle is home before it went in, by hops of %s " \
        "degrees; hops of one least length undo %.1f clocks" % (", ".join("%.2g" % f[0] for f in found.values()), -near)


# ------------------------------------------------------------------------------ may a part of the world be turned? (q8)
def q8():
    """(a) the image of one half of a shared pair; (b) a still, lossless law keeps the order of like colours; (c) a
    stroke may turn the order round, and then colours change places about the middle one"""
    bell = np.zeros((4, 4))
    bell[np.ix_([0, 3], [0, 3])] = 0.5
    r = bell.reshape(2, 2, 2, 2)
    half = (r.transpose(0, 3, 2, 1) if not mut("q8") else r.transpose(2, 3, 0, 1)).reshape(4, 4)
    whole = np.linalg.eigvalsh(r.transpose(2, 3, 0, 1).reshape(4, 4)).min()
    low = np.linalg.eigvalsh(half).min()
    n = 4096
    t = np.arange(n) * 0.05
    w = 2 * np.pi * np.fft.fftfreq(n, 0.05)
    pulse = lambda c, k: np.exp(-(t - c) ** 2 / 8 + 1j * k * (t - c))
    mid = lambda y: (t * abs(y) ** 2).sum() / (abs(y) ** 2).sum()
    tint = lambda y: (w * abs(np.fft.fft(y)) ** 2).sum() / (abs(np.fft.fft(y)) ** 2).sum()
    rng = np.random.default_rng(2)
    gaps = []
    for _ in range(20):                                               # any delay that hangs on the colour alone
        c = rng.uniform(-4, 4, 4)
        ph = np.exp(-1j * (60 * w / 10 * 2 + sum(ck * np.cos((k + 1) * w / 7) for k, ck in enumerate(c))))
        y1, y2 = (np.fft.ifft(np.fft.fft(pulse(x, 10.0)) * ph) for x in (40.0, 60.0))
        gaps.append(mid(y2) - mid(y1))
    flip = lambda y: np.roll(np.exp(2j * 10.0 * t) * y[::-1], 0)      # keeps sums and lengths: a lawful, linear step
    a, b = pulse(60.0, 9.0), pulse(90.0, 11.5)
    fa, fb = flip(a), flip(b)
    linear = np.allclose(flip(a + 2j * b), fa + 2j * fb) and abs(np.vdot(fa, fb) - np.vdot(a[::-1], b[::-1])) < 1e-6
    ok = abs(low + 0.5) < 1e-12 and whole > -1e-12 and np.ptp(gaps) < 1e-6 and abs(gaps[0] - 20) < 1e-6 and linear \
        and mid(fa) > mid(fb) and abs(tint(fa) - 11) < 1e-3 and abs(tint(fb) - 8.5) < 1e-3
    return ok, "half of a shared pair turned: a chance of %+.2f; the whole pair turned: fine; like colours keep " \
        "their gap under any still law (%.4f); last first by a stroke: colours 9 and 11.5 leave as %.1f and %.1f" % (
            low, gaps[0], tint(fa), tint(fb))


def q9():
    """one grain, as an atom gives it off: sharp front, long tail.  How like is it to its own image?"""
    t = np.linspace(0, 60, 600001)
    dt = t[1] - t[0]
    f = np.exp(-t / 2)
    best = 0
    for lag in np.linspace(0.5, 4, 71):
        g = np.where(t <= lag, np.exp((t - lag) / 2), 0)
        best = max(best, (np.sum(f * g) * dt) ** 2)
    even = np.exp(-(t - 30) ** 2 / 8)
    same = np.sum(even * even[::-1]) / np.sum(even * even)
    if mut("q9"):
        best = 1.0
    return abs(best - 4 / math.e**2) < 2e-3 and abs(same - 1) < 1e-9, \
        "a grain with a sharp front is like its image to %.0f in 100 (4/e^2); one alike fore and aft to %.0f" % (
            100 * best, 100 * same)


# --------------------------------------------------------------------------------- a body with its motions turned (q10)
def run(x, p, steps, box, dt=0.002):
    def force(x):
        d = x[:, None] - x[None]
        d -= box * np.round(d / box)
        r2 = (d**2).sum(-1) + np.eye(len(x))
        i6 = np.where(r2 < 6.25, 1 / r2**3, 0) * (1 - np.eye(len(x)))
        return ((48 * i6**2 - 24 * i6) / r2)[..., None].__mul__(d).sum(1)
    F, trail = force(x), []
    for k in range(steps):
        p = p + dt / 2 * F
        x = x + dt * p
        F = force(x)
        p = p + dt / 2 * F
        if k % 25 == 24:
            trail.append(x)
    return x, p, trail


def q10():
    rng = np.random.default_rng(5)
    box = 7.2
    g = np.arange(6) * box / 6
    x = np.array([(a, b) for a in g for b in g]) + rng.normal(0, 0.03, (36, 2))
    p = rng.normal(0, 1.1, (36, 2))
    x, p, _ = run(x, p - p.mean(0), 1500, box)
    x1, p1, _ = run(x, p, 1500, box)                                  # on by 3 units of time
    xb, _, _ = run(x1, -p1, 1500, box)                                # turned, alone: back to the start
    back = np.abs(xb - x).max()
    _, _, ref = run(x1, -p1, 9000, box)
    lost = []
    for eps in (1e-5, 1e-9):
        d = rng.normal(0, 1, x1.shape)
        _, _, tr = run(x1 + (eps if not mut("q10") else 1e-5) * d / np.linalg.norm(d), -p1, 9000, box)
        sep = [np.abs(a - b).max() for a, b in zip(tr, ref)]
        lost.append(next((i for i, s in enumerate(sep) if s > 0.1), len(sep)) * 0.05)
    rate = math.log(1e4) / max(lost[1] - lost[0], 1e-9)
    return back < 1e-2 and lost[1] > lost[0] + 0.5 and 0.5 < rate < 20, \
        "36 grains turned round run back to %.0e if alone; touched by 1e-5 and 1e-9 they have left that way after " \
        "%.1f and %.1f units: e-fold in %.2f" % (back, *lost, 1 / rate)


def q11():
    touch = 2 * 6.67e-11 * 1.0 * 3e-10 * (1e-12) ** 2 / 2 / 1e-10     # 1 kg at 1 m, for 1 ps, in atoms' widths
    folds = math.log(1 / touch)
    if mut("q11"):
        folds = 1 / touch
    span = [folds * k for k in (0.1, 1.0)]                            # ps
    sound = 0.1 / 1500
    blood = 0.5 * 5.5 * 0.15**2
    return 50 < folds < 120 and span[1] < 200 and blood < 1, \
        "the pull of a kilogram a metre off is %.0e of an atom's width in a ps: %.0f e-folds, forgotten in " \
        "%.0f to %.0f ps; sound from the skin %.0e s; the blood's motion %.2f J" % (touch, folds, *span, sound, blood)


def q12():
    """where a sewing with the clock turned folds: points that are their own partner, (T, X, place on the ball)"""
    dims = {}
    for name, S in (("same spot", np.diag([1.0, 1, 1, -1])), ("opposite", -np.eye(4))):
        J = np.zeros((6, 6))
        J[:2, :2], J[2:, 2:] = -np.eye(2), S
        ev = np.linalg.eigh(J)
        fix = ev[1][:, np.abs(ev[0] - 1) < 1e-9]
        dims[name] = fix.shape[1] - 1                                 # a ball of this many directions; -1: none
        if fix.shape[1]:
            ok_place = np.allclose(fix[:2], 0) and np.allclose(fix[5], 0)
    if mut("q12"):
        dims["opposite"] = 0
    return dims == {"same spot": 2, "opposite": -1} and ok_place, \
        "same spot: folds on the middle circle (a ball of %d directions), half-way between the planes and at the " \
        "still clock's meeting only; opposite spot: nowhere" % dims["same spot"]


CHECKS = [("q%d" % i, globals()["q%d" % i]) for i in range(1, 13)]


def main():
    global MUT
    t0 = time.time()
    mutants = "--mutants" in sys.argv
    good = 0
    for k, fn in CHECKS:
        MUT = k if mutants else None
        ok, txt = fn()
        good += (not ok) if mutants else bool(ok)
        print("%-4s %s" % (k, ("mutant " + ("caught" if not ok else "NOT CAUGHT")) if mutants
                           else ("PASS  " if ok else "FAIL  ") + txt))
    print("%d of %d %s, %.0f s" % (good, len(CHECKS), "mutants caught" if mutants else "checks pass", time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
