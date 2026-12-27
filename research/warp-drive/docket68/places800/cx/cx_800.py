#!/usr/bin/env python3
"""cx_800.py: c(n) and x(n) as receivers, the other side of our plane, a far place of our own (items 800 to 802).

Beside CX-800.md and SHEET-c.tsv, SHEET-x.tsv, SHEET-OTHERSIDE.tsv, SHEET-OWNPLACE.tsv.  Own code; the positions'
numbers come from the record's lemmas/eight_positions.py (imported, not retyped).  Pairs: smallest and largest l.
  exact:    X2 (the pole by each side's own names), X3 (hand of what comes out, four ways), X4 (the sheets of c and x
            compared word for word), X8 (the room across our plane), X9's long hole (flat bulk) and carried end, X11
            (there and back); X9's books, given that no energy crosses a ball round one end but the README's light
  computed: X1 (amounts), X6 (weights unseen), X7 (how far a flash here would be seen), X10, X12, X13
  estimate: X9's fall of the two ends, X10's shut gap
  READ:     a = 8.5e-18, 2.13e-16 m; l; writes 2.2e28, 9.3e28 clocks; colour 1.03/a; lines 0.6 to 1.2 of the plane's
            own scale (CORE-792, CASE-795); planes 2.0 a apart; force on a charge off its plane 4e17, 3e13 N
            (OPEN-COPY-761); a quarter as full, 0.54 as warm (NEIGHBOURS-788); a hole's life 270 s, 3 h (735)
  extract:  hidden weight round the Earth under 4e-9 of it, from 12,300 km out to the Moon (0808.0899, abstract);
            inside it under 4e-4 to 3.8e-3 (hep-ph/0005125, a search's extract)
  recalled: numbers of nature; 3.3e-3 more positrons than electrons from long-lived K mesons; a long thin hole breaks up
            past 7.2 of its radii; the sky allows some 0.3 of one more kind of neutrino
  assumed:  the hole of CORE-792, 4.3, with c = a; Einstein's law in the bulk; one gravity (785); c(n)'s matter is the
            opposite of ours in charge and in hand (691)
Closed here, not used: how anything is read, decoded or sorted at the far end; coupled sides; quiet states at a face.
Run: python3.11 cx_800.py [--selftest | --mutants]
"""
import csv
import itertools
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LEM = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lemmas"))
C, HB, G, MU0 = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.25663706e-6
EV, AU, QM = 1.602176634e-19, 1.495979e11, 4.135667696e-15     # QM: one magnetic charge, h/e, in webers
MP, ME_, RE = 1.67262192e-27, 5.972e24, 6.371e6
A, ELL = (8.5e-18, 2.13e-16), (0.667e-9, 10.607e-6)
WRITE, LIFE = (2.2e28, 9.3e28), (270.0, 10800.0)
KEYS = "differs carried before lines light not_theirs chance must_be flip names body rest place stay bar story".split()
VERD = {"by itself", "needs a change", "barred", "no difference", "not known"}
LAB = {"exact", "computed", "estimate", "READ", "deduced", "assumed"}
SAME = [k for k in KEYS if k not in ("before", "place", "bar")]            # c and x: one account, word for word
MUT = None


def mu(k):
    return MUT == k


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def hole(i):
    """E (J), S (nats), T (J), a clock (s), one grain (J) of a round hole of the bulk with radius A[i]; G5 = G l"""
    a, g5 = A[i], G * ELL[i]
    return (3 * math.pi * C**4 * a * a / (8 * g5), math.pi**2 * a**3 * C**3 / (2 * g5 * HB),
            HB * C / (2 * math.pi * a), a / C, 1.03 * HB * C / a)


def lines(i):
    """the count of lines, least and most: 0.6 and 1.2 times the field whose energy is half the plane's own push"""
    push = 3 * C**4 / (8 * math.pi * G * ELL[i] ** 2)
    n = math.sqrt(MU0 * push) * 4 * math.pi * A[i] ** 2 / QM
    return 0.6 * n, n, 1.2 * n


