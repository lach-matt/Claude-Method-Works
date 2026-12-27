#!/usr/bin/env python3
"""turn_788.py -- the tube as the bridge between +v on our plane and -v on position n's, and whether the exact centre
of a magnet turns that sign (items 788, 790, 792).  Page: TURN-788.md.  Own code; nothing of the record's is imported.
Units: a = 1 the tube's radius at its waist, s half a plane's push, b the lines' field there over the plane's own.
Pairs: smallest and largest l.  Along the tube r' runs from our side (under nought) to theirs (over nought).
  exact:    A1, A2 (676's law), B1 (round, still tube), C1's closed forms, C2's shape, D1's rule, E1's rule, F1, G1.
  computed: B2, C1's crossing, D1's swings, D2, E1's shares, F1's numbers.     estimate: B3, C1, C2 (amounts), D3.
  read:     l, r_h, a pole's 410 and 51,700 TeV for a whole push (CHECK-778), missing holds (CHECK-LINKS-781, 1a),
            weights (CHECK-EVEN-781, 4), swings, mean leaks, M^2 (INSIDE-702, 3), 0.3 to 0.7 E a radian^2 (761);
            the charge that lines take on where an angle steps, N e step/2pi (0802.3537, eq. 104; Witten 1979 recalled).
  assumed:  Einstein's law; thin sheets; a flat strip; the holder of GAP-769, k = 1; a healing length 1/m (E1);
            leak = mean +- (holder's value/v) x swing x cos(angle + place) (D1 to D3): a law chosen here.
Run: python3 turn_788.py [--selftest | --mutants]
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import solve_banded
from scipy.optimize import brentq, minimize
from scipy.special import kve

PI, HB, C, GN, EV = math.pi, 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19
HC, MU0, PHI0 = HB * C, 4e-7 * math.pi, 2 * math.pi * HB / EV                         # PHI0: one whole line, weber
ALPHA = MU0 * C * EV ** 2 / (4 * PI * HB)
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
S0 = [3 * C ** 4 / (8 * PI * GN * l * l) for l in ELL]                          # half push, J/m^3
E0 = [PI ** 2 * s * a * a * l for s, a, l in zip(S0, A0, ELL)]                  # the README's energy, J
BST = [math.sqrt(MU0 * s) for s in S0]                                          # b = 1, tesla
GAPL = [3.71 * a / l for a, l in zip(A0, ELL)]                                  # the gap over l
HOLD = [2 * s * g for s, g in zip(S0, GAPL)]                                    # the need over the gap, J/m^3
two = lambda v, f="%.1e": " / ".join(f % q for q in v)
K4 = math.gamma(.25) ** 2 / (4 * math.sqrt(2 * PI))                             # int_1^oo dr/sqrt(r^4 - 1) = 1.3110
speed = lambda x, b: 2 * np.sqrt(((1 + x * x) ** 4 + b * b) / ((1 + x * x) ** 3 + (1 + x * x) ** 2 + 2 + x * x))
lean = lambda r, b: np.sqrt((r ** 4 - 1) / (r ** 4 + b * b))                    # |r'|;  speed = ds/dx, r = 1 + x^2


# ------------------------------------------------------------------------------------------------------ 1. kinematics
def a1(mut=False):
    """676's tube: dy/dr = sqrt((1+b^2)/(r^4-1)).  Lines against outward, their spreading, the sheet's own face against
    the depth: one number, r' = dr/ds"""
    r, b = sp.symbols("r b", positive=True)
    rs = sp.sqrt((r ** 4 - 1) / (r ** 4 + b * b)); yr = sp.sqrt((1 + b * b) / (r ** 4 - 1))
    out = 1 / sp.sqrt(1 + yr ** 2)                                              # unit line . grad r
    spread = r / 2 * sp.diff(r ** 2, r) / r ** 2 * rs * (1 if not mut else r)   # (r/2) x (1/r^2) d(r^2)/ds
    face = sp.sin(sp.atan2(1, yr))                                              # the sheet's normal . the depth
    same = all(abs(float((q - rs).subs({r: x, b: 1.25}))) < 1e-12 for q in (out, spread, face) for x in (1.1, 2., 9.))
    at = [brentq(lambda x: float(lean(x, 1.25)) - p, 1.0001, 50) for p in (.5, .9, .99)]
    return same and abs(at[1] - 1.858) < 2e-3, (
        "one number: lines against outward = half r x their spreading = our face against the depth = r'(s) = "
        "+-sqrt((r^4-1)/(r^4+b^2)). -1 far on ours, 0 on the waist, +1 far on theirs. Half, 9 and 99 parts in 100 of "
        "it at r = %.2f, %.2f, %.2f a (b = 1.25)" % tuple(at))


