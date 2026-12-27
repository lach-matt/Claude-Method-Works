#!/usr/bin/env python3
"""open_bounce_761.py -- item 761, lot "bounce" (O001, O012, O018, O020, O025, O027): the quantum bounce, and whether its turn
could sit at the throat of the coin (for item 760).

Units: lengths in r_h (radius of a hole of the README's energy E), weights in E, five dimensions, round.  a = the least
sphere, a2 = a^2.  The shape is the mean shape of row QB (BOUNCE-PROOF L6), k sharp, bulk constant nought:
  ds2 = -(N^2/xi) dt^2 + (xi/Y) dz^2 + Y dS3,  Y = a2 F(x),  gate f = -xi/Y = 1 - (m1 p + m2 (1-p))/Y,  p = erfc(x)/2,
x the clock's reading in its own widths.  Push clock: F = 1F1(-1/4,1/2,-x^2).  Newton: F = e^-x2 + sqrt(pi) x erf x.
COMPUTED HERE (own code, nothing of the record imported):
  Q1  exact  what light meets below nought on this shape is -3 r''/r and holds neither weight.  Summed over the sphere:
             4 sqrt2 a^2 E (Newton clock), 4.59 a^2 E (push clock); the least any shape needs is 4 a^2 E (736).
  Q2  the wave itself, with UNLIKE weights on its two sides: at the throat only their sum counts.
  Q3  no face for ours 0, theirs E (and all the way to ours E, theirs 0) from a = 0.83 or 0.79 on; like sides 0.71.
  Q4  light on our plane (l = 1) through that throat at a = 1: share over in one try, by colour.  Clocks agree far off.
  Q5  exact  lines through the throat raise the gate by sqrt2 c/a^4, and don't touch Q1.
  Q6  numbers: how far such a place is from natural; the spread of the constant it needs, on both clocks; where the
             turn would lie if the spread is what 734 thinks the Earth's orbit has left.
  Q7  exact  the amount lost at r = 0 is the same with and without a hole; there the clock is a time only if the weight
             is above nought.
  Q8  laws local in the bend: the share of the need they give at a throat, smooth or l5 thin; Gauss-Bonnet exact.
  Q9  effects that pile up with time, q = l5^(2-b) (bend) t^b: when q = 1.
  Q10 two places: no signal between them and nothing lost in all => a joint of its own at each (theorem READ).
  Q11 faces when the two weights are unlike and the turn is deep: two, no third.
  Q12 the large hole, taken as a string: the 5D law becomes the 4D one exactly; unlike bends don't stop the turn; where
             "large" begins; what doesn't fit down the walls.
  Q13 slopes along the line against the fall: at QB's turn, and at a throat as wide as the mouth.
  Q14 exact  how sharp such a throat is: its least size is the wave's own blur.
READ in the record: N = 2.5e28 bits, writes, l5 and mouths (736, 734), natural place 0.27 to 1 (L13), the ratio of the
  slopes k^2 r^6/4 (755 A4), Earth's figures (LAW-734 F8), README's colours 23.2 GeV = one unit (758).
READ in print: 2509.18273 pp. 2-5; 1407.0989 p. 4; quant-ph/0102043 p. 18 (Theorem 7).
ASSUMED: the mean shape taken past the mouth; one cell for a whole write; the joint keeps the weights' sum (732).
Run: python3 open_bounce_761.py [--selftest | --mutants]     (some 15 s each; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import erf, erfc, gamma, hyp1f1

sys.dont_write_bytecode = True
SPI, B = math.sqrt(math.pi), math.sqrt(math.pi) / gamma(.75)
N_BITS, LN2 = 2.5e28, math.log(2)
RL5 = (4 * N_BITS * LN2 / (2 * math.pi ** 2)) ** (1 / 3)                        # the mouth in l5
CC, HB, LP2 = 2.99792458e8, 1.054571817e-34, 2.6121e-70
ENDS = {"small l": (0.667e-9, 8.5e-18, 600.0), "large l": (10.607e-6, 2.1e-16, 64800.0)}
WRITES, UNIT = (4e25, 9e28), 1.035                                       # UNIT: README's colour, 758 (its W1)


def size(x, clock):
    """F and dr/dlambda (r in a); lambda the ray's own length"""
    x = np.asarray(x, float)
    if clock == "newton":
        return np.exp(-x * x) + SPI * x * erf(x), erf(x)
    z = x * x; far = np.abs(x) > 25; F = np.empty_like(x); G = np.empty_like(x)
    F[~far] = hyp1f1(-.25, .5, -z[~far]); G[~far] = x[~far] * hyp1f1(.75, 1.5, -z[~far])
    zb, s = z[far], np.sign(x[far])
    F[far] = B * zb ** .25 * (1 - 1 / (16 * zb)); G[far] = s * B * (.5 * zb ** -.25 + (3 / 32) * zb ** -1.25)
    return F, F * G * 2 / B ** 2