def sheet(name):
    with open(os.path.join(HERE, "SHEET-%s.tsv" % name), encoding="utf-8", newline="") as f:
        return list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


# ------------------------------------------------------------------------------------------------------------------
def x1():
    ok, r = True, []
    for i in (0, 1):
        E, S, T, clock, grain = hole(i)
        h = 1e-5                                             # first law, by the size: dE = T dS
        dE, dS = E * ((1 + h) ** 2 - (1 - h) ** 2), S * ((1 + h) ** 3 - (1 - h) ** (3 if not mu("X1") else 2))
        ok &= near(dE, T * dS, 1e-6)
        t = WRITE[i] * clock
        P = E / t
        r.append((E, E / C**2, S / math.log(2), t, P, grain / EV / 1e9, E / grain,
                  math.sqrt(P / (4 * math.pi * 1361)) / 1e3, 2 * A[i], *lines(i)[::2], G * E / C**2,
                  math.sqrt(86400 / LIFE[i] + 1), S / math.log(10), E / (70 * C * C)))
    names = ("E J|kg|bits|release s|watts|grain GeV|grains|sunlight at km|dark spot m|lines from|to|pull at 1 m|weight "
             "the day before, E|odds 10^-|E over a body's rest energy").split("|")
    return ok, "; ".join("%s %.3g, %.3g" % (n, r[0][k], r[1][k]) for k, n in enumerate(names))


def reading(ch, hand, far):
    """what an onlooker calls the mouth: +1 lines come out, -1 lines go in.  The law between a charge and the lines is
    force_i = q F_ij v_j, with no hand in it.  F is the same on both planes (one bundle, straight across).  A plane
    joined on by the tube is ours turned over: 'hand' is told by the plane's own face, so in shared axes it is turned"""
    rng = np.random.default_rng(5)
    det = hand * (-1 if far and not mu("X2") else 1)
    M = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    M *= np.sign(np.linalg.det(M)) * det                      # their axes, right-handed to them
    flux = 0.0
    pts = rng.normal(size=(400, 3))
    for x in pts / np.linalg.norm(pts, axis=1)[:, None]:
        B = -x                                                # our side: lines go in
        F = np.array([[0, B[2], -B[1]], [-B[2], 0, B[0]], [B[1], -B[0], 0]])      # q F v = q v x B
        Fp = M @ (ch * F) @ M.T                               # they call their own nucleus +1
        Bp = np.array([Fp[1, 2], Fp[2, 0], Fp[0, 1]])
        flux += Bp @ (M @ x) / len(pts)
    return int(round(flux))


def x2():
    us = reading(1, 1, False)
    t = {k: reading(k[0], k[1], True) for k in itertools.product((1, -1), repeat=2)}
    ok = us == -1 and t[1, 1] == 1 and t[-1, -1] == 1 and t[-1, 1] == -1 and t[1, -1] == -1
    # the way back: the sender must read what we read when we sent.  Lines as they were, or turned?
    turned = {k: (-t[k] == us) for k in t}                    # with lines turned they'd read -t
    ok &= turned[-1, -1] and turned[1, 1] and not turned[-1, 1]
    return ok, ("we read %+d; they, by their own names: plain plane %+d; charge and hand turned %+d; charge alone %+d;"
                " hand alone %+d; for the way back to be told alike the lines must be turned: %s, %s; for charge alone: "
                "%s" % (us, t[1, 1], t[-1, -1], t[-1, 1], t[1, -1], turned[1, 1], turned[-1, -1], turned[-1, 1]))


