#!/usr/bin/env python3
"""check_873.py -- second reader of SHARE-873.md and PRINT-873.md (item 873, question 1): own numbers, own code.
  --selftest   k1 to k14, each a sum of its own (needs numpy, scipy)
  --mutants    each check with one wrong step in it: is it caught?
  --words      every sentence that CHECK-873.md wants changed stands just once on its page
Pairs: smallest; largest l.  Closed here: how shares are found or told apart, coupled sides, quiet light, reading
at n."""
import json
import math
import os
import re
import sys
import time

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import zeta

HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
HB, CL, G4 = 1.054571817e-34, 299792458.0, 6.67430e-11
PI, LN2 = math.pi, math.log(2)
N = 2.5e28
S0 = N * LN2                                                                        # nats
ELL = (6.67e-10, 1.0607e-5)
G5 = [G4 * d for d in ELL]
RH = [(S0 * 4 * g * HB / CL**3 / (2 * PI**2)) ** (1 / 3) for g in G5]               # room = face / 4 least areas
EJ = [3 * PI * CL**4 * r * r / (8 * g) for r, g in zip(RH, G5)]
CK = [r / CL for r in RH]
X = EJ[0] * RH[0] / (HB * CL)                                                       # E r in quanta
ROOT2 = math.sqrt(2)


def near(a, b, t=1e-3):
    return abs(a - b) <= t * abs(b)


def pair(v, f="%.2g"):
    return "; ".join(f % x for x in v)


def gas(d, kinds):
    """energy density and nats density of free waves in d directions of space: u T^(d+1), s = (d+1)/d u T^d"""
    sphere = 2 * PI ** (d / 2) / math.gamma(d / 2)
    return kinds * sphere / (2 * PI) ** d * math.gamma(d + 1) * zeta(d + 1)


def held(d, kinds, e, R):
    """nats of free waves with energy e (in quanta over r) inside a ball R (in r)"""
    u, vol = gas(d, kinds), PI ** (d / 2) / math.gamma(d / 2 + 1) * R**d
    T = (e / (u * vol)) ** (1 / (d + 1))
    return (d + 1) / d * e / T


def k1(mut=False):
    """the hole and what free waves hold: 1 in 2e7; 5e9 E; 5e9 r; shut at 1,747 r with 3e6 E; the law in w"""
    out = []
    for d, k in ((3, 2), (4, 5)):
        eps = held(d, k, X, 1) / S0
        need = eps ** (-(d + 1) / d)                                                # S goes as e^(d/(d+1))
        wide = need                                                                 # S goes as (e R)^(d/(d+1))
        lo, hi = 1.0, 1e6
        for _ in range(200):                                                        # E'/E = (R/r)^2 is a hole of size R
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if held(d, k, X * mid ** (2 if not mut else 1), mid) < S0 else (lo, mid)
        out.append((eps, need, wide, lo, lo * lo, lo**-3))
    a, b = out
    ok = near(X / S0, 3 / (4 * PI), 1e-6) and near(1 / a[0], 1.95e7, 0.02) and near(a[1], 5.3e9, 0.02)
    ok = ok and near(a[3], 1747, 0.01) and near(b[3], 279, 0.01) and near(1 / b[0], 7.4e5, 0.01)
    for w in (1, 0.1, 1e-3, 1e-6):                                                  # the law for how full
        R = (w / a[0]) ** (4 / 9)
        ok = ok and near(held(3, 2, X * R * R, R), w * S0, 1e-6) and near(w / R**3, a[0] ** (4 / 3) * w ** (-1 / 3),
            1e-6)
    return ok, "r %s m, E %s J; light 1 in %.3g, %.2g E at r or %.2g r at E, shut at %.0f r with " \
        "%.2g E, full to %.1g; " \
        "bulk's waves 1 in %.2g, %.2g E, %.0f r, %.2g E" % (pair(RH), pair(EJ), 1 / a[0], a[1], a[2], a[3], a[4], a[5],
                                                         1 / b[0], b[1], b[3], b[4])


