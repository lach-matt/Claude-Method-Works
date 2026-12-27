#!/usr/bin/env python3
"""SKIN-797: is the missing skin the two faces themselves? (item 797).  Own code; numpy, scipy, sympy.

Units: the hole's radius c = 1, light speed 1, G5 = 1 unless said; a clock is 1.  Empty round hole of the bulk, five
dimensions, f = 1 - 1/r^2; the seam sits at r = a with pace q = sqrt f(a) = 1/sqrt(1 + ...), rho = its height by ruler.
exact:    S1 to S7, S12, S13, S16 (sums done by numbers or by sympy); S8 (lumps, in the limit of a small pace)
computed: S9 to S11 (lumps on the whole hole: the linear vacuum law, one harmonic of the three-sphere at a time)
estimate: S14, S15, and the use of S10 for a write (how small a first ripple is)
READ:     c = 1.52e9 least lengths, N = 2.5e28 bits, writes 3.7e25, 2.2e28, 9.3e28 clocks, c = 8.5e-18 or 2.1e-16 m
          (record); the lines' share of the price (OPEN-CHARGES-761, NEAR-793); eq. 6 of 2612.23158
assumed:  Einstein's law in the bulk, a thin seam alike from both sides, nothing else at it
Closed here: how shares are found or read; coupled sides; states of light that keep a face quiet.
Run: --selftest (one line a check), --mutants (each check with one thing broken must fail), or no argument (both).
"""
import cmath
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

PI = math.pi
CL5 = 1.52e9                                    # c in least lengths
G5 = CL5**-3                                    # G5 when c = 1
NATS = 2 * PI**2 / (4 * G5)
WR = (3.7e25, 2.2e28, 9.3e28)
SIZE = (8.5e-18, 2.1e-16)
LIGHT = 2.998e8
E1 = 3 * PI / 8                                 # the hole's weight times G5
A3 = 2 * PI**2                                  # the unit three-sphere


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def size(q):
    return 1 / math.sqrt(1 - q * q)


def standin(r, m=1.0, D=5):
    """what stands in for all that lies behind r, for those outside (G = 1): weight and push for each volume"""
    n = D - 2
    f = 1 - m / r ** (D - 3)
    fp = (D - 3) * m / r ** (D - 2)
    s = math.sqrt(f)
    return -n * s / r / (8 * PI), (fp / (2 * s) + (n - 1) * s / r) / (8 * PI)


def s1(mut=False):
    """the joining law is the sum of the two stand-ins, whatever the two sides are"""
    worst = 0
    for D, a, m1, m2 in ((5, 1.2, 1.0, 1.0), (5, 1.05, 1.0, 0.4), (4, 1.5, 1.0, -0.7), (7, 1.01, 1.0, 0.9)):
        n, w = D - 2, 1e-7
        S = [math.sqrt(1 - m / a ** (D - 3)) for m in (m1, m2)]
        L = [(D - 3) * m / a ** (D - 2) / 2 / s for m, s in zip((m1, m2), S)]      # slope of ln pace by ruler
        u = lambda x: 0.5 * (1 + math.tanh(x / w))                                 # a thick seam, w wide
        du = lambda x: 0.5 / w / math.cosh(x / w) ** 2
        r1 = lambda x: -S[1] + (S[0] + S[1]) * u(x)
        l1 = lambda x: -L[1] + (L[0] + L[1]) * u(x)
        en = lambda x: n * ((n - 1) / 2 * (1 - r1(x) ** 2) / a**2 - (S[0] + S[1]) * du(x) / a) / (8 * PI)
        pu = lambda x: ((L[0] + L[1]) * du(x) + l1(x) ** 2 + (n - 1) * l1(x) * r1(x) / a + (n - 1) * (S[0] + S[1])
                        * du(x) / a + (n - 1) * (n - 2) / 2 * (r1(x) ** 2 - 1) / a**2) / (8 * PI)
        got = [quad(g, -15 * w, 15 * w, points=[0], limit=200)[0] for g in (en, pu)]
        t1, t2 = standin(a, m1, D), standin(a, m2, D)
        want = [t1[i] + (t2[i] if not mut else t1[i]) for i in (0, 1)]
        worst = max(worst, *(abs(g / h - 1) for g, h in zip(got, want)))
    return worst < 1e-4, "seams in 4, 5 and 7 dimensions, unlike weights too: Einstein's law through a thick seam " \
        "gives the sum of the two stand-ins to %.0e" % worst


