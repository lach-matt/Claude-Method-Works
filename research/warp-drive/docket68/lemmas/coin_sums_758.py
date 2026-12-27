"""The corridor as one coin: our black side and position n's white side worked together (item 758). Five dimensions.

Units: r_h (the size of an empty mouth that weighs E) = c = 1, a clock is r_h/c, weights in E = 3 pi r_h^2/(8 G5).
Far from the throat a side of weight m is empty space, f = 1 - m/r^2. The throat has radius a and doesn't change.
TWO HOLDERS, each a stand-in:
  THIN: a sphere of radius a that light passes without touching. Exact: the two clock rates q1 = sqrt(1 - m1/a^2) and
        q2 = sqrt(1 - m2/a^2) keep one sum (L5 of light_750.py; done again here).
  SOFT: r^2 = x^2 + a^2, F = 1 - M(x)/r^2, M going smoothly from m1 (x < 0) to m2 (x > 0) over a length b about the
        throat. Light keeps its colour and m1 + m2 keeps one sum (732). It takes energy from light and hands it back.
COMPUTED here: C1 to C13. READ in the record: the writes, 4e27 quanta, the shares the hill turns back, 15,800 charges of
454 TeV, the hold's law (OTHERSIDE-684.md, 5), the starts 1.34 to 1.58 (HOLD-736.md). ASSUMED: round shells, one cone,
an empty sky, position n's plane like ours in the hold. CLOSED, not used: reading, choosing, coupling, quiet states.
Run: python3 coin_sums_758.py [--selftest | --mutants]"""
import math
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

QUANTA, POLE, NEED = 4.0e27, 454.0, 15800                              # README quanta; TeV; charges (READ)
WRITES = {"large, charges": 3.7e25, "small": 2.2e28, "large": 9.3e28}
RH = {"small": 8.5e-18, "large": 2.1e-16}
MUT = None


def mut(k):
    return MUT == k


# ---- the soft coin --------------------------------------------------------------------------------------------------
def soft(x, s, a2, b, m0=1.0):
    """F of the soft coin after a share s of E has gone over from equal sides that weigh m0"""
    return 1 - (m0 - s * x / np.sqrt(x * x + b * b)) / (x * x + a2)


def edges(F, lo=-60.0, hi=60.0, n=240001):
    x = np.linspace(lo, hi, n)
    y = F(x)
    i = np.where(np.sign(y[1:]) * np.sign(y[:-1]) < 0)[0]
    return [(brentq(F, x[k], x[k + 1]), "black" if y[k] > 0 else "white") for k in i]


def least_width(W, b, m0=1.0):
    """a/r_h for which the soft coin just touches a face when W is over (b = 0: a thin step)"""
    if b == 0:
        return math.sqrt(m0 + W)
    g = minimize_scalar(lambda x: -(m0 + W * x / math.sqrt(x * x + b * b) - x * x), bounds=(0, 3), method="bounded",
                        options=dict(xatol=1e-12))
    return math.sqrt(-g.fun)


# ---- the thin coin --------------------------------------------------------------------------------------------------
def q(m, a2):
    return math.sqrt(max(1 - m / a2, 0.0))


def carry(a2, m1, m2, W, n=40000):
    """W goes over quantum by quantum, no echo. Returns weights, what came out, the colours at start and end."""
    e_in, out, first = W / n, 0.0, None
    for _ in range(n):
        q1 = math.sqrt(max(1 - (m1 + e_in / 2) / a2, 1e-15))
        e = e_in / q1
        d = e * q(m2 - e * q(m2, a2) / 2, a2)
        if mut("C5"):
            d = e_in
        first = first or d / e_in
        m1, m2, out, last = m1 + e_in, m2 - d, out + d, d / e_in
    return m1, m2, out, first, last


def theirs_before(m1, W, a2):
    """What their side must weigh at the start to end at just nought (exact)."""
    q0 = 1 - math.sqrt(1 - m1 / a2) + math.sqrt(max(1 - (m1 + W) / a2, 0.0))
    return a2 * (1 - q0 * q0)