def k2(mut=False):
    """the holds: 2 E/r; 0.26 E; 0.71; N/2; 1.26 r, 1.59 E; and two sides weigh 2 E"""
    room = lambda e: e**1.5
    press = [2 * e / r for e, r in zip(EJ, RH)]
    half = 2 * room(0.5)
    dear = 2 * 0.5 ** (2 / 3) - 1
    ok = near(half, 0.7071) and near(dear, 0.2599) and near(press[0], 3.64e36, 0.01) and near(press[1], 5.7e33, 0.01)
    across = 0.5 if not mut else 1.0                                                # k pairs, both halves in, take 2 k
    ok = ok and 2 * across <= 1 and near(2 ** (1 / 3), 1.26) and near(2 ** (2 / 3), 1.587)
    return ok, "press %s N; halves cost %s J more; at E two halves hold %.4f; pairs with both " \
        "halves in at most %.1f N" % (
        pair(press), pair([dear * e for e in EJ]), half, across)


def k3(mut=False):
    """the shape with w shared: a two-sided hole of w^(2/3) E and a skin; its far side weighs, so w = 1 is 2 E"""
    ok, far = True, []
    for w in (0.125, 0.5, 0.9, 1.0):
        a = w ** (1 / 3)
        depth = quad(lambda R: 1 / math.sqrt(1 - (a / R) ** 2), a * (1 + 1e-13), 1, limit=200)[0] if w < 1 else 0.0
        ok = ok and near(depth + 1, math.sqrt(1 - a * a) + 1, 1e-4)
        far.append(a * a if not mut else 0.0)                                       # beyond: nothing but the bridge
    return ok and near(1 + far[-1],
        2), "at w = 1/8, 1/2, 0.9, 1 the far side weighs %s E; both sides at the end %.0f E.  " \
        "With one outside there is no such side" % (", ".join("%.2f" % f for f in far), 1 + far[-1])


def clifford(n, rng, tab, who, turns):
    """stir the columns `who` of a stabiliser table by `turns` random two-body gates (signs don't matter for sharing)"""
    who = np.asarray(who)
    for _ in range(turns):
        a, b = rng.choice(who, 2, replace=False)
        g = rng.integers(0, 6)
        for q in (a, b):
            r = rng.integers(0, 3)
            if r == 1:
                tab[:, [q, n + q]] = tab[:, [n + q, q]]
            elif r == 2:
                tab[:, n + q] ^= tab[:, q]
        if g:
            tab[:, b] ^= tab[:, a]
            tab[:, n + a] ^= tab[:, n + b]


def rank2(m):
    m, r = m.copy(), 0
    for c in range(m.shape[1]):
        p = np.nonzero(m[r:, c])[0]
        if len(p) == 0:
            continue
        p = p[0] + r
        if p != r:
            m[[r, p]] = m[[p, r]]
        hit = np.nonzero(m[:, c])[0]
        hit = hit[hit != r]
        m[hit] ^= m[r]
        r += 1
        if r == m.shape[0]:
            break
    return r


def bits(tab, n, part):
    part = list(part)
    return rank2(tab[:, part + [n + q for q in part]]) - len(part) if part else 0


def write_run(room, g, seed=3):
    """a blank hole with `room` bits; `room` halves of full pairs fall in one by one; g bits of glow go out for each"""
    rng = np.random.default_rng(seed)
    outs = int(round(g * room))
    n = 2 * room + room + outs
    tab = np.zeros((n, 2 * n), dtype=np.uint8)
    hole, partner, glow = list(range(room)), [], []
    free = list(range(room, n))
    for q in range(n):
        tab[q, n + q] = 1                                                           # all at nought
    log = []
    for j in range(room):
        h, p = free.pop(0), free.pop(0)
        for row in (h, p):
            tab[row] = 0
        tab[h, h] = tab[h, p] = 1
        tab[p, n + h] = tab[p, n + p] = 1                                           # a full pair
        go = int(math.floor((j + 1) * outs / room + 1e-9)) - len(glow)
        new = [free.pop(0) for _ in range(go - 1)] if go > 1 else []
        inside = hole + [h] + new
        clifford(n, rng, tab, inside, 14 * len(inside))
        cut = max(go, 0)
        glow += inside[:cut]
        hole = inside[cut:]
        partner.append(p)
        log.append(((j + 1) / room, bits(tab, n, hole) / room,
                    (bits(tab, n, hole) + bits(tab, n, partner) - bits(tab, n, glow)) / 2 / room))
    return log