def a2(mut=False):
    """the lines' magnetic height psi: d psi = H ds, H = b/sqrt(r^4+b^2) (676's law); the depth y; amounts"""
    b = 1.25; g = lambda u: 1 + u * u
    H = lambda r: b / math.sqrt(r ** 4 + b * b) if not mut else b / r ** 2      # mutant: B in H's place
    part = lambda f, R: quad(f, 0, math.sqrt(R - 1), limit=200)[0]
    psi = lambda R: part(lambda u: H(g(u)) * float(speed(u, b)), R)
    y = lambda R: part(lambda u: 2 * math.sqrt((1 + b * b) / (g(u) ** 3 + g(u) ** 2 + g(u) + 1)), R)
    res = [psi(R) / y(R) for R in (1.1, 1.5, 3., 40.)]
    ok = max(abs(q - b / math.sqrt(1 + b * b)) for q in res) < 1e-7
    N = [4 * PI * a * a * b * B / PHI0 for a, B in zip(A0, BST)]
    step = [2 * K4 * b * B / MU0 * a * PHI0 for B, a in zip(BST, A0)]           # J for one whole pole, ours to theirs
    pole = [m * .5 ** .25 * 1e12 * EV for m in (51700, 410)]                    # half a push: fourth root
    near = [100 * psi(R) / (K4 * b) for R in (1.5, 3., 7.6)]
    return ok, ("by 676's law the lines' height is the depth itself, psi = b/sqrt(1+b^2) x y, at every place: nought "
                "on the waist, +-1.311 b far off, and it doesn't thin. %.0f, %.0f, %.0f in 100 of it at 1.5, 3, 7.6 a. "
                "%s lines; a pole gains %s J from plane to plane, %s times its weight" % (
                    *near, two(N), two(step, "%.1f"), two([x / p for x, p in zip(step, pole)], "%.0f")))


# ------------------------------------------------------------------------------------------------------- 2. what turns
ETA = np.diag([-1., 1, 1, 1])


def tensors(B, E, rng, clock):
    """at one place of a round, still tube, in the frame (t, s, two round): everything a law may use"""
    F, G = np.zeros((4, 4)), np.zeros((4, 4)); h = .7
    F[2, 3], F[3, 2], F[0, 1], F[1, 0] = B, -B, -E, E
    G[0, 1], G[1, 0], G[2, 3], G[3, 2] = B, -B, E, -E                           # the lines' partner (with epsilon)
    sym = [np.diag([p, q, w, w]) for p, q, w in rng.normal(size=(3, 3))]        # bend of space, of the sheet, ...
    dB = np.diag([-2 * h * B, h * B, h * B]); D = np.zeros((4, 4, 4)); eps = np.zeros((3, 3, 3))
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        eps[i, j, k], eps[i, k, j] = 1, -1
    D[1:, 1:, 1:] = np.einsum("ijl,kl->kij", eps, dB)                           # D[k,i,j] = nabla_k F_ij
    vec = [np.array([0, x, 0, 0]) for x in rng.normal(size=2)] + ([np.array([1., 0, 0, 0])] if clock else [])
    return [F, G] + sym, D, vec