def x3():
    """a lopsided shape on a beam of light: what the four ways out make of it, by the plane's own face"""
    n = np.array([0.0, 0.0, 1.0])
    T = np.array([[0.02, 0, 0], [0, 0.03, 0], [0, 0, 0.01], [0, 0, 0]]) + 5 * n     # goes in along -n
    hand = lambda P: np.sign(np.linalg.det(P[:3] - P[3]))
    def out(P, order, opposite):
        r = np.linalg.norm(P, axis=1)
        dirs = P / r[:, None] * (-1 if opposite else 1)
        rr = (10.0 - r) if order else r                       # in order: the part that was nearest is now farthest
        return dirs * rr[:, None]
    res = {}
    for order, opp in itertools.product((True, False), repeat=2):
        shared = hand(out(T, order, opp)) * hand(T)
        res[order, opp] = int(-shared if not mu("X3") else shared)         # another plane is ours turned over
    ok = res == {(True, False): 1, (True, True): -1, (False, False): -1, (False, True): 1}
    one = {k: -v for k, v in res.items()}                     # one plane, both ends: nothing is turned over
    fits_c = [k for k, v in res.items() if v == -1]
    ok &= fits_c == [(True, True), (False, False)] and [k for k, v in one.items() if v == 1] == fits_c
    return ok, ("hand by the plane's own face (in order or not, opposite spot or not): %s; two ways of four turn it, as "
                "matter of the other sign wants, there and back alike; for a far place on our own plane the same two "
                "ways keep it" % res)


def x4():
    c, x = ({r[1]: r for r in sheet(n)[1:]} for n in ("c", "x"))
    same = [k for k in KEYS if c[k][2] == x[k][2]]
    if mu("X4"):
        same = same[1:]
    wrong = [k for k in SAME if c[k][3:7] != x[k][3:7]]
    return same == SAME and not wrong, ("%d of 16 answers of c(n) and x(n) are the same to the letter, numbers and "
                                        "verdicts too; the others: %s" % (len(same), [k for k in KEYS if k not in same]))


def x5():
    bad = []
    for n in ("c", "x", "OTHERSIDE", "OWNPLACE"):
        rows = sheet(n)
        if len(rows) != 17 or rows[0][:3] != ["line", "key", "answer"]:
            bad.append((n, "shape"))
        for j, r in enumerate(rows[1:]):
            words = len(r[2].split())
            top = 40 if r[1] == "story" else 25 if not mu("X5") else 9
            good = len(r) == 8 and r[0] == str(j + 1) and r[1] == KEYS[j] and r[5] in VERD and r[6] in LAB
            if not good or words > top:
                bad.append((n, r[1], words))
    return not bad, "four sheets, 16 lines each, 25 words at most (story 40), verdicts and labels from the list %s" % (
        bad or "")


def x6():
    """what each side feels of the other: one gravity.  Hidden: past 12,300 km under 4e-9, inside under 3.8e-3"""
    g = G * ME_ / RE**2
    around, inside = 4e-9 * ME_, 3.8e-3 * ME_
    felt = inside * G / RE**2 if not mu("X6") else g
    ball = (3 * around / (4 * math.pi * 3000)) ** (1 / 3)
    ok = near(g, 9.82, 0.01) and felt < 0.04 and 1.1e4 < ball < 1.4e4
    return ok, ("they feel our Earth with %.2f m/s^2; of theirs at most %.1e kg may lie round our Earth (a rock of %.0f "
                "km), and %.1e kg, %.2f Moons, inside it, %.3f m/s^2 on our ground" % (
                    g, around, ball / 1e3, inside, inside / 7.35e22, felt))


def x7():
    r = []
    for i in (0, 1):
        E, _, _, clock, grain = hole(i)
        n = E / grain
        r.append((math.sqrt(n / (4 * math.pi * 10)) / AU, WRITE[i] * clock / 3600))
    if mu("X7"):
        r[0] = (r[0][0] * 10, r[0][1])
    ok = all(33 < x[0] < 42 for x in r)
    return ok, ("a flash here gives ten grains on a square metre out to %.0f, %.0f Sun distances, for %.2f, %.0f hours"
                % (r[0][0], r[1][0], r[0][1], r[1][1]))