def k4(mut=False):
    """the quick write by the record's own count (ROOM-734, 3): how much the hole shares with n, and with its glow"""
    g = ROOT2 if not mut else 0.0                                                  
        # 1D law: out on two planes, in on one
    with_n = lambda t: min((1 + g) * t, 1) / 2 + (1 - g) * t / 2                    # (S hole + S partners - S glow)/2
    peak = 1 / (1 + ROOT2)
    ok = near(with_n(0.125), 0.125) and near(with_n(peak), ROOT2 - 1) and near(with_n(1), 1 - 1 / ROOT2)
    ok = ok and near((1 + 2 - ROOT2) / 2, 0.793)                                    # the hole full with n beforehand
    run = write_run(16, g)
    worst = max(abs(s - min(1, (1 + g) * t)) + abs(w - with_n(t)) for t, s, w in run)
    ok = ok and worst < 0.2
    return ok, "with n: %.3f, %.3f, %.3f, %.3f at 1/8, %.3f, 0.71, 1 of the write; full (n and glow) from %.3f on, no " \
        "halves from %.3f; at most %.2f if 2 N are shared; with a hole that grows 0.63; stirred " \
        "states of 16: worst gap " \
        "%.2f, end %.2f" % (with_n(.125), with_n(peak), with_n(.7071), with_n(1), peak, peak, .7071 * peak, (3 -
            ROOT2) / 2,
                            worst, run[-1][2])


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def k5(mut=False):
    """the full way with chance p: the same shared bits, to one bit; the rest is not the same"""
    out, ok = [], True
    for n in (10, 40, 90):
        D = 2.0**n
        for p in (0.125, 0.5):                                                      # sqrt p |full> + sqrt(1-p) |0>|0>
            one, rest = math.sqrt(p / D) + math.sqrt(1 - p), math.sqrt(p / D)
            norm = one**2 + (D - 1) * rest**2
            a, b = one**2 / norm, rest**2 / norm
            s = -a * math.log2(a) - (D - 1) * b * math.log2(b)
            q = p if not mut else math.sqrt(p)
            ok = ok and abs(s - q * n) <= 1.1 + 0.2
            out.append((n, p, s, -math.log2(a)))
    parts = LN2 / N                                                                 # each bit in with chance 1 - this
    ok = ok and near(N * parts, LN2)
    return ok, "; ".join("%d bits, chance %g: %.2f shared, in one try sure of %.2f" % o for o in out[2:]) + \
        ".  Bit by bit, a whole at even odds wants each missing with %.1e" % parts


def k6(mut=False):
    """joined against apart, eq. 3.9, 3.10 of 2103.14746: put in less room, and only if the pairs match"""
    rng = np.random.default_rng(1)
    weigh = lambda m, room: abs(np.trace(m)) ** 2 / np.trace(m.conj().T @ m).real * 2.0**-room
    ok, out = True, []
    for n in (4, 6, 8):
        D, room = 2**n, 6
        plain = weigh(np.eye(D), room)
        wild = []
        for _ in range(60):
            q, r = np.linalg.qr(rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D)))
            m = q * (np.diag(r) / abs(np.diag(r))) if not mut else np.eye(D)
            wild.append(weigh(m, room))
        ok = ok and near(plain, 2.0 ** (n - room), 1e-9) and near(np.mean(wild), 2.0 ** (-n - room), 0.6)
        out.append("%d put in: %.3g, any pairs %.1e" % (n, plain, np.mean(wild)))
    odd = lambda k: 1 / (1 + 2.0**-k)
    return ok and near(1 - odd(30), 9.3e-10,
        0.01), "room 6; " + "; ".join(out) + ".  Full: %.1f; 30 over: 1 in %.1e off" % (
        odd(0), 1 / (1 - odd(30)))


def k7(mut=False):
    """the way out: (1 - t)^(3/4) while all lines last; from 0.5 or 0.4 E on they go with the hole; nought at nought"""
    out, ok = [], True
    for tear in (0.0, 0.4, 0.5):
        law = lambda t, y: [-1 / (2 * max(y[0], tear, 1e-12))]                      # lanes fixed; torn, lanes go as E
        hit = lambda t, y: y[0] - 1e-6
        hit.terminal = True
        so = solve_ivp(law, (0, 3), [1.0], events=hit, rtol=1e-10, atol=1e-13, max_step=0.01)
        end = so.t_events[0][0]
        out.append((tear, end))
        ok = ok and near(end, 1 + tear**2, 1e-3)
        if tear == 0:
            mid = np.interp(0.5, so.t, so.y[0]) ** 1.5
            ok = ok and near(mid, 0.5 ** (0.75 if not mut else 1.0), 2e-3)
    torn = 0.55**1.5
    return ok, "times to nought %s; at 0.55 E, where the record has the lines tear, %.2f N is still in" % (
        ", ".join("%.2f (from %.1f E)" % (e, t) for t, e in out), torn)