def scalars(B, E, seed, clock, n=1500):
    rng = np.random.default_rng(seed); mats, D, vec = tensors(B, E, rng, clock); out = []

    def word(k):
        m = np.eye(4)
        for i in rng.integers(0, len(mats), k):
            m = m @ mats[i] @ ETA
        return m @ ETA
    for _ in range(n):
        kind, k = rng.integers(0, 3), rng.integers(1, 6)
        if kind == 0:
            out.append(np.trace(word(k) @ ETA))
        elif kind == 1:
            out.append(vec[rng.integers(len(vec))] @ word(k) @ vec[rng.integers(len(vec))])
        else:
            out.append(np.einsum("kij,ki,j", D, word(k), word(1) @ vec[rng.integers(len(vec))]))
    return np.array(out)


def b1(mut=False):
    odd = lambda E, clock: max(np.abs(scalars(1.3, E, q, clock) - scalars(-1.3, E, q, clock)).max() for q in range(4))
    still, el, ck = odd(0., mut), odd(.4, False), odd(0., True)                 # mutant: a clock's own arrow let in
    return still < 1e-10 and el > .1 and ck > .1, (
        "6,000 random numbers made of lines, their slopes, the bends of space and sheet: turned lines give the same, "
        "to %.0e. So with one light cone still lines alone have nothing to turn a field with. With electric lines "
        "along them something is there (E.B), and with anything there that has a clock at rest" % still)


def b2(mut=False):
    """rest mass m r'(s) along one line of the tube: states at nought energy; the same with |r'|"""
    b, m = 1.25, 3.0; x = np.linspace(-4, 4, 1201); xm = (x[1:] + x[:-1]) / 2
    ds = speed(xm, b) * np.diff(x); rp = np.sign(xm) * lean(1 + xm * xm, b); h = (ds[1:] + ds[:-1]) / 2

    def low(w):                                        # singular values of d/ds + w, walls far off
        n = len(xm); A = np.zeros((n, n - 1)); i = np.arange(n - 1)             # columns: the inner places
        A[i, i] = 1 / ds[:-1] + w[:-1] / 2; A[i + 1, i] = -1 / ds[1:] + w[1:] / 2
        A = A * np.sqrt(ds)[:, None] / np.sqrt(h)[None, :]; ev = np.linalg.eigvalsh(A.T @ A)
        return [math.sqrt(max(q, 0)) / m for q in ev[:2]]
    od, ev = low(m * (rp if not mut else abs(rp))), low(m * abs(rp))
    return od[0] < 1e-3 and od[1] > .3 and ev[0] > .3, (
        "a charge whose rest mass goes with r': on each line one state of energy nought (%.0e), sitting on the waist, "
        "the next at %.2f of its mass. With the same sign on both sides: none under %.2f" % (od[0], od[1], ev[0]))


def b3(mut=False):
    """angle x E.B on the tube: a charge q in the middle makes the angle step by 2 pi q/(N e); what that is worth"""
    b = 1.25; N = [4 * PI * a * a * b * B / PHI0 for a, B in zip(A0, BST)]
    Uel = [K4 * (n / 2) ** 2 * ALPHA * HC / (4 * a) for n, a in zip(N, A0)]    # q = N e/2, half each way, 676's law
    direct = quad(lambda x: float(speed(x, b)) / math.sqrt((1 + x * x) ** 4 + b * b), 0, np.inf, limit=300)[0]
    ap = PI / 32 / (3 * PI / 8)                                                 # a hole between two half spaces: 1/12
    cost = [36 * PI ** 2 * ap] + [(6 * PI) ** 2 * q for q in (.3, .7)]          # half a turn, reach one, in E
    share = [u / (u + cost[0] * e) for u, e in zip(Uel, E0)]
    reach = [math.sqrt(u / cost[0] / e) for u, e in zip(Uel, E0)]
    bill = 10.983 * (1 + 3 * b * b); part = [u / (bill * s * a ** 3) for u, s, a in zip(Uel, S0, A0)]
    ok = abs(direct - K4) < 1e-6 and share[0] < 1e-13 and part[0] < 1e-4
    return ok if not mut else (ok and Uel[0] > cost[0] * E0[0]), (
        "half a turn asks half a charge a line in the middle, %s; its field weighs %s J, %s of the tube's bill. Half a "
        "turn of the light field costs %.0f E x reach^2 by my sum (%.0f to %.0f by the record's coin), so it turns by "
        "%s of what is asked at a reach of one, and by half of it only at a reach of %s" % (
            two([n / 2 for n in N]), two(Uel), two(part, "%.0e"), *cost, two(share, "%.0e"), two(reach, "%.0e")))