def coin(T, a2, m1, m2, W=1.0, b=0.07, n=4000, every=20):
    """The whole coin. The README, W, goes in evenly over T of our clocks. The hill on their side turns the share b back;
    those strays run home through the throat. Every crossing by the exact rule for shells, in thin layers."""
    a, p, dv = math.sqrt(a2), W / T, T / n
    rn, dn, ro, do = (np.empty(0) for _ in range(4))
    M1, M2, v, k, acc, out, home, grains, worst = m1, m2, 0.0, 0, 0.0, 0.0, 0.0, 0.0, 0.0
    late = None
    while v < T + 60:
        D, gain, clock = (p * dv if v < T else 0.0), 1.0, 1.0
        if len(ro):                                                    # our side: the README meets strays going home
            Mo = M1 + np.cumsum(do)
            fo, fi = 1 - Mo / ro**2, 1 - (Mo - do) / ro**2
            if (fo <= 0).any():
                return dict(end="shut", over=v / T, M1=M1, M2=M2, out=out, home=home, grains=grains)
            g = fi / fo
            suf = np.cumprod(g[::-1])[::-1]
            ro, do = ro + 0.5 * fo * dv / (suf / g), do - D * (suf - suf / g)
            gain, clock = suf[0], 1 / suf[0]
        f1 = 1 - M1 / a2
        if f1 <= 1e-9:
            return dict(end="shut", over=v / T, M1=M1, M2=M2, out=out, home=home, grains=grains)
        q1, q2 = math.sqrt(f1), q(M2, a2)
        e, dtau = D * gain / q1, q1 * dv * clock
        L = e * q2
        M1, M2 = M1 + D * gain, M2 - L
        keep = 1.0
        if len(rn):                                                    # their side: it meets strays coming in
            mi = M2 + np.concatenate(([0.0], np.cumsum(dn)[:-1]))
            fi, fo = 1 - mi / rn**2, 1 - (mi + dn) / rn**2
            g = fo / fi
            pre = np.concatenate(([1.0], np.cumprod(g)[:-1]))
            rn, dn = rn - 0.5 * fi * dtau / q2 / pre, dn + L * pre * (1 - g)
            keep = pre[-1] * g[-1]
        if v < T:
            worst = max(worst, gain - 1, 1 - keep)
            if late is None and gain - 1 > 0.01:
                late = T - v
        out, acc, grains = out + (1 - b) * L * keep, acc + b * L * keep, grains + (1 - b) * D
        v, k = v + dv, k + 1
        if k % every == 0 and acc > 0:
            R = max(a * 1.0001, math.sqrt(2 * (M2 + dn.sum())), rn[-1] * 1.0005 if len(rn) else 0)
            rn, dn, acc = np.append(rn, R), np.append(dn, acc), 0.0
        while len(rn) and rn[0] <= a:                                  # a stray goes through the throat
            es = dn[0] / q(M2, a2)
            M2, d1 = M2 + dn[0], es * q(M1, a2)
            M1 -= d1
            ro, do, rn, dn = np.insert(ro, 0, a * (1 + 1e-9)), np.insert(do, 0, d1), rn[1:], dn[1:]
        far = ro > 12
        home += do[far].sum()
        ro, do = ro[~far], do[~far]
    return dict(end="through", M1=M1, M2=M2, out=out, home=home, grains=grains, worst=worst, late=late,
                ours=M1 + home, theirs=M2 + out, rates=q(M1, a2) + q(M2, a2))


# ---- the checks -----------------------------------------------------------------------------------------------------
def C1():
    """Faces come in pairs: a white one stands if and only if a black one does, whatever the coin's inside."""
    rng, seen, bad = np.random.default_rng(758), 0, 0
    for _ in range(300):
        c = rng.uniform(-2, 2, (4, 3))

        def F(x):
            m = 1 + sum(k[0] * 0.6 * np.exp(-(x - k[1] * 2)**2 / (0.2 + abs(k[2]))) for k in c)
            return 1 - m / (x * x + 1.1) - (2 * (x > 30) if mut("C1") else 0)
        e = [k for _, k in edges(F, n=6001)]
        seen += len(e) > 0
        bad += e.count("black") != e.count("white") or (len(e) > 0 and (e[0] != "black" or e[-1] != "white"))
    return bad == 0 and seen > 60, "%d of 300 coins with faces, %d with an odd one" % (seen, bad)


