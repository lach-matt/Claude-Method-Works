#!/usr/bin/env python3
"""onewhole_960.py -- item 960: "all together, one whole" (163), stage by stage.  Own code; amounts, odds and counts
only.
Nothing here is about how a share is found, picked or read, nor about what could send a stream to one place.

w01 the two ends            w02 one hole and in no two      w03 the count              w04 the tunnelling rule
w05 at one stroke, loose    w06 how many pieces             w07 all to one place       w08 each piece by itself (724)
w09 a shared README         w10 a settled README            w11 has less others        w12 whole at the end, k places
w13 what spare allows       w14 unlike shares: lines        w15 places without lines   w16 how long it is part and part
w17 a whole against pieces
Run: --selftest | --mutants | --words | --lint | --lean          (each under a minute, one process)"""
import math
import os
import re
import subprocess
import sys
import time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
DOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
PAGE, TSV, LEAN = DOC + "ONEWHOLE-960.md", DOC + "ONEWHOLE-960.tsv", HERE + "OneWhole960.lean"
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
N, LN2 = 2.5e28, math.log(2)
ELL = (0.667e-9, 10.607e-6)
LINES = ((1.0e9, 1.9e9), (3.8e7, 7.6e7))       # READ: EDGE-850, the one hole's lines, in here and out there
LANES = (8, 5)                                 # READ: CHECK-EDGE-850, 0.3, lanes that get off, a line
WRITE = ((0.22e-6, 0.43e-6), (0.23e-3, 0.46e-3))   # READ: CHECK-EDGE-850, 1, the quick write
LIST = 1.4 / 2.5                               # READ: CODE-939, the short list over the old one


def end(i, bits=N, ln2=LN2):
    """radius, energy, clock, heat (J) of the five-dimensional hole with room for the bits"""
    l53 = HB * G / C ** 3 * ELL[i]
    r = (bits * ln2 * 4 * l53 / (2 * math.pi ** 2)) ** (1 / 3)
    return r, 3 * math.pi * r * r * C ** 4 / (8 * G * ELL[i]), r / C, HB * C / (2 * math.pi * r)


def close(a, b, t=0.01):
    return abs(a - b) <= t * abs(b)


def rng(s):
    return np.random.default_rng(s)


def stir(d, g):
    """a one-to-one law drawn evenly from all of them"""
    q, r = np.linalg.qr(g.normal(size=(d, d)) + 1j * g.normal(size=(d, d)))
    return q * (np.diag(r) / abs(np.diag(r)))


def bits_of(psi, keep, n):
    """disorder, in bits, of the kept quantum bits of a pure state of n"""
    rest = [i for i in range(n) if i not in keep]
    m = psi.reshape([2] * n).transpose(list(keep) + rest).reshape(2 ** len(keep), -1)
    p = np.linalg.svd(m, compute_uv=False) ** 2
    p = p[p > 1e-14]
    return float(-(p * np.log2(p)).sum())


def usable(p, q, o):
    """bits n can use with no word back: what it has less what all the others have, never over p, never under -p"""
    return max(-p, min(p, q - o))


def w01(bad=False):
    """The README's hole at both ends of l: radius, weight, clock, heat; and weight = 3/2 x heat x bits (exact)"""
    v = [end(i, ln2=1.0 if bad else LN2) for i in (0, 1)]
    ok = close(v[0][0], 8.49e-18) and close(v[1][0], 2.135e-16) and close(v[0][1], 1.54e19) and close(v[1][1], 6.13e17)
    ok &= close(v[0][3] / EV / 1e9, 3.70) and close(v[1][3] / EV / 1e9, 0.147) and close(v[0][2], 2.83e-26)
    return ok and all(close(x[1] / (x[3] * N * LN2), 1.5, 1e-9) for x in v), v