def edge(a, Na, b=3.0, Nb=0.9):
    """the law's edge terms for the still outside between a and b, for each unit of far time"""
    z = (Na / Nb) ** 2                          # f(a)/f(b)
    m = (1 - z) / (1 / a**2 - z / b**2)
    f = lambda r: 1 - m / r**2
    lam = Nb / math.sqrt(f(b))
    K = lambda r: lam * A3 * r**3 * (m / r**3 + 3 * f(r) / r)                       # pace x area x bend
    return (K(b) - K(a)) / (8 * PI), m


def s2(mut=False):
    """who may vary what: the edge terms varied by the clocks and by the size at the edge"""
    a, h = 1.05, 1e-5
    Na = 0.9 * math.sqrt((1 - 1 / a**2) / (1 - 1 / 9.0))
    dN = (edge(a, Na + h * Na)[0] - edge(a, Na - h * Na)[0]) / (2 * h * Na)
    da = (edge(a + h, Na)[0] - edge(a - h, Na)[0]) / (2 * h)
    e, p = standin(a)
    A = A3 * a**3
    ok = near(dN, e * A * (1 if not mut else 2), 1e-6) and near(da, -3 * Na * A * p / a, 1e-6) \
        and near(edge(a, Na)[1], 1, 1e-9)
    return ok, "by the clocks: the stand-in's weight (%.5f); by the size: its push (%.4f).  Size free: the push must " \
        "be paid.  Size given: only the weight is asked for, and the push comes of itself" % (dN, da)


def s3(mut=False):
    """heat times bits"""
    out = []
    for D in (4, 5, 8):                          # a seam whose sideways bend is nought, pull g by its own clocks
        g = 7.3
        out.append(2 * g / (8 * PI) / (2 * (g / (2 * PI)) / (4 if not mut else 3)))
    q = 0.4
    a = size(q)
    ratio = standin(a)[1] / (1 / (2 * PI * q) / 4)
    law = 2 / a - 1 / a**3
    E = lambda a, h: -3 * PI / 4 * a * math.sqrt(a * a - h * h)                     # the stand-in's weight, hole h
    d = 1e-6
    first = (E(a, 1 + d) - E(a, 1 - d)) / (2 * d) / (1 / (2 * PI * q) * 6 * PI**2 / 4)
    work = -(E(a + d, 1) - E(a - d, 1)) / (2 * d) / (standin(a)[1] * A3 * 3 * a * a)
    share = (1 / (2 * PI)) * (A3 / 4) / E1
    ok = all(near(x, 1, 1e-12) for x in out) and near(ratio, law, 1e-12) and near(first, 1, 1e-6) \
        and near(work, 1, 1e-6) and near(share, 2 / 3, 1e-12)
    return ok, "push = heat x bits, 1 to 4 G, for any pull, in any dimension, hole or not; at a height it " \
        "is (2u - u^3) times that, u = 1/a, so 1 + q^2/2; the stand-in is a body with the hole's own bits " \
        "at every height; share %.4f E, two %.4f E" % (share, 2 * share)


def s4(mut=False):
    """weight nought and a push: the size can't change, and the other way round"""
    N, R, A0, mu, T, s0, e0, a3 = sp.symbols("N R A0 mu T s0 e0 a3", positive=True)
    act = mu * (R**3 - A0) * (1 if not mut else N)                                  # 'the size is given', for dt
    weight = -sp.diff(act, N) / R**3
    push = sp.diff(act, R) * R / (3 * N * R**3)
    # stuff with as many bits on each patch at any heat: push = s0 T - e0, weight = T dp/dT - p
    p = s0 * T - e0
    w = sp.simplify(T * sp.diff(p, T) - p)
    light = a3 * T**4 / 3
    gas = sp.simplify(T * sp.diff(light, T) - light)
    ok = weight == 0 and sp.simplify(push - mu / N) == 0 and w == e0 and sp.diff(w, T) == 0 and gas == a3 * T**4
    return ok, "a law 'its size is given' makes a skin of weight 0 and any push; books: d(weight x size) = -push " \
        "d(size), so weight 0 and push > 0 mean d(size) = 0.  Same bits at any heat: weight fixed, it can hold no heat"