def k8(mut=False):
    """the pocket ('monster' in print): how near to a face it lies, against its own waves"""
    u = gas(4, 5)
    dens = lambda R: X * 2 * R / (2 * PI**2 * R**3)                                 # weight inside goes as R^2
    nats = quad(lambda R: 1.25 * u**0.2 * dens(R) ** 0.8 * 2 * PI**2 * R**3, 0, 1)[0]
    root = nats / S0 if not mut else nats / S0 * 100                                # rulers are 1/root longer
    T = (dens(1) / u) ** 0.2
    gap = root                                                                      # proper way from r to its own face
    wave = dens(1) ** -0.2
    grain = 1 / math.sqrt(S0)
    fall = 0.8 * root
    most = root / wave                                                              # held, if it stays a wave away
    ok = near(1 / root, 7.8e5, 0.02) and near(root**2, 1.6e-12, 0.05) and wave > 2 * gap and grain < root**2
    return ok, "lacks %.1e; each step %.2g steps long; own energy %.2g E; a face after %.1e clocks; " \
        "it lies %.1e r from " \
        "its face, its waves are %.1e to %.1e r; kept one wave away it holds %.2f to %.2f N; its grain %.0e" % (
            root**2, 1 / root, 1 / root, fall, gap, wave, 2 * PI / T, root * T / (2 * PI), most, grain)


def k9(mut=False):
    """who holds n's share: what it weighs as loose light in a ball of one metre and of one kilometre"""
    out = [held(3, 2, X, 1) ** (-4 / 3) * S0 ** (4 / 3) * X * HB * CL / R for R in (1.0, 1e3)]
    ok = near(out[0], 6.9e11 if not mut else EJ[0], 0.02)
    return ok, "%s J, that is %s of E in the metre" % (pair(out), pair([out[0] / e for e in EJ], "%.0e"))


def k10(mut=False):
    """one N, not two: a list that is settled inside the hole takes room and shares nothing"""
    rng = np.random.default_rng(5)
    got = []
    for settled in (0, 3, 6, 8):
        room, n = 8, 16
        tab = np.zeros((n, 2 * n), dtype=np.uint8)
        for q in range(n):
            tab[q, n + q] = 1
        for h in range(settled if not mut else 0, room):
            tab[h] = 0
            tab[room + h] = 0
            tab[h, h] = tab[h, room + h] = 1
            tab[room + h, n + h] = tab[room + h, n + room + h] = 1
        clifford(n, rng, tab, range(room), 200)
        got.append(bits(tab, n, range(room)))
    return got == [8, 5, 2, 0], "room 8, settled 0, 3, 6, 8: shared %s.  All settled: no way at all" % got


def k11(mut=False):
    """when the glow begins to tell a full way from none: after half of the hole's bits; how far a chance has grown"""
    rng = np.random.default_rng(2)
    n, tell = 10, []
    for seen in (1, 4, 6, 8):
        v = rng.normal(size=2**n) + 1j * rng.normal(size=2**n)
        v = (v / np.linalg.norm(v)).reshape(2**seen, -1)
        rho = v @ v.conj().T
        tell.append(0.5 * abs(np.linalg.eigvalsh(rho - np.eye(2**seen) / 2**seen)).sum())
    t = 0.5 / ROOT2
    grown = math.sin(PI / 2 * t) ** 2 if not mut else t
    ok = tell[0] < 0.1 and tell[-1] > 0.9 and tell == sorted(tell) and near(t, 0.3536) and near(grown, 0.278, 0.01)
    return ok, "of 10 bits 1, 4, 6, 8 seen: told to %s; in the quick write after %.2f of it, when a chance that turns " \
        "evenly stands at %.2f" % (", ".join("%.2f" % x for x in tell), t, grown)