def gate(x, a2, m1, m2, clock):
    p = erfc(x) / 2
    return 1 - (m1 * p + m2 * (1 - p)) / (a2 * size(x, clock)[0])


def need(clock):
    """sum over the sphere and along the ray, in a^2 E: 2 int r^2 dr'"""
    x = np.sinh(np.linspace(0, math.asinh(4e3), 400001)); F, rp = size(x, clock)
    return 2 * 2 * np.trapezoid(F, rp)


def q1(mut):
    t, z, c, d, e = sp.symbols("t z c d e"); xi, Y, N = [sp.Function(s)(t) for s in ("xi", "Y", "N")]
    X = [t, z, c, d, e]; s2, s3 = sp.sin(c) ** 2, sp.sin(d) ** 2
    g = sp.diag(-N ** 2 / xi, xi / Y, Y, Y * s2, Y * s2 * s3); gi = g.inv()
    Gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in [i]) / 2
             for k in range(5)] for j in range(5)] for i in range(5)]

    def ric(j, k):
        return sum(sp.diff(Gam[i][j][k], X[i]) - sp.diff(Gam[i][j][i], X[k]) + sum(
            Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(5)) for i in range(5))
    kt, kz = sp.sqrt(Y) / N, Y / xi                                            # a ray: g kt^2 + g kz^2 = 0, xi/Y kz = 1
    null = sp.simplify(g[0, 0] * kt ** 2 + g[1, 1] * kz ** 2)
    rkk = ric(0, 0) * kt ** 2 + ric(1, 1) * kz ** 2 + 2 * ric(0, 1) * kt * kz
    r = sp.sqrt(Y); rl = kt * sp.diff(r, t); want = -3 * kt * sp.diff(rl, t) / r
    ok = null == 0 and sp.simplify(rkk - want) == 0
    n, p = need("newton"), need("push")
    # any shape: dr' adds up to 2 and r >= a, so 2 int r^2 dr' >= 4
    goal = 4 * math.sqrt(2) if not mut else 4.0
    return ok and abs(n - goal) < 1e-3 and 4 < p < 4.7, "R_kk = -3 r''/r, no xi in it; need %.3f a^2 E (Newton), %.3f " \
        "a^2 E (push); the least of all shapes 4" % (n, p)