def C2():
    """As wide as the mouth: at once two faces, white at the throat, black on our side. Place and pull."""
    miss = 0.0
    for s, b in ((0.01, 1.0), (0.2, 0.7), (1.0, 0.7), (0.5, 2.0)):
        e = edges(lambda x: soft(x, s, 1.0, b), lo=-6.0, hi=6.0000013)
        xb = -math.sqrt((-b * b + math.sqrt(b**4 + 4 * s * s)) / 2)
        h = 1e-6
        pull = (soft(h, s, 1.0, b) - soft(-h, s, 1.0, b)) / (4 * h)
        want = s / (2 * b) if not mut("C2") else s / b
        if [k for _, k in e] != ["black", "white"]:
            return False, "faces: %s" % e
        miss = max(miss, abs(e[0][0] - xb), abs(e[1][0]), abs(pull / want - 1))
    return miss < 1e-5, "worst miss %.0e" % miss


def C3():
    """A hair wider, a^2 = 1 + h: no face till a share 2 b sqrt(h) is over, then both at once, on our side."""
    miss, b = 0.0, 0.7
    for h in (1e-3, 1e-4):
        def lowest(s):
            g = minimize_scalar(lambda x: x * x + h + s * x / math.sqrt(x * x + b * b), bounds=(-1, 0),
                                method="bounded", options=dict(xatol=1e-13))
            return g.fun
        s = brentq(lowest, 1e-6, 0.5)
        miss = max(miss, abs(s / ((2 if not mut("C3") else 1) * b * math.sqrt(h)) - 1))
    return miss < 0.02, "miss %.1e" % miss


def C4():
    """The one start: our face comes as the last of the README goes in if a^2 = (our weight before) + W."""
    w = [least_width(W, 0) for W in (0.8, 1.0, 1.5)]
    z, n = coin(100, 1 + 0.93 + (0.03 if not mut("C4") else -0.2), 1.0, 1.83), coin(100, 1.8, 1.0, 1.6)
    ok = abs(w[0] - 1.342) < 1e-3 and abs(w[2] - 1.581) < 1e-3 and z["end"] == "through" and n["end"] == "shut"
    ok = ok and abs(least_width(1, 1e-4) - w[1]) < 1e-3
    return ok, "sharp %.2f, %.2f, %.2f mouths; soft (0.7) %.2f; %s, %s" % (*w, least_width(1, 0.7), z["end"], n["end"])


def C5():
    """The thin coin's books: q1 + q2 keeps its sum. From sides that weigh alike, theirs can't pay (exact)."""
    m1, m2, out, c0, c1 = carry(2.2, 1.0, theirs_before(1, 1, 2.2), 1.0)
    kept = q(1, 2.2) + q(theirs_before(1, 1, 2.2), 2.2) - q(m1, 2.2) - q(m2, 2.2)
    need = [theirs_before(1, 1, A) for A in (2.0, 2.5, 4.0, 100.0)]
    ok = abs(kept) < 1e-3 and abs(m2) < 5e-3 and all(x > 1 for x in need) and abs(theirs_before(0, 1, 1.0) - 1) < 1e-12
    return ok and abs(need[0] - 1.828) < 1e-3, "theirs must weigh %.2f, %.2f, %.2f, %.4f E at a^2 = 2, 2.5, 4, 100" % (
        *need,)


