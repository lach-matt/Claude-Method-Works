#!/usr/bin/env python3
"""print_873.py: numbers of ours for the published laws on sharing and room (item 873, question 1). Page: PRINT-873.md
Own code; nothing of the record's scripts is imported.  numpy only.  Pairs of numbers: smallest; largest ell.
  exact:    a1 (N, E, heat from r and ell), a2 (two shapes laid over one another), a4 (the 5D shell's books),
            a6 (least energy), a10 (the way stays, the face grows), a11 (told bits)
  computed: a3 (odds of joined against apart, by random states), a9 (what a part of the glow can tell, random states)
  estimate: a5 (light), a7 (typical sharing), a8 (clocks), kinds of field in a4
  READ:     r = 8.5e-18; 2.1e-16 m, ell = 0.667e-9; 10.607e-6 m (ONEHOLE-834); shortest write 4e19; 9e20 clocks, quick
            write's own glow 0.47 E, l5 = r/1.52e9, kinds gravity bears 4e27 (record); the odds' form, 2103.14746
            eq. 3.10;
            the shell's books in four dimensions, gr-qc/9712085 eqs. 12 to 28
  assumed:  Einstein's law in the bulk; a face's room is a count of bits
Closed here: how a share is found or told apart; ways of coupling two sides; light that keeps a face quiet.
Run: --selftest (checks), --mutants (broken copies, all to be caught), no argument for both.
"""
import math
import sys

import numpy as np

PI, LN2 = math.pi, math.log(2)
HB, CL, GN = 1.054571817e-34, 299792458.0, 6.6743e-11
R, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)
WRITE, FED = (4e19, 9e20), 0.47


def near(x, y, t=1e-6):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def two(v, f="%.2g"):
    return "; ".join(f % x for x in v)


def hole(r, ell):
    """bits, energy in J, heat in J for an empty hole of radius r in a bulk with G5 = G ell"""
    g5 = GN * ell
    nats = 2 * PI**2 * r**3 * CL**3 / (4 * HB * g5)
    return nats / LN2, 3 * PI * r * r * CL**4 / (8 * g5), HB * CL / (2 * PI * r)


H = [hole(r, e) for r, e in zip(R, ELL)]
N = H[0][0]


def a1(bad=False):
    """N, E and heat hang together: E = 3/2 heat x nats; both ends of ell give the README's N"""
    ok = all(near(e, (1.5 if not bad else 2.0) * t * n * LN2, 1e-9) for n, e, t in H)
    ok = ok and all(abs(h[0] / 2.5e28 - 1) < 0.05 for h in H)
    return ok, "N = %s bits, E = %s J, a clock %s s" % (two([h[0] for h in H]), two([h[1] for h in H]),
                                                       two([r / CL for r in R]))


def spread(p):
    return 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def a2(bad=False):
    """sqrt(p) |a way with n pairs> + sqrt(1-p) |no way>: shared bits = p n + the spread of the chance, at most
    one bit"""
    n, ok, rows = 4, True, []
    d = 2**n
    for p in (0.0, 1e-3, 1 / 8, 0.5, 0.9, 1.0):
        m = np.zeros((d + 1, d + 1))                       # place 0: no way, one plain state on each side
        m[0, 0] = math.sqrt(1 - p)
        for i in range(d):
            m[i + 1, i + 1] = math.sqrt(p / d)
        s2 = np.linalg.svd(m, compute_uv=False) ** 2
        s2 = s2[s2 > 1e-15]
        got = float(-(s2 * np.log2(s2)).sum())
        want = p * n + (spread(p) if not bad else 0)
        ok = ok and abs(got - want) < 1e-9
        sure = -math.log2(s2.max())                        # what one single try may count on
        rows.append((p, got, sure))
    ok = ok and abs(rows[3][2] - 1) < 1e-9 and abs(rows[-1][2] - n) < 1e-9
    w = (1e-3, 1 / 8, 0.5, 1)
    return ok, "share w of N as a narrower way: width " + ", ".join("%.2f r" % x ** (1 / 3) for x in w) + \
        "; as a full-size way: chance " + ", ".join("%g" % x for x in w) + " (and at most 1 bit more)"