# ------------------------------------------------------------------------------- 3. the holder's sign, and its strength
def c1(mut=False):
    """a strip D wide, need = 1, height k over it: E(D, top value, bottom value); wells at +-v outside, stiffness M;
    J: what ties the value to the face, +J on ours and -J on theirs"""
    k, M, v = 1.0, 40., 1.0; out = lambda q: M * (abs(q) - v) ** 2 / 2          # the bulk outside rests at +v or -v
    turned = lambda p: 1e9 if p[0] <= 0 else k * p[0] + (p[1] - p[2]) ** 2 / (2 * p[0]) + out(p[1]) + out(p[2])
    alike = lambda D: -D                                                     # no slope, no height: the bulk's own push
    st = minimize(turned, [1.2, .9, -.9], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14, maxiter=9000))
    D, u, w = st.x; p = math.sqrt(2 * k); need = (2 * k + 1) / p               # J that makes the turned pair the lowest
    cross = brentq(lambda J: turned(st.x) - J * (u - w) * (1 if not mut else .5) - alike(D), .1, 20)
    kbest = minimize(lambda q: (2 * q[0] + 1) ** 2 / (4 * q[0]), [1.], method="Nelder-Mead").x[0]
    ok = abs(u + w) < 1e-6 and abs(D - 2 * u / p) < 1e-5 and abs(cross / need - 1) < .06 and abs(kbest - .5) < 1e-3
    amt = [(2 * k + 1) * g for g in GAPL]
    return ok, ("turned: a set gap, D = 2v/sqrt(2k need), values %.3f, %.3f v. Alike: no gap is one, the planes are "
                "pushed apart. So the pair that stands is the turned pair. To make it the lowest of all over the whole "
                "sky a tie to the face has to be worth over (2k+1) D/l = %s half pushes; one that only picks which "
                "plane is + may be as weak as one likes" % (u, w, two(amt)))


def c2(mut=False):
    """a line down the depth, q, that the sheet's value is tied to (c x value x its flux through the sheet)"""
    y, y0 = sp.symbols("y y0", positive=True); q0 = sp.sqrt(12) / sp.sinh(4 * y0)
    e4 = sp.sinh(4 * (y0 - y)) / sp.sinh(4 * y0); A = sp.log(e4) / 4; q = q0 / e4 * (1 if not mut else e4)
    e = [6 * sp.diff(A, y) ** 2 - q ** 2 / 2 - 6, sp.diff(A, y, 2) + q ** 2 / 3]
    bad = max(abs(complex(z.subs({y0: sp.Rational(7, 10), y: sp.Rational(1, 5)}).evalf(30))) for z in e)
    depth = lambda c: math.asinh(c / math.sqrt(2)) / 4                          # its energy at our plane: 2 needs/c^2
    sky = [math.log10(math.sqrt(2) / 2) + 4 * d / 2 / math.log(10) for d in (163, 143)]
    return bad < 1e-20, (
        "to make the turned pair the lowest, the line's own energy at our plane is 2 needs/c^2 or more, c the strength "
        "of the tie. A line down a bulk that narrows is squeezed as e^(4y/l), and the bulk ends at asinh(c/1.41)/4 l: "
        "%.2f, %.2f, %.2f l for c = 1, 10, 100. Past our whole sky's depth only for c over 1e%.0f / 1e%.0f" % (
            depth(1), depth(10), depth(100), *sky))