def C6():
    """A stray takes from the README on their side and gives to it on ours, by the same rule; nothing is lost."""
    def cross(m_in, m_out, R, D, inward):
        """shell D meets shell d; f_before f_after = f_left f_right. Returns what D has afterwards."""
        f = lambda m: 1 - m / R**2
        d = m_out - m_in
        if inward:                                                     # the README goes in, the stray out: our side
            before, left, right = m_out, m_in, m_out + D
        else:                                                          # their side: the README out, the stray in
            before, left, right = m_in, m_in - D, m_out
        after = R * R * (1 - f(left) * f(right) / f(before))
        new = after - left if inward else right - after
        return new, d + D - new
    a, c = cross(1.0, 1.01, 1.6, 0.02, True), cross(1.0, 1.01, 1.6, 0.02, False)
    if mut("C6"):
        a = c
    y = 1.6**2 - 1.0
    ok = a[0] > 0.02 > c[0] and abs(c[0] / 0.02 - (1 - 0.01 / y)) < 2e-4
    ok = ok and abs(a[0] / 0.02 - 1 - 0.01 / (y - 0.01)) < 2e-4
    return ok, "0.02 becomes %.5f on ours, %.5f on theirs" % (a[0], c[0])


def C7():
    """The whole coin with the README's own echo, 7 in 100: all of it over, no face, each side's books kept."""
    z = coin(100, 2.0, 1.0, 1.83, b=0.07 if not mut("C7") else 0.0)
    ok = z["end"] == "through" and abs(z["ours"] - 2) < 2e-3 and abs(z["theirs"] - 1.83) < 2e-3
    ok = ok and abs(z["grains"] - 0.93) < 1e-3 and abs(z["home"] - 0.0657) < 2e-3 and abs(z["rates"] - 0.9987) < 1e-3
    return ok, "ours 1 to %.3f E, theirs 1.83 to %.3f E, out %.3f E, home %.3f E, worst shift %.3f" % (
        z["M1"], z["M2"], z["out"], z["home"], z["worst"])


def C8():
    """The strays' harm lies in the last few clocks, however long the write: it goes as the pace of the write."""
    z = [coin(T, 2.0, 1.0, 1.83)["worst"] * T for T in (100, 200, 400)]
    if mut("C8"):
        z = [x / T for x, T in zip(z, (100, 200, 400))]
    late = [coin(T, 1.94, 1.0, 1.83)["late"] for T in (100, 400)]
    return max(z) / min(z) < 1.8 and max(late) < 25, "worst shift times T: %s; from %s clocks before the end" % (
        ", ".join("%.1f" % x for x in z), ", ".join("%.0f" % x for x in late))


def one_face_life(T, b=0.7, folds=63.6):
    """Clocks till one quantum waiting at the throat of a soft coin that began as one face spoils the way."""
    return math.sqrt(4 * b * folds * T * (1 if not mut("C9") else T))


def C9():
    """As wide as the mouth it doesn't last: the README's own weight gives the white side a pull, s/(2b)."""
    T, b = 1e6, 0.7
    s = solve_ivp(lambda u, z: [-0.5 * soft(z[0], u / T, 1.0, b), (soft(z[0] + 1e-7, u / T, 1.0, b) - soft(
        z[0] - 1e-7, u / T, 1.0, b)) / 4e-7], (100, 0.3 * T), [0.02, 0.0], rtol=1e-9, atol=1e-14, method="LSODA",
        events=[_done])
    t = s.t_events[0][0]
    return abs(t / one_face_life(T) - 1) < 0.1, "run %.4g, rule %.4g clocks" % (t, one_face_life(T))


def _done(u, z):
    return z[1] - 63.6


_done.terminal = True


def C10():
    """Lines of a charge that fell in from our side all come back to ours. Theirs shows some only if it comes out."""
    x = np.linspace(-10.05, 10.05, 202)                                # spheres; the throat is at 0, position n is x > 0
    lines = np.where(x < -9.0, -1.0, 0.0)                              # toward n; the charge starts in our sky, at -9
    at, shown = -9.0, []
    for stop in (0.0, 9.0):
        while at < stop - 1e-9:                                        # a sphere's count changes only by what crosses it
            new = at + 0.1
            lines -= ((x > at) & (x < new)) * (1.0 if not mut("C10") else 0.5)
            at = new
        shown.append((lines[20], lines[-20]) if stop == 0 else (lines[50], lines[-50]))
    ends = lines[0], lines[-1]
    return shown == [(-1.0, 0.0), (-1.0, -1.0)] and ends == (-1.0, 0.0), \
        "ours, theirs: %g, %g in the throat; %g, %g when out there; far off %g, %g" % (*shown[0], *shown[1], *ends)