def wave(T, m1, m2, a2=1.0, kc=3.0, sk=.02, c=0.0):
    """<xi>, <Y>, <1/Y> at the clock's reading T from the wave itself (push clock).  The wave at fixed Y, k:
    a(|k|) exp(i theta) exp(-i 9 (Y + c/Y)/k) exp(-s^2 (T + 3Y^2/2k)^2/2), theta = -m1 k (k > 0), -m2 k (k < 0)."""
    s = 2 / (a2 * B) ** 2; k = np.linspace(kc - 6 * sk, kc + 6 * sk, 801); Y = np.linspace(1e-4, 9 * a2, 6001)
    KK, YY = np.meshgrid(k, Y, indexing="ij"); tot = 0; xi = 0; ym = 0; yi = 0
    for sg, m in ((1, m1), (-1, m2)):
        kk = sg * KK; amp = np.exp(-(KK - kc) ** 2 / (4 * sk ** 2)) * np.exp(
            -s ** 2 * (T + 3 * YY ** 2 / (2 * kk)) ** 2 / 2)
        ph = np.exp(1j * (-m * kk - 9 * (YY + c / YY) / kk)); psi = amp * ph
        dk = np.gradient(psi, k, axis=0) * sg; w = 6 * YY; P = np.abs(psi) ** 2
        tot += np.trapezoid(np.trapezoid(P * w, k, axis=0), Y)
        ym += np.trapezoid(np.trapezoid(P * w * YY, k, axis=0), Y)
        yi += np.trapezoid(np.trapezoid(P * w / YY, k, axis=0), Y)
        xi += np.trapezoid(np.trapezoid((np.conj(psi) * 1j * dk).real * w, k, axis=0), Y)
    return xi / tot, ym / tot, yi / tot


def q2(mut):
    rows = []; ok = True; s = 2 / B ** 2
    for m1, m2 in ((0., 1.), (.5, .5), (1., 0.)):
        for x in (0., .6, -.6):
            xi, Y, _ = wave(x / s, m1, m2 if not mut else -m2)
            p = erfc(x) / 2; ok &= abs(xi - (m1 * p + m2 * (1 - p) - Y)) < 6e-3
            if x == 0:
                rows.append("%.3f" % (-xi / Y))
    return ok and len(set(rows)) == 1, "gate at the throat, a = 1, for (0,1), (1/2,1/2), (1,0): %s" % ", ".join(rows)


def least(m1, m2, clock):
    x = np.linspace(-9, 9, 6001)
    return math.sqrt(brentq(lambda a2: gate(x, a2, m1, m2, clock).min(), .3, 4))


def q3(mut):
    rows = {(m, c): least(*m, c) for c in ("push", "newton") for m in ((0, 1), (.5, .5), (1, 1))}
    x = np.linspace(-9, 9, 6001); a2 = 1.0 if not mut else .6
    low = [min(gate(x, a2, s, 1 - s, c).min() for s in np.linspace(0, 1, 41)) for c in ("push", "newton")]
    ok = abs(rows[(0, 1), "push"] - .830) < 2e-3 and abs(rows[(0, 1), "newton"] - .786) < 2e-3
    X = np.array([-3e5, 0., 3e5]); F, rp = size(X, "newton")                   # weight inside a sphere: r^2 (1 - f r'^2)
    inside = F * (1 - gate(X, 1.0, .25, .75, "newton") * rp ** 2)
    ok &= bool(np.allclose(inside, [.25, 1.0, .75], atol=1e-3))                # so what is between them adds up to -1 E
    ok &= abs(rows[(.5, .5), "push"] ** 2 - .5) < 1e-6 and abs(rows[(1, 1), "newton"] - 1) < 1e-6 and min(low) > .3
    return ok, "no face from a = %.3f, %.3f (0 and E), %.3f (half and half), %.3f (E and E); at a = 1 all through the " \
        "passage the lowest gate is %.2f, %.2f; weight inside a sphere at far, throat, far %.2f, %.2f, %.2f" % (
            rows[(0, 1), "push"], rows[(0, 1), "newton"], rows[(.5, .5), "push"],
            rows[(1, 1), "push"], *low, *inside)