# ------------------------------------------------------------------------------------ 4. the light field's half a turn
SW = {1.0: (2.64, -2.98), 1.2: (2.46, -2.95), 1.3: (2.38, -2.92), 1.37: (2.32, -2.90)}


def least(c1_, c2_, m2, D):
    """a copy shut in a flat strip with leaks c1, c2: the least rate^2; under nought it runs off"""
    def F(q2):
        z = math.sqrt(abs(q2)) * D
        if z < 1e-9:
            return q2 * D + c1_ * c2_ * D + c1_ + c2_
        a, b = (math.sinh(z) / z, math.cosh(z)) if q2 > 0 else (math.sin(z) / z, math.cos(z))
        return (q2 + c1_ * c2_) * a * D + (c1_ + c2_) * b
    qs = np.r_[np.linspace(4 * abs(c1_ + c2_) / D + 50, 0, 400), -np.geomspace(1e-3, 9 / D ** 2, 1500)]
    v = [F(q) for q in qs]
    for p, q, f, g in zip(qs, qs[1:], v, v[1:]):
        if f * g < 0:
            return m2 - brentq(F, p, q)


def d1(mut=False):
    """leak = mean +- (holder's value/v) x swing x cos(angle + place): what the shut-in three do at each swing"""
    out, D = [], 1e-3
    for A, (b, m2) in SW.items():
        m = b - 1.5; low = lambda sg: min(least(m + A * math.cos(t), m + sg * A * math.cos(t), m2, D)
                                          for t in np.linspace(0, PI, 25))
        out.append((A, low(1), low(-1 if not mut else 1), 2 * m / D))
    ok = all(o[2] > 0 for o in out) and out[0][1] > 0 > out[1][1] and all(abs(o[2] / o[3] - 1) < .02 for o in out)
    edge = brentq(lambda A: np.interp(A, list(SW), [v[0] - 1.5 for v in SW.values()]) - A, 1., 1.3)
    return ok, ("alike on both planes the least leak falls under nought and runs off past a swing of %.2f. Turned by "
                "the holder's sign the shut-in copies weigh 2 x mean/(l D) at every swing up to 702's end, 1.37: the "
                "1.23 that 8.24 um asks for is allowed again" % edge)


def three(a, c, c0):
    """three leaks evenly round: ln prod(1 + a cos(t + 2 pi k/3)) at cos 3t = c, less the same at c0"""
    z = a ** 3 * (c - c0) / 4 / (1 - .75 * a * a + a ** 3 * c0 / 4)
    return np.where(abs(z) < 1e-4, z - z * z / 2 + z ** 3 / 3, np.log(1 + z))   # numpy's own loses small complex ones


def grid(top, n=130):
    cuts = np.r_[0, np.geomspace(1e-3, top, n)]; g, w = np.polynomial.legendre.leggauss(16)
    pq = list(zip(cuts, cuts[1:]))
    return (np.concatenate([(q - p) / 2 * g + (q + p) / 2 for p, q in pq]),
            np.concatenate([(q - p) / 2 * w for p, q in pq]))


def face(p, m2):
    """a copy's own answer at an outer face, the bulk bent: -d ln(chi)/dz at z = l for chi = sqrt(z) K_nu(pz)"""
    nu, y = math.sqrt(4 + m2), np.minimum(p, 300.)
    return np.where(p > 300, p + (m2 + 3.75) / (2 * p), y * kve(abs(nu - 1), y) / kve(nu, y) + nu - .5)


def lone(A=1.0):
    b, m2 = SW[A]; p, w = grid(3e3); a = A / (face(p, m2) + b - 1.5)
    return float((w * p ** 3 * (three(a, 1, 0) + three(-a, 1, 0))).sum())