def s5(mut=False):
    """the amounts at one least length"""
    q = 1 / CL5
    two = 2 * NATS / math.log(2)
    sewn = 2 * (NATS / 2) / math.log(2) * (1 if not mut else 2)                      # half the ground, both faces' bits
    p = 1 / (4 * PI)                                                                 # in 1/l5^4
    T = 1 / (2 * PI)                                                                 # in 1/l5
    ok = near(sewn, NATS / math.log(2), 1e-9) and near(p, T * 0.5, 1e-12) and near(4 / 3 * CL5, 2.03e9, 0.01)
    return ok, "two outsides: %.1e bits; sewn: %.1e, one face's count.  Push %.3f, heat %.3f of the bulk's own; push " \
        "over the whole %.1e E" % (two, sewn, p, T, 4 / 3 / q)


def s6(mut=False):
    """where it can sit"""
    life = 2 * quad(lambda R: R / math.sqrt(1 - R * R), 0, 1)[0]                     # weight 0, moving: pushes nought
    q = 0.02
    a = size(q)
    e = 2 * standin(a)[0]
    back = -4 * PI / 3 * e * a * (1 if not mut else 0.5)
    own, far, ray = (e * k * A3 * a**3 / E1 / a**2 for k in (1, q, 1 / q))
    ok = near(life, 2, 1e-6) and near(back, q, 1e-9) and near(ray, -4, 1e-9) and near(own, -4 * q, 1e-9)
    return ok, "weight 0: either on the face itself, still, or it moves, pushes nothing and lasts %.3f clocks.  A " \
        "height q wants the weight -4 q E own, -4 q^2 E far, %.4f E on a ray" % (life, ray)


def rate2(q, w):
    """round shaking, own clock, growth squared; w = push gained for weight gained"""
    a = size(q)
    f, fp, fpp = q * q, 2 / a**3, -6 / a**4
    return -(fpp / 2 - fp**2 / (4 * f) + (2 + 3 * w) * (fp / (2 * a) - f / a**2))


def s7(mut=False):
    """round: runs, creeps or stands"""
    bad = 0
    for q in (0.5, 0.1, 1e-3):
        a, d = size(q), 1e-7
        de = standin(a + d * q * q)[0] - standin(a - d * q * q)[0]
        dp = standin(a + d * q * q)[1] - standin(a - d * q * q)[1]
        w = dp / de                                                                  # the stand-in's own stiffness
        bad = max(bad, abs(rate2(q, w if not mut else 1.2 * w)) * q * q)
    soft = 1e-3 * math.sqrt(rate2(1e-3, 0.3))
    law = max(abs(1e-6 * rate2(1e-3, W * 1e6) - (1 - 3 * W)) for W in (0.1, 0.3, 1.0))
    # the stand-in with its bits kept: a share dl more weight on both sides; pace against far time
    dl, q0 = 1e-10, 1e-3
    a0 = size(q0)
    R = lambda tau: math.sqrt(a0**2 + 2 * math.sqrt(dl) * tau)
    rate = lambda tau: math.sqrt(1 - 1 / R(tau) ** 2) / (1 - (1 + dl) / R(tau) ** 2)  # far time for own time
    end = 0.03
    t = quad(rate, 0, end, limit=400)[0]
    creep = (math.sqrt(1 - 1 / R(end) ** 2) - q0) / t / math.sqrt(dl)
    ok = bad < 1e-4 and near(soft, 1, 1e-3) and law < 1e-4 and near(creep, 1, 0.02)
    knock = math.sqrt(1 / (E1 / G5 / 0.6))
    return ok, "growth^2 = 1 - 3 w q^2 a clock^2: soft runs, e-fold in %.3f clocks; the stand-in's own law (its bits " \
        "kept) is in balance at every height and creeps when knocked, pace + sqrt(share) x t (%.3f), for one " \
        "quantum %.0e a clock; a full pack stands" % (1 / soft, creep, knock)