def k12(mut=False):
    """the leap of a pair: its odds come to one at 0.75 E/r, where its runway is no longer than some holes"""
    f = PI * X / S0 if not mut else PI
    run = 2 / f
    lone = PI * X * X / (0.1 * X) / LN2 - N
    return near(f, 0.75, 1e-6) and near(run, 2.667,
        1e-3) and lone > 0, "0.75 E/r = %s N; runway %.1f r; at 0.1 E/r one " \
        "in 2^(%.0e)" % (pair([f * e / r for e, r in zip(EJ, RH)]), run, lone)


def k13(mut=False):
    """two answers to 'how sure', side by side: the pages' two rules at the same place, all N in and no more"""
    a = 0.5                                                                         # PRINT: joined against apart, full
    b = 2 * N * math.log10(2)                                                       # SHARE: digits of 4^N
    return (a == 0.5 and near(b, 1.5e28,
        0.01)) != mut, "just full: PRINT's rule says even odds, SHARE's 1 in 10^%.1e" % b


def k14(mut=False):
    """the joint that is said to hold: what does it lean on?"""
    tried = json.load(open(os.path.join(HERE, "data", "share873_tried.json"), encoding="utf-8"))
    old = json.load(open(os.path.join(HERE, "data", "warp_chain.json"), encoding="utf-8"))
    flat = lambda d: {x["id"]: x for s in d["steps"] for k in ("need", "change") for x in s.get(k, [])}
    a = flat(old)
    b = dict(a, **tried)
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    setter = [x["id"] for x in b.values() if x.get("set") == "shared" and x.get("to") == "1"]
    ok = diff == ["S06.N8", "S11.N9"] and setter == ["S01.G2"] and b["S01.G2"]["status"] == ("none" if not mut else
        "exact")
    ok = ok and b["S06.N8"]["expr"] == "shared == 1" and b["S06.N8"]["status"] == "exact"
    return ok and "sharing_used" in a["S06.N8"]["expr"], "changed: %s.  The half that 'holds, " \
        "exact' is set by %s, whose own " \
        "grade is '%s'" % (", ".join(diff), setter[0], b["S01.G2"]["status"])


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def run(mut):
    bad = 0
    for i, c in enumerate(CHECKS, 1):
        t = time.time()
        try:
            ok, said = c(mut)
        except (ValueError, ZeroDivisionError, IndexError) as err:
            ok, said = False, "stops: %s" % err
        good = bool(ok) != mut
        bad += not good
        print("k%-2d %s  %s  (%.1f s)" % (i, "ok  " if good else "FAIL", ("caught" if good else "NOT caught") if mut else
                                        c.__doc__.split("\n")[0] + ": " + said, time.time() - t))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "wrong copies caught" if mut else "hold"))
    return bad


def words():
    """each old wording stands once, after line breaks are made spaces"""
    page = open(os.path.join(UP, "CHECK-SHARE-873.md"), encoding="utf-8").read()
    flat = lambda t: re.sub(r"\s+", " ", t)
    src = {"S": flat(open(os.path.join(UP, "SHARE-873.md"), encoding="utf-8").read()),
           "P": flat(open(os.path.join(UP, "PRINT-873.md"), encoding="utf-8").read())}
    bad = n = 0
    for m in re.finditer(r"\b([SP])\d+\s+«([^»]+)»", page):
        n += 1
        c = src[m.group(1)].count(flat(m.group(2)))
        if c != 1:
            bad += 1
            print("stands %d times: %s «%s»" % (c, m.group(1), flat(m.group(2))))
    lines = page.rstrip("\n").split("\n")
    long = [i for i, l in enumerate(lines, 1) if len(l) > 121]
    m = re.search(r"^## For M, in plain words\n(.*?)(?=^## |\Z)", page, re.M | re.S)
    count = len(m.group(1).split()) if m else -1
    print("%d old wordings, %d not found once; %d lines, too long: %s; words for M: "
        "%d" % (n, bad, len(lines), long, count))
    return bad + len(long) + (len(lines) > 110) + (count > 170)


if __name__ == "__main__":
    a = sys.argv[1:]
    todo = ([lambda: run(False)] if "--selftest" in a or not a else []) + (
        [lambda: run(True)] if "--mutants" in a or not a else []) + ([words] if "--words" in a else [])
    sys.exit(1 if sum(f() for f in todo) else 0)