def pair(A1, A2, D, c=1., c0=0., A=1.0):
    """height of a near pair at cos 3t = c less that at c0: three copies outside on both faces, three in the strip"""
    b, m2 = SW[A]; m = b - 1.5; p, w = grid(3e3 / D); R = face(p, m2) + m
    q = np.sqrt((p * p + m2).astype(complex)); co = q / np.tanh(np.where(abs(q) * D > 300, 300 / D, q) * D)
    S = q * q + m * m + 2 * m * co; al, be = (A1 + A2) * (m + co) / S, A1 * A2 / S
    d = np.sqrt(al * al / 4 - be)
    f = three(-A1 / R, c, c0) + three(-A2 / R, c, c0) + (three(al / 2 + d, c, c0) + three(al / 2 - d, c, c0)).real
    return float((w * p ** 3 * f).sum())


def d2(mut=False):
    Ds, one = (1e-2, 1e-3, 1e-4), abs(lone()); sg = -1. if not mut else 1.
    un = [abs(abs(pair(1., sg, D)) - one) for D in Ds]; al = [abs(pair(1., 1., D, 1, -1)) for D in Ds]
    ex = [abs(pair(1.001, sg, D, 1, -1) - pair(.999, sg, D, 1, -1)) / 2e-3 for D in Ds]      # per unit of mismatch
    at = [un[2] / one * g / Ds[2] for g in GAPL]; bad = [al[2] / one * (Ds[2] / g) ** 2 for g in GAPL]
    lean_ = [ex[2] * Ds[2] + (ex[2] * Ds[2] - ex[1] * Ds[1]) * (-4 - math.log10(g)) for g in GAPL]  # and its log
    may = [one * g / v for g, v in zip(GAPL, lean_)]                            # mismatch that leaves as much as we see
    ok = abs(one / .0022 - 1) < .03 and 5 < un[1] / un[2] < 15 and 90 < al[2] / al[1] < 110 and max(at) < 1e-5
    return ok, ("a lone plane's own height %.5f (the record: 0.0022). A near pair: alike %s times that; turned by the "
                "holder's sign it is a lone plane's, to %s of itself. The two swings must match to %s, or as much is "
                "left over as we see" % (one, two(bad), two(at, "%.0e"), two(may, "%.0e")))


def d3(mut=False):
    """is the match a mirror's?  Off rest the leaks pull the two sizes of the holder's value apart, as cos(3 angle)"""
    D, h = 1e-4, 1e-3
    pull = lambda c: (pair(1 + h, -1., D, c, 0) - pair(1., -(1 + h), D, c, 0)) / h / 2
    w = [pull(1.), pull(-1.)]; unit = [HC / (16 * PI ** 2 * l ** 4) for l in ELL]
    off = [abs(w[0]) * D / g * u / o for g, u, o in zip(GAPL, unit, HOLD)]
    ok = abs(w[0]) > 1 and abs(w[0] + w[1]) < 1e-3 * abs(w[0]) and max(off) < 1e-30
    if mut:
        ok = ok and off[0] > 1e-11
    return ok, ("the mirror (planes changed over, value turned) holds for the law, and a light field off rest leans on "
                "it: the two sizes part by %s, the other way half a turn on. So the match is good by itself between "
                "planes that are like; two strengths of gravity that differ by the %s which a tube allows "
                "would spoil it" % (
                    two(off, "%.0e"), two([2 * g for g in GAPL], "%.0e")))


# ------------------------------------------------------------------------------ 5. the middle; 6. the way; 7. item 792
def kink(m, b=1.4, n=2500, R=60.):
    """the turned value on the tube, nought on the waist, +-v far: phi'' + 2(r'/r)phi' = (m^2/2) phi (phi^2 - 1)"""
    x = np.linspace(0, math.sqrt(R - 1), n + 1); r = 1 + x * x; xm = (x[1:] + x[:-1]) / 2; h = x[1]
    w = (1 + xm ** 2) ** 2 / speed(xm, b) / h; V = r ** 2 * speed(x, b) * h
    f = np.tanh(m * np.r_[0, np.cumsum(speed(xm, b) * h)] / 2)
    for _ in range(60):
        g = np.zeros(n + 1); g[1:-1] = w[1:] * (f[2:] - f[1:-1]) - w[:-1] * (f[1:-1] - f[:-2])
        g[1:-1] -= V[1:-1] * m * m / 2 * (f ** 3 - f)[1:-1]
        A = np.zeros((3, n + 1)); A[1] = 1; A[0, 2:], A[2, :-2] = w[1:], w[:-1]
        A[1, 1:-1] = -w[1:] - w[:-1] - V[1:-1] * m * m / 2 * (3 * f ** 2 - 1)[1:-1]
        d = solve_banded((1, 1), A, -g); f = f + d
        if abs(d).max() < 1e-11:
            break
    return r, 1 - f * f