def dents(n, k1, k2_, s1_, s2_, W, s, k2):
    """lumps close to a face, pace to nought: pulls k1, k2_; s = +1 where size grows away from the seam, else -1.
    W = w q^2.  Returns the determinant whose noughts are the rates s"""
    x, h1, h2 = sp.symbols("x h1 h2")
    c = lambda k, g: (k2 - n * g * s) / (n * s * (s + k))
    a, b = c(k1, s1_) * h1, c(k2_, s2_) * h2
    e = [a + 2 * x * s1_ - b + 2 * x * s2_, h1 - 2 * x * k1 - h2 - 2 * x * k2_]
    X = -s / 2 * (a + b) - (s1_ * h1 + s2_ * h2) / 2 + x * (s1_ * k1 - s2_ * k2_)
    T = (k1 - s) * h1 / 2 + (k2_ - s) * h2 / 2 + x * (k2_**2 - k1**2)
    e.append(T + n * W * X)
    return sp.factor(sp.together(sp.Matrix([[sp.diff(q, v) for v in (x, h1, h2)] for q in e]).det()))


def bent(W, s, k):
    """the same between two outsides in five dimensions, with a bend term L = 2 q c on the seam: the two sides' shifts
    are free now, and their sum is minus the change of the seam's own clocks"""
    x, y, h1, h2 = v = sp.symbols("x y h1 h2")
    c = (k - 3 * s) / (3 * s * (s + 1))
    X = -s / 2 * c * (h1 + h2) - (h1 + h2) / 2 + (x + y) * (k / 3 + 1)
    T = (1 - s) * (h1 + h2) / 2 + (x + y) * (s**2 - 1)
    e = [c * h1 + 2 * x - c * h2 - 2 * y, h1 - 2 * x - h2 + 2 * y, x + y + h1 - 2 * x, T + 3 * W * X]
    return sp.factor(sp.together(sp.Matrix([[sp.diff(q, u) for u in v] for q in e]).det()))


def s8(mut=False):
    """lumps, the law close to the face"""
    s, W, l = sp.symbols("s W l")
    H = sp.Rational(1, 2)
    d4 = sp.numer(dents(2, H, 1, 1, -1, W, s, l * (l + 1)))                           # print: a middle, 4 dimensions
    La = (l + 2) * (l - 1) / 2
    om2 = l * (l + 1) * (W * (2 * La + 2) - H) / (2 * La + 1 - 4 * W) * (1 if not mut else 2)
    same = sp.simplify(d4.subs(s, sp.sqrt(-om2))) == 0
    k = l * (l + 2)
    two = sp.numer(dents(3, 1, 1, 1, 1, W, s, k))
    mine = sp.simplify(two / ((k + 3 * s**2) * (s**2 - 1 + W * (k + 3)))).is_number
    mid = sp.numer(dents(3, 1, 1, 1, -1, W, s, k))
    stiff = sp.simplify(sp.limit(mid / W, W, sp.oo).subs(s, k / 3)) == 0
    own = sp.numer(bent(W, s, k))
    own = sp.simplify(own / ((k + 3 * s**2) * (s**2 - 1 + W * (k + 3)))).is_number
    return same and mine and stiff and own, "print's eq. 6 comes out of my law (skin round a middle, 4 dimensions): " \
        "%s.  Round " \
        "a middle in five endless stiffness runs off at l(l+2)/3 a clock.  Between two outsides: growth^2 = " \
        "1 - w q^2 (l^2 + 2l + 3), so it holds; and the lean, growth^2 = -l(l+2)/3.  A bend term " \
        "on the seam changes neither" % same


def mat(y, s, k2):
    """the linear vacuum law for one harmonic, r = 1 + y, growth s: d/dr of (H1, H2, K), H0 = H2 + K"""
    r, z = 1 + y, y * (2 + y)
    K = np.array([k2 / (3 * s * r * r), 1 / r, -(z - 1) / (r * z)], complex)
    A = np.array([-(r * r + 1) / (r * z), r * r * s / z, 2 * r * r * s / z], complex)
    B = 2 * K + np.array([r * r * s / z, (z - 1) / (r * z) - (2 * z + 1) / (r * z), (z - 1) / (r * z)], complex)
    return np.array([A, B - K, K])