def through(w, a2, m1, m2, clock, hill=2.0):
    """share of light's first wave on our plane that gets over in one try, and the share that comes home"""
    R = max(30., 60 / w); xm = (R * R / a2 / B) ** 2 if clock == "push" else R * R / a2 / SPI
    x = np.sinh(np.linspace(0, math.asinh(1.02 * xm), 12001)); F = size(x, clock)[0]
    lx = math.sqrt(a2) * (B * B / 4 * F ** -1.5 if clock == "push" else SPI / 2 * F ** -.5)
    lam = cumulative_simpson(lx, x=x, initial=0); L = lam[-1]
    ll = np.concatenate([-lam[1:][::-1], lam])
    Y = CubicSpline(ll, np.concatenate([(a2 * F)[1:][::-1], a2 * F]))
    p = CubicSpline(ll, np.concatenate([erfc(-x[1:][::-1]) / 2, erfc(x) / 2]))

    def rhs(l, v):
        f = 1 - (m1 * p(l) + m2 * (1 - p(l))) / Y(l)
        return [v[1] / f, (f * hill / Y(l) - w * w) * v[0] / f]
    r = math.sqrt(float(Y(L))); q = 1 + 1j / (w * r); d = 1j * w * q - 1j / (w * r * r)
    s = solve_ivp(rhs, (L, -L), np.array([q, d], complex), method="DOP853", rtol=1e-7, atol=1e-9).y[:, -1]
    A = np.linalg.solve(np.array([[np.conj(q), q], [-np.conj(d), -d]]), s)
    return 1 / abs(A[0]) ** 2, abs(A[1] / A[0]) ** 2


def q4(mut):
    out = {}; ok = True
    for c in ("push", "newton"):
        for w in (UNIT, 2 * UNIT):
            for m in ((0, 1), (.5, .5)):
                t, r = through(w, 1.0, *m, c, 2.0 if not mut else 6.0); ok &= abs(t + r - 1) < 2e-3; out[c, w, m] = t
    ok &= .5 < min(v for k, v in out.items() if k[1] == UNIT) and min(v for k, v in out.items() if k[1] > UNIT) > .98
    x = np.array([-60., 60.]); far = gate(x, 1., 0, 1, "newton"); ok &= bool(np.all(np.abs(far - 1) < .02))
    return ok, "a = 1, over in one try: one unit of colour %s; two units %s; gate 1 far off on both sides" % (
        "/".join("%.2f" % v for k, v in out.items() if k[1] == UNIT),
        "/".join("%.3f" % v for k, v in out.items() if k[1] > UNIT))


def q5(mut):
    c = .2; xi, Y, yi = wave(0., .5, .5, c=c); exact = float(gamma(.25) * gamma(.75) / math.pi)
    plus = -xi / Y - (1 - .5 / Y); goal = (math.sqrt(2) if not mut else 1.0) * c / Y ** 2
    return abs(exact - math.sqrt(2)) < 1e-12 and abs(plus / goal - 1) < .02, \
        "gate(throat) = 1 - (m1+m2)/2a^2 + sqrt2 c/a^4; by the wave the lines add %.4f, by the rule %.4f" % (plus, goal)


def numbers():
    out = {}; eps = 72 ** .25 / RL5
    out["bend at the throat, l5 units"] = xh = math.sqrt(72) / RL5 ** 2
    out["natural/that"] = .27 / xh
    nc, lc = 8 / (3 * math.pi ** 1.5 * 72 ** .25), 4 * math.sqrt(2) / 3 * gamma(.75) ** 2 / math.pi ** 2
    v, M, kT, age = 2.98e4, 5.97e24, 4.0e-21, 1.43e17
    out["Earth"] = HB / (v * math.sqrt(M * kT) * age)
    for name, (ell, rh, sec) in ENDS.items():
        cell = sec * CC / rh; l5 = (LP2 * ell) ** (1 / 3)
        w1 = nc / (cell * RL5 ** 2)                                # spread of w for the natural place, x_b = 1
        lam = lc / (cell * RL5 ** 3) / (6 * (l5 / ell) ** 2)                   # the same for the push's clock, of Lambda
        out[name] = dict(natural=w1, throat=w1 * eps, push_natural=lam, push_throat=lam * eps ** 2,
                         earth_a=math.sqrt(w1 * eps / out["Earth"]))
    return out