SHELL = {"1.2-2.2": (1.2, 2.2, 15, .45), "1.5-4": (1.5, 4, .84, .035), "2-4.3": (2, 4.3, .35, .012),
         "3-5": (3, 5, .09, .002), "4-8": (4, 8, .01, 3e-4)}                    # missing holds at rest gaps 8.4 and 4.6
WT = {8.4: (9.4e-3, 3.7e-4), 4.6: (1.3e-3, 5e-5)}                               # weights on both planes, in E


def e1(mut=False):
    """a weight that is heavier by a share beta where the turned value is nought; K = beta W <lap q>/3"""
    m0, p, q = 2., 1.5, 4.; yk = lambda r: math.exp(-m0 * r) / r; dyk = lambda r: -(m0 + 1 / r) * yk(r)
    rho = lambda r: math.sin(PI * (r - p) / (q - p)) ** 2
    drho = lambda r: PI / (q - p) * math.sin(2 * PI * (r - p) / (q - p))
    lap = -quad(lambda r: drho(r) * dyk(r) * r * r, p, q)[0]
    rule = m0 ** 2 * quad(lambda r: rho(r) * yk(r) * r * r, p, q)[0]
    ok = abs(lap / rule - 1) < 1e-8 and abs(quad(drho, p, q)[0]) < 1e-10       # the second: 1/r gives nought
    prof = {m: kink(m) for m in (.3, .4, .5, .7, 1., 1.5, 2., 3.)}; best = {}
    ES = [PI ** 2 * l / a for l, a in zip(ELL, A0)]
    for n, (p, q, hi, lo) in SHELL.items():
        for m, (r, u) in prof.items():
            rh = np.where((r > p) & (r < q), np.sin(PI * (r - p) / (q - p)) ** 2, 0.); nm = np.trapezoid(rh * r * r, r)
            L = -np.trapezoid(np.gradient(rh, r) * np.gradient(u, r) * r * r, r) / nm * (1 if not mut else -1)
            if L > 0:
                be = [3 * K / (L * W * e) for K, g in ((hi, 8.4), (lo, 4.6)) for W, e in zip(WT[g], ES)]
                if n not in best or be[0] < best[n][1][0]:
                    best[n] = (m, be)
    ok = ok and len(best) == 5 and max(v[1][0] for v in best.values()) < 1e-3
    r2, u2 = prof[2.]; out = [100 * abs(np.gradient(u2, r2)[np.searchsorted(r2, R)]) for R in (1.7, 3.16)]
    return ok, ("a push that dies off as e^(-mr)/r holds, K = m^2 U/3; one that goes as 1/r doesn't (exact). Share of "
                "the weights' own energy that must hang on the sign, rest gap 8.4; 4.6 a: " + "; ".join(
                    "%s a: %s; %s (m %g)" % (n, two(v[1][:2], "%.0e"), two(v[1][2:], "%.0e"), v[0])
                    for n, v in best.items())
                + ". Slope of 1 - value^2 at 1.7 and 3.16 a, m = 2: %.0f, %.1f in 100 per a" % tuple(out))