def C11():
    """An uneven README pushes both sides the same way round, by the same amount in the throat's own frame."""
    n = np.random.default_rng(2).normal(size=(4000, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]                            # where on the throat each quantum goes through
    e = 1 + 0.02 * n[:, 0]
    light_in, light_out = (-e[:, None] * n).sum(0), (e[:, None] * n).sum(0)
    ours = light_in                                                    # our space keeps its sum: the mouth takes it up
    theirs = -light_out if not mut("C11") else light_out               # theirs keeps its sum: the mouth recoils
    return np.allclose(ours, theirs) and np.linalg.norm(ours) > 1, "push %.1f and %.1f along the stronger side" % (
        ours[0], theirs[0])


def C12():
    """The price: the thin holder weighs -2 (q1 + q2) a^2 E; light has to be bent outward by 4 a^2 E at the least."""
    rows = []
    for a2, m1, m2 in ((1.0, 0.0, 1.0), (2.0, 1.0, theirs_before(1, 1, 2.0)), (4.0, 1.0, theirs_before(1, 1, 4.0))):
        room = 2 * math.pi**2 * a2**1.5
        shell = -3 / (8 * math.pi) * (q(m1, a2) + q(m2, a2)) / math.sqrt(a2) * room / (3 * math.pi / 8)
        rows.append((math.sqrt(a2), shell if not mut("C12") else -shell, 4 * a2))
    ok = abs(rows[0][1] + 2) < 1e-9 and abs(rows[1][1] + 4) < 1e-9 and rows[2][1] < -13
    return ok, "; ".join("%.2f wide: %.1f E, %.0f E" % r for r in rows)


def turned_back(a2, m1, m2, w1, l=1):
    """Light's wave l, colour w1 (hbar c/r_h) in our sky, sent into the open thin coin. Shares that come back and get by.
    At the throat the wave and its slope in true length run on; the colour there is w1/q1 = w2/q2."""
    q1, q2, a = q(m1, a2), q(m2, a2), math.sqrt(a2)
    w2 = w1 * q2 / q1 if not mut("C13") else w1

    def side(m, w, u, d):
        def rhs(_, z):
            f = 1 - m / z[0]**2
            k = f * l * (l + 1) / z[0]**2 - w * w
            return [f, z[3], z[4], k * z[1], k * z[2]]
        z = solve_ivp(rhs, (0, 40 + 80 / w), [a, u.real, u.imag, d.real, d.imag], method="DOP853", rtol=1e-9,
                      atol=1e-11).y[:, -1]
        k = math.sqrt(w * w - (1 - m / z[0]**2) * l * (l + 1) / z[0]**2)
        u, v = complex(z[1], z[2]), complex(z[3], z[4]) / (1j * k)
        return (u + v) / 2 * math.sqrt(k), (u - v) / 2 * math.sqrt(k)     # outward, inward, as flow
    one, two = side(m2, w2, 1 + 0j, 0j), side(m2, w2, 0j, q2 + 0j)
    c0, c1 = two[1], -one[1]                                             # nothing comes in from their sky
    out2 = c0 * one[0] + c1 * two[0]
    back, sent = side(m1, w1, c0, -c1 * q1)
    return abs(back / sent)**2, abs(out2 / sent)**2 * q1 / q2             # quanta, counted by the throat's own clock


def C13():
    """What the open coin turns back of light's easiest wave: little at twice the width. All of it comes home to us."""
    z = [turned_back(*k, 1.03) for k in ((2.0, 1.0, 1.828), (2.0, 1.5, 1.2), (4.0, 1.0, 1.17), (4.0, 1.9, 0.12))]
    ok = all(abs(x + y - 1) < 2e-3 for x, y in z) and z[0][0] > 0.4 and max(x[0] for x in z[1:]) < 0.01
    return ok, "24 GeV: 1.41 wide %.3f at first, %.4f later; 2 wide %.4f, %.4f" % tuple(x[0] for x in z)


CHECKS = {f.__name__: f for f in (C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12, C13)}


def runaway(a2, m1, m2, eta=1.0):
    """e-folds a clock (of r_h) of a small change of the thin throat's width, at light's own stiffness (L9, READ)"""
    q1, q2 = q(m1, a2), q(m2, a2)
    c, g = q1 + q2, 1 / q1 + 1 / q2
    bend = sum(-3 * (1 - k * k) / k - (1 - k * k)**2 / k**3 for k in (q1, q2))
    return math.sqrt(max((-(g - 2 * c) * (2 + 3 * eta) - bend) / g, 0)) / math.sqrt(a2)


def report():
    print("least width, in mouths of E, both sides E before; W = 0.8, 1, 1.5:")
    for b in (0, 0.3, 0.7, 1.0, 2.0):
        print("  hand of the holder %.1f: %s" % (b, ", ".join("%.3f" % least_width(W, b) for W in (0.8, 1, 1.5))))
    for h in (1e-17, 1e-3, 0.1):
        print("  a^2 wider by %.0e: first face after %.1e (soft, 0.7) or %.1e (sharp) of E" % (h, 1.4 * math.sqrt(h), h))
    for k, T in WRITES.items():
        t = one_face_life(T)
        pull = 1 / QUANTA / 1.4
        print("  one face, %-15s lasts %.1e clocks, %.1e of the README; one quantum's pull %.1e" % (k, t, t / T, pull))
        print("      by a holder that bends as the root (the record's): %.1e" % (1.5 * 63.6 * math.sqrt(T))**(2 / 3))
    for a2, m1, W in ((1.0, 0.0, 1.0), (2.0, 1.0, 1.0), (1.8, 1.0, .8), (2.5, 1.0, 1.5), (4.0, 1.0, 1.0)):
        m2 = theirs_before(m1, W, a2)
        z = carry(a2 * (1 + 1e-9), m1, m2 * (1 - 1e-6), W)
        q1, q2 = q(m1, a2), q(m2, a2)
        blue = sum(1 for s in np.linspace(0, 1, 20001)[:-1] if (q1 + q2) / q(m1 + s * W, a2) - 1 > 10) / 20000
        top = 0.707 / math.sqrt(max(m2, a2 / 2)), math.sqrt(2 / a2)
        print("  a = %.3f, ours %.1f, W %.1f: theirs before %.3f; colour first %.2f, last %.3g; over tenfold %.3f; hill "
              "top %.2f to %.2f units; runs off at %.2f a clock" % (math.sqrt(a2), m1, W, m2, q2 / q1, z[4], blue, *top,
                                                                    runaway(a2 * 1.02, m1, m2)))
    for T in (100, 400):
        for a2, m2 in ((2.0, 1.83), (1.94, 1.83), (1.8, 1.6), (4.0, 1.2)):
            z = coin(T, a2, 1.0, m2)
            print("  T = %d, a^2 = %.2f:" % (T, a2),
                  {k: (v if isinstance(v, str) or v is None else round(float(v), 4)) for k, v in z.items()})
    print("  rounds to bring all over at 7 in 100 back: %.0f" % (math.log(QUANTA) / -math.log(0.07)))
    fall = 1 - math.sqrt(0.5)
    print("  a charge resting in the throat of a = 1.41: gives up %.0f TeV; all %.2f J" % (
        fall * POLE, fall * POLE * 1.602e-7 * NEED))
    print("  charges for both planes: %.0f (alike in size) to %.0f (need grows with the width)" % (
        NEED * math.sqrt(2), NEED * 2))


def selftest():
    good = 0
    for k, fn in CHECKS.items():
        ok, what = fn()
        good += ok
        print("%-4s %s  %s  [%s]" % (k, "ok  " if ok else "FAIL", fn.__doc__.split("\n")[0], what))
    print("%d of %d checks pass" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    global MUT
    caught = 0
    for k, fn in CHECKS.items():
        MUT = k
        try:
            ok = fn()[0]
        except Exception:
            ok = False
        caught += not ok
        print("%-4s mutant %s" % (k, "caught" if not ok else "SURVIVES"))
    MUT = None
    print("%d of %d mutants caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report()