def w02(bad=False):
    """At its one energy a README fits in one hole and in no two: room goes as energy to the power 3/2; no split has
    it"""
    p = 1.0 if bad else 1.5
    g, top = rng(2), 0.0
    for _ in range(4000):
        e = g.dirichlet(np.ones(g.integers(2, 7)))
        top = max(top, (e ** p).sum() if e.max() < 0.999 else 0)
    half = 2 * 0.5 ** p
    return top < 0.9995 and close(half, 0.7071, 1e-3), (half, 1 - half, top)


def w03(bad=False):
    """The count: a one-to-one law brings a hole of d states, on the mean, into m given ends with odds m/d at most"""
    g, D, d, m, worst = rng(3), 48, 16, 3, 0.0
    for t in range(60):
        u = stir(D, g)
        if t == 0:
            u = np.eye(D)                       # the best law there is: it reaches m/d
        if bad:
            u = np.zeros((D, D)); u[0, :] = 1.0  # not one-to-one: all states end alike
        worst = max(worst, float((abs(u[:m, :d]) ** 2).sum() / d))
    return worst <= m / d + 1e-12 and close(worst, m / d, 1e-6), (worst, m / d)


def w04(bad=False):
    """The known tunnelling rule for a hole that gives all in one piece: odds 2^(-N), not the plain heat law's
    2^(-1.5 N)"""
    out = []
    for p in (1.5, 2.0):                        # room as energy^p: five dimensions, four
        e = np.linspace(0, 1, 200001); mid = (e[1:] + e[:-1]) / 2
        price = p * mid ** (p - 1)              # 1/heat on the way, in nats of the whole room
        if bad:
            price = np.full_like(mid, p)        # the heat of the full hole all along
        out += [float(price.sum() * (e[1] - e[0])), p]
    piece = [1 - (1 - x) ** 1.5 for x in (1e-6, 0.5)]
    return close(out[0], 1, 1e-4) and close(out[2], 1, 1e-4), (out, piece)


def w05(bad=False):
    """At one stroke as loose stuff: what light, or every known kind, holds within r with E is under 2e-7 N; so the odds
    are 2^(-N) but for a ten-millionth of the N; and all tries since the sky began add under 150 bits"""
    r, E, ck, T = end(0)
    hold = lambda g, w: 4 / 3 * (math.pi ** 2 / 30 * g / (HB * C) ** 3 * 4 / 3 * math.pi * (w * r) ** 3) ** .25 \
        * E ** .75 / (N * LN2)
    w = 1e10 if bad else 1.0
    light, every = hold(2, w), hold(106.75, w)
    tries = [math.log2(4.35e17 / end(i)[2]) for i in (0, 1)]
    return light < 6e-8 and every < 2e-7 and max(tries) < 150, (light, every, tries)


def w06(bad=False):
    """Pieces: along the lines a hole left alone gives off 0.58 for each bit of its room, 1.5e28 (1.7 bits each); a
    README
    that runs out with no room to spare takes 0.29 a bit, 7.3e27 (3.4 bits each)"""
    x = np.linspace(1e-9, 60, 600001); dx = x[1] - x[0]
    f = 1 / (np.exp(x) + (0.0 if bad else 1.0))
    num, en = f.sum() * dx, (x * f).sum() * dx
    dis = -(f * np.log(f) + (1 - f) * np.log(1 - f + 1e-300)).sum() * dx if not bad else 1.0
    black, white = num / en * LN2, num / dis * LN2      # a piece for each bit of room lost; for each bit carried
    ok = close(black, 12 * LN2 ** 2 / math.pi ** 2, 1e-3) and close(white, 6 * LN2 ** 2 / math.pi ** 2, 1e-3)
    return ok and close(black * N, 1.46e28) and close(white * N, 7.3e27), (black * N, white * N, 1 / black, 1 / white)