def q6(mut):
    n = numbers(); s, g = n["small l"], n["large l"]; f = 1 if not mut else 1e3
    ok = abs(n["natural/that"] * f / 7.3e16 - 1) < .05 and abs(s["natural"] / 3.4e-48 - 1) < .03
    ok &= 5e-57 < s["throat"] < 8e-57 and 1e-57 < g["throat"] < 2e-57 and 2.5 < g["earth_a"] < s["earth_a"] < 7
    return ok, "the bend at a = 1 is %.1e, natural 0.27 to 1: off by %.0e; spread of (1/G5)^2 for a turn there %.1e, " \
        "%.1e (natural place %.1e, %.1e); of the bulk's constant %.0e, %.0e; at the spread the Earth leaves, " \
        "%.1e, a = %.1f, %.1f" % (
            n["bend at the throat, l5 units"], n["natural/that"], s["throat"], g["throat"], s["natural"],
            g["natural"], s["push_throat"], g["push_throat"], n["Earth"], s["earth_a"], g["earth_a"])


def q7(mut):
    lost = []
    for m in (1.0, 0.0):                                                       # the falling part alone, by the wave
        s = 2 / B ** 2; Y = np.linspace(1e-4, 14, 40001); k = 3.0
        amt = [np.trapezoid(6 * Y * np.abs(np.exp(1j * (-m * k - 9 * Y / k)) * np.exp(
            -s ** 2 * (T + 3 * Y ** 2 / (2 * k)) ** 2 / 2)) ** 2, Y) for T in (-6 / s, 0., 3 / s)]
        lost.append([a / amt[0] for a in amt])
    same = np.allclose(lost[0], lost[1], atol=1e-12) and abs(lost[0][1] - .5) < 1e-3 and lost[0][2] < 1e-4
    mu, r = sp.symbols("mu r", positive=True); xi = lambda m: m - r ** 2       # xi > 0: the clock runs in time
    near = [sp.limit(xi(m), r, 0, "+") > 0 if m != 0 else False for m in (mu, sp.Integer(0))]
    flat_len = all(float(xi(0).subs(r, v)) < 0 for v in (1e-3, 1, 5))
    ok = same and near[0] is sp.true and flat_len
    return ok if not mut else near[1] is sp.true, "amount left before, at, after r = 0: %s with a hole, %s with none; " \
        "at r = 0 the clock is a time only where the weight is above nought" % tuple(
            "/".join("%.2f" % v for v in row) for row in lost)


def q8(mut):
    share = lambda n, thick: (1 / (RL5 * thick)) ** (n - 1)                    # thick in l5; bend 1/(a thick)
    smooth, thin = [share(n, RL5) for n in (2, 3)], [share(n, 1.0) for n in (2, 3)]
    q1_, q2_, al = sp.symbols("q1 q2 al"); P = lambda q: q + 4 * al * (q - q ** 3 / 3)     # a = 1; Gauss-Bonnet's jump
    fac = sp.factor(P(q1_) + P(q2_)); want = (q1_ + q2_) * (1 + 4 * al * (1 - (q1_ ** 2 - q1_ * q2_ + q2_ ** 2) / 3))
    ok = sp.expand(fac - want) == 0
    root = sp.solve(1 + 4 * al * (1 - (q1_ ** 2 - q1_ * q2_ + q2_ ** 2) / 3), al)[0]
    val = float(root.subs({q1_: 0.7, q2_: 0.7})); far = -val * RL5 ** 2         # in l5^2
    big = max(smooth + thin) if not mut else 1.0
    return ok and big < 1e-9 and 1e17 < far < 1e19, "share of the need at natural strength: smooth %.0e, %.0e; " \
        "l5 thin %.0e, %.0e at the most; Gauss-Bonnet needs -%.0e l5^2" % (*smooth, *thin, far)


def q9(mut):
    t = {b: RL5 ** ((2 - b) / b) if not mut else RL5 ** (2 - b) for b in (.5, 1., 2.)}
    return abs(math.log10(t[1.]) - 9.2) < .1 and WRITES[0] < t[.5] < WRITES[1] and t[2.] == 1, \
        "q = 1 after %.1e, %.1e, %.0f clocks for b = 1/2, 1, 2; a write is %.0e to %.0e" % (t[.5], t[1.], t[2.], *WRITES)