def cons(y, s, k2):
    r, z = 1 + y, y * (2 + y)
    return np.array([k2 * z + 3 * r**4 * z * s * s, s * (k2 * r**3 * z - 3 * r**5 + 9 * r**3 - 6 * r),
                     s * (-k2 * r**3 * z - 3 * r**7 * s * s + 3 * r**5)], complex)


def wave(s, l, q, fixed=False, rtol=1e-10):
    """the dent that dies off far away, followed in to the seam; far part on a path turned into the complex plane"""
    k2, r0 = l * (l + 2), 4.0
    d = -1j if fixed else s.conjugate() / abs(s)
    far = 150.0 if fixed else 45 / abs(s) + 10
    Y = lambda t: (r0 - 1) + d * t
    M, c = mat(Y(far), s, k2), cons(Y(far), s, k2)
    p, u = -s - M[2, 2], -c[2]
    v = np.array([p * c[1] - M[2, 1] * u, M[2, 0] * u - p * c[0], M[2, 0] * c[1] - M[2, 1] * c[0]])
    v = v / np.abs(v).max()
    g = lambda y: (1 + y) ** 2 / (y * (2 + y))
    v = solve_ivp(lambda t, v: d * (mat(Y(t), s, k2) @ v + s * g(Y(t)) * v), [far, 0], v, rtol=rtol, atol=1e-30,
                  method="DOP853").y[:, -1]
    v = v / np.abs(v).max()
    a = size(q)
    y1 = q * q * a * a / (1 + a)
    v = solve_ivp(lambda x, v: math.exp(x) * (mat(math.exp(x), s, k2) @ v) + s * (1 + math.exp(x)) ** 2
                  / (2 + math.exp(x)) * v, [math.log(r0 - 1), math.log(y1)], v, rtol=rtol, atol=1e-30,
                  method="DOP853").y[:, -1]
    e = cons(y1, s, k2) * v
    return a, v, mat(y1, s, k2) @ v, abs(e.sum()) / np.abs(e).sum()


def alike(s, l, q, w):
    """seam alike from both sides, skin with stiffness w: nought at a rate s"""
    a, v, dv, err = wave(complex(s), l, q)
    v, dv = v / np.abs(v).max(), dv / np.abs(v).max()
    T = -0.5 * q * (dv[1] + dv[2]) - v[1] / a**3 / q / 2 + s * v[0] / q
    X = 0.5 * q * dv[2] - q * v[1] / (2 * a)
    return ((T + 3 * (w + 2 / 3) * X) * q).real, err


def s9(mut=False):
    """lumps on the whole hole against the law of S8"""
    q, out, worst = 0.01, [], 0
    for l, W in ((2, 0.0), (2, 0.06), (3, 0.02)):
        r = brentq(lambda s: alike(s, l, q, W / q**2)[0], 0.3, 1.4, xtol=1e-6)
        law = 1 - W * (l * l + 2 * l + 3) * (1 if not mut else 1.2)
        worst = max(worst, abs(r * r - law))
        out.append("%.4f/%.4f" % (r * r, law))
    err = alike(0.7, 2, q, 0)[1]
    return worst < 2e-3 and err < 1e-7, "growth^2 on the hole / by the law: " + ", ".join(out)


def lean(l, q):
    F = lambda s: (lambda a, v, dv, e: (v[2] + q * q * a * a * (v[1] + v[2])) / v[0])(*wave(s, l, q))
    s0 = 1j * math.sqrt(l * (l + 2) / 3) * (1 - 0.8 * q * q) + 0.6 * q * q
    s1_, f0 = s0 * (1 + 1e-5), F(s0)
    for _ in range(25):
        f1 = F(s1_)
        if f1 == f0:
            break
        s0, s1_, f0 = s1_, s1_ - f1 * (s1_ - s0) / (f1 - f0), f1
        if abs(s1_ - s0) < 1e-12:
            break
    return s1_