def w07(bad=False):
    """All pieces to one and the same of k places by chance: k^(1-n), 10^(-2e27) to 10^(-4e27) for two, 10^(-7e27) to
    10^(-1.3e28) for eight; and an even share is sharp to some 6e-15"""
    out = {k: [n * math.log10(k) for n in (7.3e27, 1.46e28)] for k in (2, 4, 8)}
    small = 0
    for w in np.ndindex(*(3,) * 7):              # 3 places, 7 pieces, counted
        small += len(set(w)) == 1
    want = 3 if not bad else 1
    return small == want and close(out[2][0], 2.2e27) and close(out[8][1], 1.32e28), (out, small / 3 ** 7,
        0.5 / math.sqrt(7.3e27))


def w08(bad=False):
    """A law that takes each piece by itself: 'all here or all there' has the weight a^2n + b^2n, 2^(1-n) at half way,
    all of it only at the two ends"""
    n, out = 10, []
    for th in (0.0, math.pi / 8, math.pi / 4, math.pi / 2):
        one = np.array([math.cos(th), math.sin(th)])
        psi = np.array([1.0])
        for _ in range(n):
            psi = np.kron(psi, one)
        if bad:                                  # one coin for all of them, put in by hand
            psi = np.zeros(2 ** n); psi[0], psi[-1] = one
        out.append(float(psi[0] ** 2 + psi[-1] ** 2))
    ok = close(out[0], 1) and close(out[3], 1) and close(out[2], 2.0 ** (1 - n), 1e-9) and out[1] < 0.3
    return ok, out


def w09(bad=False):
    """A README that is shared: j pieces of its glow show nothing by themselves (exact), have 2j bits in common with the
    partner, and what is out and what is in add up to 2N at every step"""
    n, g = 6, rng(9)
    psi = stir(2 ** n, g) / math.sqrt(2 ** n)    # partner (first n) fully shared with the hole, then stirred
    psi = psi.T.reshape(-1)
    P, out, ok = list(range(n)), [], True
    for j in range(n + 1):
        q, rest = list(range(n, n + j)), list(range(n + j, 2 * n))
        sq, sr, sp = (bits_of(psi, s, 2 * n) if s else 0.0 for s in (q, rest, P))
        iq, ir = sp + sq - sr, sp + sr - sq
        if bad:
            ir = 0.0                             # a law that loses what stays behind
        ok &= abs(sq - j) < 1e-6 and abs(iq - 2 * j) < 1e-6 and abs(iq + ir - 2 * n) < 1e-6
        out.append((j, round(sq, 3), round(iq, 3), round(ir, 3)))
    return ok, out