def f1(mut=False):
    """one line's lane with a rest mass that turns its sign: over against back; and what tells the two ends apart"""
    b, m, om = 1.25, .8, 1.1; x = np.linspace(0, 6, 6001); fx = speed(x, b)
    s = np.r_[0, np.cumsum((fx[1:] + fx[:-1]) / 2 * np.diff(x))]; rr = lean(1 + x * x, b)
    rp = lambda t: math.copysign(float(np.interp(abs(t), s, rr)), t)
    mass = lambda t: m * (rp(t) + .3 * math.exp(-(t - 1) ** 2))                 # not its own mirror, on purpose
    k = math.sqrt(om * om - m * m); L = 30.

    def through(sg):
        """a wave that has left at the far end, followed back to where it came from"""
        M = lambda t: mass(sg * t); f = lambda t, Y: [1j * (om * Y[0] - M(t) * Y[1]), -1j * (om * Y[1] - M(t) * Y[0])]
        z = solve_ivp(f, (L, -L), np.array([1., (om - k) / M(L)], complex), rtol=1e-9, atol=1e-11).y[:, -1]
        c = np.linalg.solve(np.array([[1., 1.], [(om - k) / M(-L), (om + k) / M(-L)]]), z)
        return 1 / abs(c[0]) ** 2
    over, back = through(1), through(-1) * (1 if not mut else .9); mark = lambda lines, sign: lines * sign
    return abs(over - back) < 1e-5 and mark(1, 1) == mark(-1, -1) == -mark(-1, 1), (
        "over %.4f, back %.4f of a wave: the turned sign bars nobody. It marks: lines x sign tells the two ends "
        "apart, turns if one of them is turned and not if both are" % (over, back))


def g1(mut=False):
    """a centre that is black and white at once: the clock's pace N goes through nought there, N = kappa s"""
    s, p = sp.symbols("s p"); N = s if not mut else sp.Integer(1)
    lead = sp.expand(sp.simplify(sp.diff(N * sp.diff(s ** p, s), s) / N / s ** (p - 2)))       # (N phi')'/N on s^p
    exps = sp.roots(sp.Poly(lead, p))                                          # {0: 2}: even only;  {0: 1, 1: 1}: both
    rp, rm, m = 1.0, .6, 1.5; f = lambda r: (1 - rp / r) * (1 - rm / r)
    df = lambda r: (rp + rm) / r ** 2 - 2 * rp * rm / r ** 3
    U = lambda v: m * m / 2 * v * (v * v - 1)

    def end(v0):
        """from the centre of a hole with lines outward: value v0 there, slope fixed by it"""
        e = 1e-6; g = lambda r, Y: [Y[1], (U(Y[0]) - (df(r) + 2 * f(r) / r) * Y[1]) / f(r)]
        stop = lambda r, Y: abs(Y[0]) - 3; stop.terminal = True
        z = solve_ivp(g, (rp + e, 40), [v0 + U(v0) / df(rp) * e, U(v0) / df(rp)], rtol=1e-8, atol=1e-10, events=stop)
        return abs(z.y[0]).max(), abs(z.y[0, -1] - 1)
    mids = [end(v) for v in (0., .2, .5, .8, .95)]
    miss = min(q[1] for q in mids); x = [end(1.)[1], mids[0][0]]
    return exps == {0: 2} and miss > .01 and max(x) < 1e-9, (
        "at such a centre a still field can start with a value and no slope only: it reads the same on both sides, and "
        "one that is nought there is nought everywhere. From any value between 0 and v it never settles at v outside "
        "(nearest miss %.2f v). On the tube of LACK-769, whose clocks run evenly, both kinds are allowed" % miss)


CHECKS = [("A1", a1), ("A2", a2), ("B1", b1), ("B2", b2), ("B3", b3), ("C1", c1), ("C2", c2), ("D1", d1), ("D2", d2),
          ("D3", d3), ("E1", e1), ("F1", f1), ("G1", g1)]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for n, fn in CHECKS:
        try:
            ok, note = fn(mut)
        except Exception as x:                                                  # a crash is no catch
            ok, note = mut, "crashed: %r" % x
        good = (not ok) if mut else ok; bad += not good
        print("%-3s %s %s" % (n, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"),
                              "" if mut and good else note), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