def signal(U, d):
    """how much the second place's doing changes the first: largest change over a set of inputs"""
    rng = np.random.default_rng(3); big = 0
    for _ in range(40):
        v = rng.normal(size=(3, d)) + 1j * rng.normal(size=(3, d)); v /= np.linalg.norm(v, axis=1)[:, None]
        rho = []
        for b in v[1:]:
            out = (U @ np.kron(v[0], b)).reshape(d, d); rho.append(out @ out.conj().T)
        big = max(big, np.abs(rho[0] - rho[1]).max())
    return big


def q10(mut):
    rng = np.random.default_rng(5); d = 3
    un = lambda n: np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    turn = lambda U: U.reshape(d, d, d, d).transpose(0, 2, 1, 3).reshape(d * d, d * d)
    rank = lambda U: int((np.linalg.svd(turn(U))[1] > 1e-9).sum())
    prod, whole = np.kron(un(d), un(d)), un(d * d)
    k = np.arange(1, d + 1); one = np.diag(np.exp(1j * .7 * np.add.outer(k, k).ravel() ** 2))     # one rule for the sum
    if mut:
        prod = whole
    one_shift = max(signal(H @ one @ H.conj().T, d) for H in [np.kron(un(d), un(d))])
    # each place alone: if n1 n2 = 1 and neither can grow, both are 1
    n = np.linspace(.5, 1, 51); both = [(x, y) for x in n for y in n if abs(x * y - 1) < 1e-12]
    ok = rank(prod) == 1 and signal(prod, d) < 1e-12 and rank(whole) > 1 and signal(whole, d) > 1e-2
    ok &= rank(one) > 1 and one_shift > 1e-2 and both == [(1.0, 1.0)]
    return ok, "a joint of its own at each place: signal %.0e; one for both: %.2f; one rule for the sum: %.2f" % (
        signal(prod, d), signal(whole, d), one_shift)


def faces(m2, eps, x, F):
    p = erfc(x) / 2; xi = p + m2 * (1 - p) - eps * F                           # weights 1 and m2, least sphere^2 = eps
    return int((np.diff(np.sign(xi)) != 0).sum())


def q11(mut):
    x = np.sinh(np.linspace(-14.5, 14.5, 200002)); ok = True; deep = []; seen = set()
    F = size(x, "newton")[0]
    for m2 in (1., .3, .01):
        for eps in ((1e-2, 1e-3) if not mut else (.9, 1.2)):
            deep.append(faces(m2, eps * m2, x, F) if not mut else faces(m2, eps, x, F))
    for m2 in np.linspace(0, 1, 26):                                           # any depth, any second weight
        for eps in np.geomspace(1e-4, 3, 40):
            seen.add(faces(m2, eps, x, F))
    ok = set(deep) == {2} and seen == {0, 2}
    return ok, "deep turn, weights 1 to 1, 0.3, 0.01: %s faces; 1,040 pairs of weight and width: never but %s" % (
        deep, sorted(seen))