def odds(over):
    """chance of joined when the names shared are `over` bits more than the room"""
    return 1 / (1 + 2.0 ** (-over))


def a3(bad=False):
    """k names shared, each name a random state of D: the chance to find the two sides joined is k/(D + k)"""
    rng, D, ok, out = np.random.default_rng(873), 48, True, []
    for k in (6, 24, 48, 96, 384):
        tot, joined = 0.0, 0.0
        for _ in range(60):
            v = rng.normal(size=(D, k)) + 1j * rng.normal(size=(D, k))
            v /= np.linalg.norm(v, axis=0)
            big = v @ v.conj().T                           # the state as a table, side by side
            tot += np.linalg.norm(big) ** 2
            joined += abs(np.trace(big)) ** 2 / D          # its part along the fully shared state
        got, want = joined / tot, odds(math.log2(k / D)) if not bad else min(1, k / D)
        out.append("%.3f/%.3f" % (got, want))
        ok = ok and abs(got - want) < 0.03
    need = math.log2(1e9)
    ok = ok and near(odds(0), 0.5) and 1 - odds(need) < 1.001e-9
    return ok, "found/law at k/D = 1/8, 1/2, 1, 2, 8: " + ", ".join(out) + "; bits over N: " + ", ".join(
        "%+d: %.3g" % (b, odds(b)) for b in (-10, -1, 0, 1,
            10)) + "; sure to 1 in 1e9 with %.0f bits over, %.0e of N" % (
        need, need / N)


def shell(x):
    """5D shell round nothing, clocks on it at x of ours: push over weight, bits over N, size over r"""
    size = 1 / math.sqrt(1 - x * x)
    heat, sig = (1 - x * x) / (2 * PI * size * x), 3 * (1 - x) / (8 * PI * size)       # G5 = r = 1
    push = heat / 4 - 2 * sig / 3
    return push / sig, push / heat * 4 * size**3, size, heat, sig


def a4(bad=False):
    """matter just before it is a hole: books of a shell let down slowly (four dimensions in print; five by us)"""
    ok = True
    for x in (0.7, 0.5, 0.25, 0.01):                      # law of the joint: push from the slope of the clocks
        size = shell(x)[2]
        f = lambda q: math.sqrt(1 - 1 / q**2)
        h = 1e-6 * size
        slope = (f(size + h) - f(size - h)) / (2 * h)
        push = (slope - 2 * (1 - f(size)) / size) / (8 * PI)
        ok = ok and near(push, shell(x)[0] * shell(x)[4], 1e-4)
        ok = ok and near(shell(x)[1] / size**3, (1 - x) / (1 + x) if not bad else 1 - x, 1e-9)
    # the first law closes: d(alpha) is a true difference, alpha = weight^(-2/3) heat^(-1/3)
    s0, t0, d = 0.03, 0.2, 1e-6
    al = lambda s, t: s ** (-2 / 3) * t ** (-1 / 3)
    pu = lambda s, t: t / 4 - 2 * s / 3
    for ds, dt in ((d, 0), (0, d)):
        left = math.log(al(s0 + ds, t0 + dt) / al(s0, t0))
        right = (pu(s0 + ds, t0 + dt) - pu(s0, t0)) / s0 - (1 + pu(s0, t0) / s0) * dt / t0
        ok = ok and near(left, right, 1e-3)
    st = shell(0.25)
    ok = ok and near(st[0], 1, 1e-9) and near(st[1], 0.661, 1e-2)
    lig = shell(0.5)
    ok = ok and near(lig[0], 1 / 3, 1e-9)
    room = N * LN2 * 4 / (2 * PI**2)                       # r^3 / G5 in hbar = c = 1
    bits = st[1] / st[2] ** 3 / 4
    kinds = bits / (2 * PI**2 / 45 * st[3] ** 3) * room    # a skin one wave thick
    return ok, "stiffest stuff allowed: %.3f r wide, %.2f N; pushing like light: %.3f r, %.2f N; clocks at 1/100: " \
        "%.2f N with a push of %.0f times its weight; kinds of field asked: some %.0e" % (
            st[2], st[1], lig[2], lig[1], shell(0.01)[1], shell(0.01)[0], kinds)