def w10(bad=False):
    """A README that is a settled list: under half of the glow tells less than 0.73 bits of it, then two bits for each
    piece, and all N only with the last"""
    n, g, out = 8, rng(10), []
    u = np.eye(2 ** n) if bad else stir(2 ** n, g)
    for j in range(n + 1):
        k = min(j, n - j)
        s = np.mean([bits_of(u[:, x], list(range(k)), n) if k else 0.0 for x in range(0, 2 ** n, 3)])
        out.append(j - float(s))                 # the mean over all lists is even: j bits
    ok = max(out[:n // 2 + 1]) < 0.73 and abs(out[6] - 4) < 0.25 and abs(out[7] - 6) < 0.1 and abs(out[8] - 8) < 1e-9
    return ok, [round(x, 3) for x in out]


def w11(bad=False):
    """The law of the shares: usable at n with no word back = what n has less what all the others have (well stirred, to
    under a bit), never over the N it is shared with"""
    g, ok, out = rng(11), True, []
    for p, q, o in ((3, 5, 3), (3, 4, 4), (2, 6, 3), (4, 4, 3), (3, 3, 5)):
        n = p + q + o
        a = g.normal(size=(2 ** (q + o), 2 ** p)) + 1j * g.normal(size=(2 ** (q + o), 2 ** p))
        psi = np.linalg.qr(a)[0].T.reshape(-1) / math.sqrt(2 ** p)
        got = bits_of(psi, list(range(p, p + q)), n) - bits_of(psi, list(range(p + q, n)), n)
        law = usable(p, q, o) if not bad else min(p, q)
        ok &= abs(got - law) < 0.95; out.append((p, q, o, round(got, 2), law))
    return ok, out


def shares(k, grown=False, f=1.0, own=None, bad=False):
    """fixed way: glow of the write root(k) N; grown way: k / (1 + root(1 + k)) N; f: n's part of what then runs out"""
    glow = (k / (1 + math.sqrt(1 + k)) if grown else math.sqrt(k)) if not bad else 0.0
    mine = glow / k if own is None else glow * own
    u = usable(1, mine + f, glow - mine + 1 - f)
    return u, (1 + u) / 2


def w12(bad=False):
    """Whole at the end isn't enough: the whole hole to n, but the write's glow in pieces, over k places with our lines:
    usable 1, 0.42, 0, none at 8 (fixed); 1, 0.67, 0.38, none (grown).  In pieces all along: nothing from 2 on"""
    fx = {k: shares(k, bad=bad) for k in (2, 3, 4, 8, 27)}; gr = {k: shares(k, True) for k in (2, 3, 4, 8, 27)}
    pc = {k: shares(k, f=1 / k) for k in (2, 3, 4, 8)}
    ok = close(fx[2][0], 1) and close(fx[3][0], 0.423) and abs(fx[4][0]) < 1e-9 and fx[8][0] <= -1 + 1e-9
    ok &= close(fx[3][1], 0.711) and close(fx[4][1], 0.5) and close(gr[3][0], 2 / 3) and close(gr[4][0], 0.382)
    return ok and max(v[0] for v in pc.values()) < 1e-9, (fx, gr, pc)


def root(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if (f(a) > 0) == (f(m) > 0) else (a, m)
    return a


def w13(bad=False):
    """What spare allows: the short list (0.56 of the room) in the old hole bears 0.22 of N astray, 0.44 with a word
    back;
    that is 0.36 and 0.58 of E still in the hole when n's plane comes off"""
    s = 1.0 if bad else 2.0
    a, b = (1 - LIST) / s, 1 - LIST
    e = [x ** (2 / 3) for x in (a, b)]
    return close(a, 0.22) and close(b, 0.44) and close(e[0], 0.364) and close(e[1], 0.578), (a, b, e)


def w14(bad=False):
    """Unlike shares: with nothing to us at the end, all the further places together may bear 0.19 of the lines that one
    of us bears, 0.43 with a word back; 0.73 if the hole goes to n whole and only the glow is in pieces"""
    def u(x, whole=False):
        s = math.sqrt(2 + x)
        return usable(9, 1 / s + (1 if whole else 1 / (1 + x)), s - 1 / s + (0 if whole else x / (1 + x)))
    need = LIST if not bad else 0.9
    a = root(lambda x: u(x) - need, 0, 2); b = root(lambda x: (1 + u(x)) / 2 - need, 0, 5)
    c = root(lambda x: u(x, True) - need, 0, 5)
    return close(a, 0.186, 0.02) and close(b, 0.432, 0.02) and close(c, 0.727, 0.02), (a, b, c)


def w15(bad=False):
    """A place that no line runs through gets 4 to 8e-10; 4 to 8e-9 of E in the write: some 1e8; 1e7 such places may lie
    on the hole before the short list is too long"""
    out = []
    for i, g in ((0, 78), (1, 20)):              # kinds light enough at 3.7; 0.15 GeV (estimate)
        r, E, ck, T = end(i)
        area = 4 * math.pi * (2 * r) ** 2 * (1e6 if bad else 1)
        P = math.pi ** 2 / 120 * g * T ** 4 / (HB ** 3 * C ** 2) * area
        sh = [P * t / E for t in WRITE[i]]
        out.append((sh, 0.22 / (1.5 * sh[1]), 0.22 / (1.5 * sh[0])))
    ok = 3e-10 < out[0][0][0] < out[0][0][1] < 1e-9 and 3e-9 < out[1][0][0] < out[1][0][1] < 1e-8
    return ok, out


def w16(bad=False):
    """Coming out along the lines the README is part here and part there for 5 to 10e18; 2 to 4e20 clocks (9/2 of its
    nats over the lanes); of 3 clocks' stroke the lines take under 1e-18 of it"""
    out = []
    for i in (0, 1):
        t = [(4.5 if not bad else 0.0) * N * LN2 / (LANES[i] * x) for x in LINES[i]]
        out.append((t, [x * end(i)[2] for x in t]))
    ok = 5e18 < out[0][0][1] < out[0][0][0] < 1.1e19 and 1.9e20 < out[1][0][1] < out[1][0][0] < 4.2e20
    return ok and close(out[0][1][1], 1.45e-7, 0.03) and close(out[1][1][1], 1.46e-4, 0.03), (out, 3 / out[0][0][1])


def w17(bad=False):
    """A whole is a gamble, pieces are sure: with p for n a whole arrives p of the times; in pieces, with room to spare,
    always if p is over the line and never under it (the miss is under e^(-1e20) a ten-thousandth off the line)"""
    n = 7.3e27 if not bad else 1.0
    miss = 2 * n * (1e-4) ** 2                    # Hoeffding's bound, as -ln
    price = 1 / (1 - 2 * 1e-9) - 1                # spare light for one in 1e9 astray, no word back
    return miss > 1e20 and close(price, 2e-9, 1e-3), (miss, price)


CHECKS = [w01, w02, w03, w04, w05, w06, w07, w08, w09, w10, w11, w12, w13, w14, w15, w16, w17]


def words():
    for f in CHECKS:
        print("%s  %s\n     %s" % (f.__name__, " ".join(f.__doc__.split())[:110], f()[1]))


def lint():
    L = open(PAGE, encoding="utf8").read().rstrip("\n").split("\n"); bad = 0
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("long:", i, len(l)); bad += 1
        if re.search(r"(?i)brought near|moved from afar|\bdial\b|bulk (is )?(at rest|still|static|quiet|motionless)", l):
            print("word:", i); bad += 1
    head = "Second reader: `CHECK-ONEWHOLE-960.md`" in " ".join(L[:6])
    print(len(L), "lines;", bad, "faults;", "head" if head else "NO HEAD")
    return not bad and len(L) <= 130 and head


def lean():
    """the file is accepted with no axioms but Lean's own, every broken copy in it refused"""
    exe = "/root/sci/bin/lean/lean"; src = open(LEAN, encoding="utf8").read()
    run = lambda s: subprocess.run([exe, "-j1", "--stdin"], input=s, capture_output=True, text=True, timeout=55)
    head = src[:src.index("/- Broken copies")]; bad = re.findall(r"--BAD [^\n]*\n(.*?)--END", src, re.S)
    names = re.findall(r"^theorem (\w+)", head, re.M)
    r = run(head + "".join("\n#print axioms %s" % x for x in names) + "\nend OneWhole960\n")
    good = run(src).returncode == 0 and r.returncode == 0 and "sorryAx" not in r.stdout
    ref = sum(run(head + b + "\nend OneWhole960\n").returncode != 0 for b in bad)
    print(len(names), "theorems", "accepted" if good else "REFUSED", "; broken copies refused: %d of %d" % (ref,
        len(bad)))
    return good and ref == len(bad) > 0


def main():
    a = (sys.argv[1:] or ["--selftest"])[0]
    if a == "--words":
        words(); return 0
    if a in ("--lint", "--lean"):
        return 0 if {"--lint": lint, "--lean": lean}[a]() else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, ZeroDivisionError):
                got = True
            print("broken copy of", f.__name__, "caught" if got else "MISSED")
        else:
            got = bool(f()[0]); print("ok  " if got else "FAIL", f.__name__, " ".join(f.__doc__.split())[:140])
        n += got
    print("%s: %d of %d, %.0f s" % (a[2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