def s10(mut=False):
    """the lean: one outside's lumps against the other's"""
    rows, ok = [], True
    for l, q in ((2, 0.1), (2, 0.01), (3, 0.01), (3, 0.005), (9, 0.01), (19, 0.01)):
        s = lean(l, q)
        g = s.real / q ** (2 if not mut else 1)
        ok = ok and 0.4 < g < 1.0 and near(s.imag, math.sqrt(l * (l + 2) / 3), 0.01)
        rows.append("%d: %.2f" % (l, g))
    q = 1 / CL5
    bear = []
    for T in WR:                                                                     # least pace that bears the stream
        e = 1e-9
        for _ in range(60):
            e = math.sqrt(2 * math.log(2 / e) / T)
        bear.append((e, e * e * T))
    seed = 1.5 * math.log(CL5)
    return ok, "it swings at sqrt(l(l+2)/3) and grows with (lobes: times q^2 a clock) %s.  At one least " \
        "length e-fold in %.0e clocks, %.0e or %.0e s; in a write %.0e to %.0e e-folds.  The stream asks q " \
        "> %.0e to %.0e, and there it grows up to %.0f to %.0f e-folds, where a quantum ripple bears %.0f" \
        % (", ".join(rows), 1 / q**2, *(z / LIGHT / q**2 for z in SIZE), WR[0] * q * q, WR[2] * q * q, bear[0][0],
           bear[2][0], bear[0][1], bear[2][1], seed)


def s11(mut=False):
    """does anything else grow?  count of growing dents in a box, by winding"""
    l, q, C = 2, 0.01, {}

    def g(s):
        if s not in C:
            a, v, dv, _ = wave(s, l, q, fixed=True, rtol=1e-8)
            C[s] = (dv[2] - v[1] / a, v[1], v[2] + (1 if not mut else -1) * q * q * a * a * (v[1] + v[2]))
        return C[s]

    def ph(i, a, b, d=0):
        w = cmath.phase(g(b)[i] / g(a)[i])
        if (abs(w) > 0.8 or abs(b - a) > 0.25) and d < 18:
            m = (a + b) / 2
            return ph(i, a, m, d + 1) + ph(i, m, b, d + 1)
        return w

    P = [complex(1e-6, 0.3), complex(0.06, 0.3), complex(0.06, 5), complex(1e-6, 5)]
    n = [round(sum(ph(i, x, y) for x, y in zip(P, P[1:] + P[:1])) / (2 * PI), 2) for i in (0, 1, 2)]
    ok = n[0] == 0 and n[1] == 0 and n[2] == 1
    real = [alike(s, 2, q, 1e9)[0] > 0 for s in (0.1, 0.5, 1, 2, 4)]
    return ok and len(set(real)) == 1, "growing dents, two lobes, faster than 1e-6 a clock: full pack %d, " \
        "pack with a bend term %d, lean %d" % tuple(n)


def s12(mut=False):
    """bits for the clocks, a bend term of the seam's own for light: the still books close"""
    bad = 0
    for q in (0.3, 0.02, 1e-3):
        a = size(q)
        L = 2 * q * a * (1 if not mut else 0.5)
        e, p = (2 * z for z in standin(a))
        eb, pb = -3 * L / (8 * PI * a * a), L / (8 * PI * a * a)
        bits = p - pb
        bad = max(bad, abs(eb / e - 1), abs(bits * 2 * PI * L - 1), abs(eb / q * A3 * a**3 / E1 / a**2 + 4))
    L = 2 / CL5
    natural = 3 / (4 * PI) / CL5**2                    # second reader, C2: a factor c/l5 was lost
    return bad < 1e-6, "with L = 2 q a: all the weight is the bend term's (-4 E on a ray), and what is left " \
        "of the push, the bits', is 1/(2 pi G5 L), heat 1/(pi L), alike for every size.  L of two least " \
        "lengths: over in %.1f clocks.  The weight wanted there is %.1e of a natural one" \
        % (2 * math.log(4 / L) - 2, natural)