def x8():
    """the room across our plane.  Waves in the depth y: -u'' + V(y) u, V even, with a well at our plane (y = 0)"""
    n, Y = 801, 30.0
    y = np.linspace(-Y, Y, n)
    h = y[1] - y[0]
    k = 1.0
    V = 15 / 4 * k * k / (1 + k * abs(y)) ** 2
    V[n // 2] -= 3 * k / h
    if mu("X8"):
        V += 0.3 * (y > 0)
    w, U = np.linalg.eigh(np.diag(2 / h**2 + V) - np.diag(np.ones(n - 1) / h**2, 1) - np.diag(np.ones(n - 1) / h**2, -1))
    par = np.sign([np.dot(U[:, j], U[::-1, j]) for j in range(40)])
    pure = max(1 - abs(np.dot(U[:, j], U[::-1, j])) for j in range(40))
    odd = [j for j in range(40) if par[j] < 0]
    atplane = max(abs(U[n // 2, j]) for j in odd)
    sides = max(abs((U[y > 0, j] ** 2).sum() - (U[y < 0, j] ** 2).sum()) for j in range(40))
    # the half turn through the middle (x, y) -> (-x, -y) lays our plane y = 0 on itself: in and out 2 a apart
    p = np.array([0.6, 0, 0.8, 0.0])
    ok = pure < 1e-9 and atplane < 1e-9 and sides < 1e-9 and (-p)[3] == 0 and near(np.linalg.norm(2 * p), 2, 1e-12)
    return ok, ("every wave is even or odd; the lowest is even, held at our plane; the odd ones, all that is the other "
                "side's own, are %.0e at our plane; each wave has as much on one side as on the other to %.0e; the half "
                "turn brings our plane onto itself, out %.1e, %.1e m from in" % (atplane, sides, 2 * A[0], 2 * A[1]))


def x9():
    """both ends on our plane, d apart, the object in the bulk"""
    d = 1.0
    r = []
    for i in (0, 1):
        E = hole(i)[0]
        g5 = G * ELL[i]
        long = C**4 * A[i] * d / (2 * g5) / E                  # one long thin hole that reaches both places (flat bulk)
        m, q = E / C**2 / 2, lines(i)[1] * QM / MU0            # half way: each end E/2, poles q and -q
        F = G * m * m + MU0 * q * q / (4 * math.pi)            # times d^2
        fall = math.pi / (2 * math.sqrt(2)) * math.sqrt(d**3 / (2 * F / m))
        t = WRITE[i] * hole(i)[3]
        r.append((long, 4 * d / (3 * math.pi * A[i]), long * E / C**2, fall, (t / fall) ** (2 / 3), 4 * E))
    # books: a ball round each end with nothing crossing it but the README's light on our plane
    books = []
    for x in (0.0, 0.5, 1.0):
        light_in, light_out = 1 - x, x
        round_p1, round_pn = 1.0, 1.0                        # weight in a ball can't change (no weight begins or ends)
        books.append((round_p1 - light_in, round_pn - light_out * (1 if not mu("X9") else 0)))
    v = np.linspace(0.001, 0.999999, 2000)
    lag = ((1 - np.sqrt(1 - v * v)) / v).max()              # an end carried off at v and left: its clock's lag over d/c
    ok = all(near(x[0], x[1], 1e-12) for x in r) and books == [(0, 1), (0.5, 0.5), (1, 0)] and lag < 1
    return ok, ("one long hole over 1 m weighs %.0e, %.0e E (%.0e, %.0e kg); the ends weigh (here, there) %s E; "
                "loose they fall together in %.0f, %.0f s from 1 m, before the README is over if nearer than %.2f, "
                "%.1f m; an end "
                "carried off once lags by %.3f of d/c at most: no loop; the bill with one clock %.1e, %.1e J" % (
                   r[0][0], r[1][0], r[0][2], r[1][2], books, r[0][3], r[1][3], r[0][4], r[1][4], lag, r[0][5], r[1][5]))


def x10():
    body = 2 * 70 * C**2 * (1 if not mu("X10") else 0.1)
    shut = [F * (2.0 * a) ** 2 / (2 * HB * C) for F, a in zip((4e17, 3e13), A)]
    atom = 2 * 12 * MP * C**2 / EV / 1e9
    r = [body / hole(i)[0] for i in (0, 1)]
    ok = near(r[0], 0.81, 0.02) and near(r[1], 20.6, 0.03) and min(shut) > 1e7
    return ok, ("the copy meeting the sender: %.2e J, %.2f, %.0f E; one carbon atom gone over and met: %.1f GeV; "
                "matter of the two planes, 2 a apart, meets with odds e^-%.1e, e^-%.1e" % (body, *r, atom, *shut))


def x11():
    """there and back, the second time with the lines turned: poles left on each plane, and the README's energy"""
    here, there, eh, et = 0, 0, 0.0, 0.0
    for way, sign in ((1, 1), (-1, -1 if not mu("X11") else 1)):
        here, there = here - sign, there + sign                # lines go in here, out there; the count stays behind
        eh, et = eh - way, et + way
    return (here, there, eh, et) == (0, 0, 0.0, 0.0), "poles left here and there %d, %d lines; energy %.0f, %.0f E" % (
        here, there, eh, et)


def x12():
    kinds = 3.045 + 8 / 7 * (11 / 4) ** (4 / 3)
    x = 1.0 if not mu("X12") else 0.3
    full, allowed = kinds * x**4, (0.3 / kinds) ** 0.25
    return full > 7 and 0.4 < allowed < 0.5, ("a neighbour as warm as we are counts as %.1f more kinds of neutrino; for "
                                              "0.3 it may be %.2f as warm (READ in the record: 0.54)" % (full, allowed))


def x13():
    sys.path.insert(0, LEM)
    import eight_positions as ep
    x, c, d = ep.EIGHT["x"], ep.EIGHT["c"], ep.EIGHT["d"]
    share, _ = ep.share()
    stretch = c[1] - c[0] == x[1] - x[0] and c[2:] == x[2:]
    name = lambda z_shared, own: z_shared * own                # an element's number counted by one's own nucleus
    alike = all(name(-z, -1) == name(z, 1) for z in range(1, 121)) if not mu("X13") else False
    ok = stretch and alike and near(share["c"], 2.49, 0.01) and d[4] == -1
    return ok, ("c(n) is %s beside x(n) %s: the stretch alone; by one's own nucleus all 120 names are alike; by one "
                "shared count they are as far apart as %.2f bits an atom" % (c, x, share["c"]))


def x14():
    with open(os.path.join(HERE, "CX-800.md"), encoding="utf-8") as f:
        L = f.read().rstrip("\n").split("\n")
    long = [i + 1 for i, s in enumerate(L) if len(s) > (120 if not mu("X14") else 60)]
    tail = [i for i, s in enumerate(L) if s.startswith("**For M, in plain words.**")]
    ok = len(L) <= 90 and not long and len(tail) == 1 and len(L) - tail[0] <= 6
    return ok, "%d lines; too long: %s; the last part: %d" % (len(L), long, len(L) - (tail or [0])[0])


CHECKS = [x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14]


def main():
    global MUT
    t0 = time.time()
    if "--mutants" in sys.argv:
        missed = 0
        for f in CHECKS:
            MUT = f.__name__.upper()
            caught = not f()[0]
            missed += not caught
            print("%-4s mutant %s" % (MUT, "caught" if caught else "MISSED"))
        print("%d of %d mutants caught, %.0f s" % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
        return 1 if missed else 0
    bad = 0
    for f in CHECKS:
        ok, text = f()
        bad += not ok
        print("%-4s%s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("%d of %d checks pass, %.0f s" % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