def gas(dim, kinds, energy, size):
    """most nats of light with this energy (over heat of a hole of r = 1: energy in hbar c/r) in a ball of this size"""
    ball = {3: 4 * PI / 3, 4: PI**2 / 2}[dim] * size**dim
    a = kinds * {3: PI**2 / 30, 4: 3 * 1.0369277551 / PI**2}[dim]
    return (dim + 1) / dim * (a * ball) ** (1 / (dim + 1)) * energy ** (dim / (dim + 1))


def a5(bad=False):
    """the board's third sum: how much light holds, and how wide it has to be"""
    nats, out, ok = N * LN2, [], True
    e = 1.5 * nats / (2 * PI)                              # E in hbar c / r
    for dim, kinds, name in ((3, 2, "light on our plane"), (4, 5, "waves of the bulk")):
        short = nats / gas(dim, kinds, e, 1.0)
        wide = short ** ((dim + 1) / dim)                  # with E and no more
        grow = 2 * dim / (dim + 1) + dim / (dim + 1)       # with all that doesn't close: E x size^2
        some = short ** (1 / grow)
        ok = ok and near(gas(dim, kinds, e, wide), nats, 1e-6) and near(gas(dim, kinds, e * some**2, some), nats, 1e-6)
        out.append("%s: 1 bit in %.1g; %.1g r wide with one E; %.0f r wide with %.1g E" % (
            name, short, wide, some, some**2 if not bad else 1))
        if dim == 3:
            ok = ok and 1.9e7 < short < 2.1e7 and 1600 < some < 1900 and (some**2 if not bad else 1) > 1e6
    return ok, "; ".join(out)


def a6(bad=False):
    """the least energy for w N bits within r: 2 pi E r/hbar c >= nats (flat space, proved): 2/3 w E; a hole:
    w^(2/3) E"""
    n, e, _ = H[0]
    least = n * LN2 * HB * CL / (2 * PI * R[0]) / e
    ok = near(least, 2 / 3 if not bad else 1, 1e-9)
    ok = ok and all(w ** (2 / 3) >= least * w for w in (1e-6, 1e-3, 0.5, 1))
    return ok, "least for all N: %.3f E; for half: %.3f E, a hole of half: %.3f E" % (least, least / 2, 0.5 ** (2 / 3))


def a7(bad=False):
    """as much sharing, no pattern: the likeness of the two sides falls by e^(-S): digits of that number"""
    rng, ok, got = np.random.default_rng(5), True, []
    for D in (16, 64):
        s = 0.0
        for _ in range(200):
            q, r = np.linalg.qr(rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D)))
            q = q * (np.diag(r) / abs(np.diag(r)))
            s += abs(np.trace(q)) ** 2 / D**2              # part of a random fully shared state along the plain one
        got.append(s / 200 * D**2)
    ok = all(abs(g - (1 if not bad else 3)) < 0.35 for g in got)
    return ok, "random fully shared states: overlap with the plain one %.2f, %.2f over D^2; for N bits a number of " \
        "%.1e digits against it" % (got[0], got[1], N * math.log10(2))


def a8(bad=False):
    """a life of hbar over the energy that two shapes differ by, against the shortest write"""
    out, ok = [], True
    for i in (0, 1):
        life = HB / H[i][1]
        write = WRITE[i] * R[i] / CL
        out.append((life, write / life, HB / write / H[i][1]))
        ok = ok and near(out[-1][1] * out[-1][2], 1 if not bad else 2, 1e-9)
    return ok, "if all of E differs: %s s, %s times too short; to last the shortest write they may " \
        "differ by %s E" % tuple(
        two([o[j] for o in out]) for j in range(3))