def s13(mut=False):
    """what counts on a ray"""
    e, p, q, k, al = sp.symbols("e p q k al", positive=True)
    along = sp.expand(e / q**2 + p * k**2)                                           # ray with sideways part k
    straight = along.subs(k, 0)
    # empty space's own round waves with clock rate exp(w(x)): (w'' - w'^2) exp(-2w)/(12 pi) on a ray
    eps, b = 1e-3, 0.02
    w1 = lambda x: math.tanh(x / eps)
    w = lambda x: abs(x) + eps * math.log1p(math.exp(-2 * abs(x) / eps)) - eps * math.log(2)
    F = lambda g: 2 * (quad(g, 0, b, limit=400)[0] + quad(g, b, 12, limit=400)[0])
    side = -F(lambda x: w1(x) ** 2 * math.exp(-2 * w(x)))
    turn = F(lambda x: (1 - w1(x) ** 2) / eps * math.exp(-2 * w(x))) * (1 if not mut else 0)
    ok = sp.diff(straight, p) == 0 and sp.diff(along, p) == k**2 and near(turn / -side, 2, 0.01)
    return ok, "straight through, the push counts for nought; aslant it counts above nought.  Empty space's " \
        "own: the two sides -1, the turn itself %+.3f of that" % (turn / -side)


def s14(mut=False):
    """the lines"""
    # lines that run through: along the normal, the same on both sides.  Their stress jumps by nought, no charge stays
    B = 0.7
    diag = lambda b: (b * b / 2, -b * b / 2, b * b / 2)                             # weight, along, sideways
    jump = max(abs(x - y) for x, y in zip(diag(B), diag(-B)))
    # the need with lines Q: f = (1 - x)(1 - Q x), x = 1/r^2
    need = lambda Q, q: (lambda x: ((1 + Q) * x**1.5 - 2 * Q * x**2.5) / q)(brentq(
        lambda x: (1 - x) * (1 - Q * x) - q * q, 0.0, 1.0 if Q < 1 else 1 - 1e-15))
    less = [1 - need(Q, 1e-4) / need(0.0, 1e-4) for Q in (0.1, 0.5)]
    cold = need(1.0, 1e-4) * 1e-4
    top = [(1.3e-8, 2.9e9), (2e-11, 1.2e8)]
    ours = [sh * (15800 / n) ** (2 if not mut else 1) for sh, n in top]
    ok = jump == 0 and near(less[0], 0.1, 1e-3) and near(less[1], 0.5, 1e-3) and cold < 3e-4 and max(ours) < 1e-18
    return ok, "no weight, no push on the skin; the need falls by the lines' share Q, to 1e9 times less " \
        "when cold.  The strongest that last: 1e-8, 2e-11; the README's own 15,800 lines %.0e, %.0e" % tuple(ours)


def s15(mut=False):
    """bits across light's sphere (recalled local rule: spread + 4 G5 x (loss of bits outside)/area never grows)"""
    R = 1.0
    jump = 3 / R + 3 / R                                                             # spread by distance: -3/R to +3/R
    bits = jump * A3 * R**3 / 4                                                      # G5 = 1: change of slope of bits
    n = A3 / 4
    ok = near(bits / n, 6 if not mut else 3, 1e-12)
    return ok, "for light to turn there the bits shared across its sphere must peak, with a slope that " \
        "drops by %.0f N for each c: 3 N/c up, 3 N/c down" % (bits / n)


def s16(mut=False):
    """the weight"""
    q = 1e-3
    a = size(q)
    lighter = 1 - 1 / a ** (2 if not mut else 1)
    whole = 1.5 * (2 * standin(a)[1] - 2 * q / a / (4 * PI) + 0) * q * A3 * a**3 / E1     # by the still clock's law
    ok = near(lighter, q * q, 1e-6) and near(whole, 2, 1e-4)
    z = 1 / CL5
    return ok, "it weighs less than a true face of its size by q^2 of E: %.0e E at one least length.  The " \
        "push by itself counts for %.4f E, so E for each outside: the hole's whole weight" % (z * z, whole)


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]


def main():
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    bad = 0
    if "--selftest" in arg:
        for i, c in enumerate(CHECKS, 1):
            ok, txt = c()
            bad += not ok
            print("S%-2d %s  %s: %s" % (i, "ok  " if ok else "FAIL", c.__doc__.split("\n")[0], txt), flush=True)
    if "--mutants" in arg:
        for i, c in enumerate(CHECKS, 1):
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                caught = True
            bad += not caught
            print("M%-2d %s" % (i, "caught" if caught else "NOT CAUGHT"), flush=True)
    print("all good" if not bad else "%d bad" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