def q12(mut):
    t, z, c, d, y = sp.symbols("t z c d y"); l = sp.symbols("l", positive=True); xi, et, N = [
        sp.Function(s)(t) for s in ("xi", "eta", "N")]
    g4 = sp.diag(-N ** 2 * et / xi, xi / et, et ** 2, et ** 2 * sp.sin(c) ** 2)

    def scalar(g, X):
        n = len(X); gi = g.inv()
        G = [[[gi[i, i] * (sp.diff(g[i, j], X[k]) + sp.diff(g[i, k], X[j]) - sp.diff(g[j, k], X[i])) / 2
               for k in range(n)] for j in range(n)] for i in range(n)]
        return sum(gi[j, j] * sum(sp.diff(G[i][j][j], X[i]) - sp.diff(G[i][j][i], X[j]) + sum(
            G[i][i][m] * G[m][j][j] - G[i][j][m] * G[m][j][i] for m in range(n)) for i in range(n)) for j in range(n))
    X4 = [t, z, c, d]; W = sp.exp(-2 * y / l); g5 = sp.diag(*[W * g4[i, i] for i in range(4)], 1)
    r4 = scalar(g4, X4); r5 = scalar(g5, X4 + [y])
    ok = sp.simplify(r5 - r4 / W + 20 / l ** 2) == 0
    rest = 2 * sp.integrate(W ** 2 * (-20 + 12) / l ** 2, (y, 0, sp.oo)) + 16 / l - 12 / l        # bulk, crease, push
    ok &= sp.simplify(rest) == 0
    # unlike bends: the falling part's amount goes as |alpha|^2/l1^2, the rising part's as |alpha'|^2/l2^2
    l1, l2 = 1.0, 2.0; a2 = l2 ** 2 / l1 ** 2 if not mut else 1.0
    amt = [erfc(T) / 2 / l1 ** 2 + a2 * (1 - erfc(T) / 2) / l2 ** 2 for T in (-5, -.5, 0, .5, 5)]
    ok &= max(amt) - min(amt) < 1e-12
    big = {}
    for name, (ell, _, _) in ENDS.items():
        l5 = (LP2 * ell) ** (1 / 3)
        big[name] = (2 * math.pi ** 2 * (ell / l5) ** 3 / (4 * LN2), 3 * math.pi / 8 * ell * 1.3466e27)      # bits, kg
    q12.big = big
    return ok, "string: 5D law = 4D law with G = G5/l, nothing left over; amount kept for l2 = 2 l1; 'large' from " \
        "%.0e bits, %.0e kg, or %.0e bits, %.0e kg" % (*big["small l"], *big["large l"])


def q13(mut):
    rat = lambda k, r: k * k * r ** 6 / 4 if not mut else k * k / 4
    turn = 72 ** (1 / 8) / math.sqrt(RL5)
    return rat(3, turn) < 1e-20 and rat(3, 1.) > 1, "slopes along the line against the fall, waves of 3 units: %.0e " \
        "at QB's turn, %.1f at a throat as wide as the mouth" % (rat(3, turn), rat(3, 1.))


def q14(mut):
    """the least size IS the blur: the wave only shifts along (732), so its size at the turn goes as its width"""
    out = {}; ok = True
    for c, power in (("push", 1.0), ("newton", 0.0)):                          # weight of a size Y at the turn: Y or 1
        for wid in (1.0, .1):
            Y = np.linspace(0, 12 * wid, 200001); arg = (Y / wid) ** (4 if c == "push" else 2)
            P = Y ** power * np.exp(-arg); P /= np.trapezoid(P, Y); m = np.trapezoid(P * Y, Y)
            sd = math.sqrt(np.trapezoid(P * Y * Y, Y) - m * m)
            out[c, wid] = (m, sd / m, np.trapezoid(P * (Y < m / 2), Y))
        ok &= abs(out[c, .1][0] / out[c, 1.][0] - .1) < 1e-6 and abs(out[c, .1][1] - out[c, 1.][1]) < 1e-6
    ok &= abs(out["push", 1.][1] - .425) < 2e-3 and abs(out["newton", 1.][1] - math.sqrt(math.pi / 2 - 1)) < 1e-4
    return ok if not mut else out["push", 1.][1] < .1, "the sphere at the turn is unsettled by %.0f or %.0f in 100 of " \
        "its mean; a wave a tenth as wide turns at a tenth of the size; share with its gate shut at a = 1: %.2f, " \
        "%.2f" % (
            100 * out["push", 1.][1], 100 * out["newton", 1.][1], out["push", 1.][2], out["newton", 1.][2])


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14]


def main():
    mut = "--mutants" in sys.argv; bad = 0
    for q in CHECKS:
        ok, txt = q(mut); good = (not ok) if mut else ok; bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if good else "FAIL")
        print("%-4s %s  %s" % (q.__name__.upper(), word, "" if mut else txt))
    print("%s: %d of %d" % ("mutants caught" if mut else "selftest", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