def a9(bad=False):
    """a part of m bits of a hole's 2^n states: how far a plain state looks from a shared one"""
    rng, n, ok, out = np.random.default_rng(11), 10, True, []
    for m in (1, 3, 5, 7):
        far = 0.0
        for _ in range(4):
            v = rng.normal(size=(2**m, 2 ** (n - m))) + 1j * rng.normal(size=(2**m, 2 ** (n - m)))
            v /= np.linalg.norm(v)
            lam = np.linalg.svd(v, compute_uv=False) ** 2
            far += 0.5 * (abs(lam - 2.0**-m).sum() + max(0, 2**m - len(lam)) * 2.0**-m)
        far /= 4
        out.append(far)
        ok = ok and far <= 0.5 * 2.0 ** (-(n - 2 * m) / 2) + 1e-9 if m <= n // 2 else ok and far > 0.7
    if bad:
        ok = ok and out[0] > 0.5
    glow = 1 / 6                                           # half of N nats on lines: E = S heat/2, E = 1.5 heat S(all)
    ok = ok and near(0.5 * 0.5 / 1.5, glow, 1e-9)
    return ok, "of 10 bits, 1, 3, 5, 7 seen: told apart to " + ", ".join("%.2f" % x for x in out) + \
        "; for ours nothing is told before N/2 bits of glow, %.2f E along the lines; a quick write glows %.2f E" % (
            glow, FED)


def a10(bad=False):
    """what falls in later: our face grows, the least sphere between the two sides doesn't (1604.08217, theorem 1)"""
    w = FED                                                # a round shell of light into one side of an empty 5D hole
    face = math.sqrt(1 + w)
    # along the old face, beyond the shell, light's sphere obeys R' = (1 - (1+w)/R^2)/2 and starts at R = 1: it only
    # closes, so no sphere there is a new least one between the sides, and the greatest of the least stays R = 1
    y, least, dv = 1.0, 1.0, 1e-3
    for _ in range(400):
        y += dv * (1 - (1 + w) / y**2) / 2
        least = min(least, y)
    ok = least < 1 and y <= 1 and near(max(1.0, y), 1.0 if not bad else face, 1e-9)
    return ok, "a write's own %.2f E fed in: our face %.2f r, the way between the sides still %.2f r" % (w, face, 1.0)


def a11(bad=False):
    """a trace that tells m of the n shared bits takes just m bits of sharing; a sum of only two shapes loses
    all by one"""
    n, ok = 5, True
    d = 2**n
    for m in (1, 2, 4):
        whole = np.eye(d) / math.sqrt(d)                   # n shared pairs, side by side
        left = 0.0
        for mark in range(2**m):                           # the trace says: the first m pairs read `mark`
            keep = np.array([(i >> (n - m)) == mark for i in range(d)], float)
            part = whole * keep[:, None]
            chance = float((part**2).sum())
            s2 = np.linalg.svd(part / math.sqrt(chance), compute_uv=False) ** 2
            s2 = s2[s2 > 1e-15]
            left += chance * float(-(s2 * np.log2(s2)).sum())
        ok = ok and near(left, n - m if not bad else 0, 1e-9)
    glow = 2 * FED * 1.5                                   # nats that a glow of 0.47 E on lines can carry, over N's
    return ok, "one told bit narrows the way by %.0e of its width; what a quick write glows can carry %.1f N" % (
        1 / (3 * N), glow)


ALL = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11]


def selftest():
    good = True
    for f in ALL:
        ok, text = f()
        good &= bool(ok)
        print("%-4s %s  %s" % (f.__name__, "ok  " if ok else "FAIL", text))
    print("selftest: %d checks, %s" % (len(ALL), "all pass" if good else "FAILED"))
    return good


def mutants():
    caught = [f.__name__ for f in ALL if not f(bad=True)[0]]
    print("mutants: %d of %d caught%s" % (len(caught), len(ALL), "" if len(caught) == len(ALL) else ": MISSED " + str(
        [f.__name__ for f in ALL if f.__name__ not in caught])))
    return len(caught) == len(ALL)


if __name__ == "__main__":
    arg = sys.argv[1:]
    res = True
    if not arg or "--selftest" in arg:
        res &= selftest()
    if not arg or "--mutants" in arg:
        res &= mutants()
    sys.exit(0 if res else 1)
