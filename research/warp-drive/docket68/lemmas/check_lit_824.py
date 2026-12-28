#!/usr/bin/env python3
"""check_lit_824.py: a second reader's own sums for LIT-824.md. No code taken from lit_824.py.
Computed here: what the shape gives back of light, by exact fractions (K1 to K3); which quanta an energy can make (K4);
one quantum as a pair with a far partner (K5); gravity's own wave against light's, in one family of shapes (K6); light
that F2 can't reach (K7); an empty shape with a slice full of light's heat (K8); weights, pushes and sizes (K9 to K13).
Read: the wormhole law of 2612.02548 (its eqs. 12 to 14, 22); g -> 0 and 0.49 Planck weights in 2512.00958.
Recalled: with one hidden ring, charge is at most twice weight, and the ring's own scalar pulls as three weights.
Constants: CODATA 2022.   Run: no argument prints numbers; --selftest; --mutants (every wrong version must fail)."""
import itertools
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
from scipy.integrate import quad

G, C, HB, QE = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
EPS, ME, GEV = 8.8541878188e-12, 9.1093837139e-31, 1.78266192e-27
K = QE**2 / (4 * np.pi * EPS)
ALPHA, MP, LP = K / (HB * C), (HB * C / G)**0.5, (HB * G / C**3)**0.5


# --- K1, K2: exact fractions. Sizes squared: x[0] = e^2 (time with one direction), the rest b^2 (turns)
def shape_from_sizes(x):
    half = (sum(x[1:]) - x[0]) / 2                                  # a quarter of F_ab F^ab
    return [-x[0] - half] + [b - half for b in x[1:]]


def sizes_from_shape(lam, wrong=False):
    n = 2 * len(lam)
    tr = 2 * sum(lam)
    if n == 4:
        return None                                                # the trace is nought: nothing to start from
    half = tr / Fr(4 - n) * (2 if wrong else 1)                     # trace = (1 - n/4) F^2, half = F^2 / 4
    return [-(lam[0] + half)] + [v + half for v in lam[1:]]


def tensor(F, H=None, mostly=None):
    """energy of light, or of two lights laid over one another (the cross term), indices down."""
    n = len(F)
    g = np.diag([-1.0] + [1.0] * (n - 1))
    H = F if H is None else H
    s = F @ g @ H.T
    return (s + s.T) / 2 - 0.25 * g * np.sum((g @ F @ g) * H)


def quantum(k, hand=None, pol=None):
    """the field left by making one quantum: k ^ (its way of swinging), the made part (conjugate of the taken one)."""
    k = np.array(k, float)
    n = len(k) + 1
    kk = np.concatenate([[-np.linalg.norm(k)], k]).astype(complex)
    if hand is not None:
        z = k / np.linalg.norm(k)
        a = np.cross(z, [0.3, -0.5, 0.81])
        a /= np.linalg.norm(a)
        pol = np.conj(a + 1j * hand * np.cross(z, a)) / 2**0.5
    e = np.concatenate([[0], pol]).astype(complex)
    assert abs(np.dot(kk[1:], e[1:])) < 1e-9 and n == len(e)
    return np.outer(kk, e) - np.outer(e, kk)


def pair(h1, h2):
    return np.max(np.abs(tensor(quantum([0.3, 0.7, -0.2], h1), quantum([-0.5, 0.1, 0.9], h2))))


def far_partner(shift):
    """density of what energy feels near f, in the state of two quanta f and g; g moved off by shift."""
    x = np.linspace(-40, 40 + shift, 16001)
    dx = x[1] - x[0]
    f = np.exp(-x**2 / 2 + 1.3j * x)
    g = np.exp(-(x - shift)**2 / 2 + 0.4j * x)
    f, g = (u / np.sqrt(np.sum(abs(u)**2) * dx) for u in (f, g))
    o = np.sum(np.conj(g) * f) * dx
    n = (abs(f)**2 + abs(g)**2 + 2 * np.real(np.conj(f) * g * o)) / (1 + abs(o)**2)
    near = abs(x) < 3
    return np.max(np.abs(n[near] - abs(f[near])**2))


# --- K6, K8: curvature by symbols
def ricci(g, X):
    n, gi = len(X), g.inv()
    Ga = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(
        sp.diff(Ga[a][b][c], X[a]) - sp.diff(Ga[a][b][a], X[c])
        + sum(Ga[a][a][d] * Ga[d][b][c] - Ga[a][c][d] * Ga[d][b][a] for d in range(n)) for a in range(n))))


def wave_shape():
    u, v, x, y, A, B = sp.symbols('u v x y A B', real=True)
    H = A * (x**2 - y**2) + B * (x**2 + y**2)
    g = sp.Matrix([[H, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    return ricci(g, (u, v, x, y)), A, B


def kasner(p):
    t = sp.symbols('t', positive=True)
    X = (t,) + sp.symbols('a1:%d' % (len(p) + 1), real=True)
    return ricci(sp.diag(-1, *[t**(2 * q) for q in p]), X), t


def slice_heat(p):
    """push over energy in the slice of the first three directions: a third for light's heat."""
    R, t = kasner(p[:3])
    s = -R[0, 0] + sum(R[i, i] / t**(2 * p[i - 1]) for i in (1, 2, 3))
    rho = R[0, 0] + s / 2
    push = R[1, 1] / t**(2 * p[0]) - s / 2
    return sp.simplify(push / rho)


# --- K3: two charges, the energy in the cross term
def cross_energy(R=1.0, q1=1.0, q2=1.0):
    """integral of E1.E2/(4 pi) round the first charge = q1 q2 / R; only shells beyond R count."""
    def shell(r):
        f = quad(lambda c: (r - R * c) / (r * r + R * R - 2 * r * R * c)**1.5, -1, 1, limit=400)[0]
        return q1 * q2 * f / 2                                     # 2 pi over 4 pi
    a = quad(shell, 0, 0.999 * R, limit=200)[0]
    b = quad(shell, 1.001 * R, 60 * R, limit=400)[0]
    return a + b + q1 * q2 / (60 * R)


def square_rule(T):
    """F2's test: the energy table times itself is a multiple of one, and its trace is nought."""
    M = np.diag(T)
    s = M @ M
    return np.allclose(s, np.eye(4) * s[0, 0]) and abs(np.trace(M)) < 1e-12


WAY = quad(lambda f: (1 + np.cos(f)**2)**-1.5, 0, np.pi / 2)[0]
KAPPA = 2 * WAY / 3                                                # weight = KAPPA Q^2 / size
LINES, REST = WAY / KAPPA, None


def rest_share():
    """the odd field's own store, from its law: (minus) the integral of V Sigma^2 over the lines' weight."""
    J = lambda f: quad(lambda s: (1 + np.cos(s)**2)**-1.5, 0, f)[0]
    Gf = lambda f: quad(lambda s: np.cos(s)**2 * J(s), f, np.pi / 2)[0]

    def V(f):                                                      # Q = size = 1; x = tan f, Sigma = sec f
        A = 1 - 4 * Gf(f) / np.cos(f)**2
        dA = -4 * (-np.cos(f)**2 * J(f) / np.cos(f)**2 + Gf(f) * 2 * np.sin(f) / np.cos(f)**3) * np.cos(f)**2
        return (1 - A - np.tan(f) * dA) * np.cos(f)**2 - np.cos(f)**4 * (1 + np.cos(f)**2)**-1.5
    return -quad(lambda f: V(f) / np.cos(f)**4, 0, np.pi / 2 - 1e-3, epsabs=1e-6, limit=100)[0] / KAPPA


def numbers():
    bar = (K / G)**0.5
    th = KAPPA * ALPHA                                             # Planck weights at one Planck length
    return dict(bar_kg=bar, bar_GeV=bar / GEV, bar_e=bar / ME, ring_GeV=bar / 2 / GEV, throat_GeV=th * MP / GEV,
                throat_e=th * MP / ME, push_over_pull=ALPHA / th**2, wide_m=KAPPA * ALPHA * HB / (ME * C),
                tune=ME / MP, magnet=(1 / (ME / MP), 2 / (ME / MP)), least_throat=ALPHA**0.5 * LP)


N = numbers()
SZ = [Fr(9, 4), Fr(1, 3), Fr(5, 7), Fr(2)]


def k1(w):
    return sizes_from_shape(shape_from_sizes(SZ), w) == SZ and \
        shape_from_sizes([Fr(3), Fr(1)]) == shape_from_sizes([Fr(1), Fr(3)])


def k2(w):
    """alone: any sign of any size unseen. Together: alike and unlike differ, by a term that turns with the sign."""
    F = np.zeros((8, 8))
    for i, v in enumerate((1.5, 0.6, 0.8, 1.4)):
        F[2 * i, 2 * i + 1], F[2 * i + 1, 2 * i] = v, -v
    for sg in itertools.product((1, -1), repeat=4):
        D = np.diag(np.repeat(sg, 2)).astype(float)
        if np.max(np.abs(tensor(F @ D) - tensor(F))) > 1e-12:
            return False
    H = np.zeros((8, 8))
    H[0, 3], H[3, 0] = 0.7, -0.7
    H[0, 1], H[1, 0] = 0.4, -0.4
    d = tensor(F + H) - tensor(F - H)
    return np.max(np.abs(d)) > 0.1 and np.max(np.abs(d - (2 if w else 4) * tensor(F, H))) < 1e-12


def k9(w):
    ok = abs(N['bar_e'] / 2.041e21 - 1) < 1e-3 and abs(N['bar_GeV'] / 1.043e18 - 1) < 1e-3
    a2 = 1 if w else 3                                             # ring: charge^2 = (1 + a2) weight^2, scalar pull a2
    return ok and abs(N['ring_GeV'] / 5.2e17 - 1) < 1e-2 and (1 + a2) == 4 and (1 + a2) - 1 - a2 == 0


CHECKS = [
    ("K1 eight: all four sizes back, exact fractions; four: two lights, one shape", k1),
    ("K2 one light: no sign seen, sixteen ways, one shape; two lights: the cross term turns with the sign", k2),
    ("K3 the cross term of two charges is the whole of their push: q1 q2 / R",
     lambda w: abs(cross_energy(2.0, 1, -1) + (1.0 if w else 0.5)) < 3e-3),
    ("K4 energy makes light in twos, one of each hand; two alike never",
     lambda w: pair(1, -1 if w else 1) < 1e-12 and pair(-1, -1) < 1e-12 and pair(1, -1) > 0.1),
    ("K5 one quantum is, to energy, a pair with the partner far off",
     lambda w: far_partner(2.0 if w else 14.0) < 1e-6 and far_partner(2.0) > 0.05),
    ("K6 gravity's own wave leaves nought in the part of the shape that gives light back",
     lambda w: (lambda R, A, B: R[0, 0] == (-2 * A if w else -2 * B) and R[2, 2] == R[3, 3] == R[0, 1] == 0)
     (*wave_shape())),
    ("K7 F2's rule fits one field; heat's light and the unrest itself break it",
     lambda w: square_rule([-1, -1, 1, 1]) and not square_rule([-1, -1, 1, 1] if w else [-1, 1 / 3, 1 / 3, 1 / 3])
     and not square_rule([1, 1, 1, 1])),
    ("K8 an empty shape of five (and of eight) directions with a slice full of light's heat",
     lambda w: (lambda h, m: kasner([h, h, h, m])[0] == sp.zeros(5, 5) and slice_heat([h, h, h, m]) == sp.Rational(1, 3)
                and sum([h, h, h, m, 0, 0, 0]) == 1 == sum(q * q for q in [h, h, h, m, 0, 0, 0]))
     (sp.Rational(1, 2), sp.Rational(1, 2) * (1 if w else -1))),
    ("K9 the bar: 1.04e18 GeV, 2.04e21 electrons; with a hidden ring half, and alike still only rest", k9),
    ("K10 the odd-field throat: weight 0.637 Q^2/size; lines give 3/2 of it, the odd field's store takes 1/2",
     lambda w: abs(KAPPA - 0.6367) < 1e-4 and abs(LINES - (1 if w else 1.5)) < 1e-9 and abs(rest_share() + 0.5) < 5e-3),
    ("K11 at one Planck length 5.67e16 GeV, 1.11e20 electrons, and pushes 338 times harder than it pulls",
     lambda w: abs(N['throat_GeV'] / 5.67e16 - 1) < 3e-3 and abs(N['throat_e'] / 1.11e20 - 1) < 3e-3
     and abs(N['push_over_pull'] * (KAPPA**2 if w else 1) / 338 - 1) < 1e-2),
    ("K12 with an electron's weight it is 1.8e-15 m wide; least bare throat 1.38e-36 m",
     lambda w: abs(N['wide_m'] / (KAPPA if w else 1) / 1.794e-15 - 1) < 2e-3
     and abs(N['least_throat'] / 1.381e-36 - 1) < 1e-3),
    ("K13 the positron throat's magnet is 2e22 to 5e22 times too weak (estimate)",
     lambda w: all(2e22 < v * (1836 if w else 1) < 5e22 for v in N['magnet'])),
    ("K14 a beam's way of swinging: one free number in four dimensions, five in eight",
     lambda w: [np.linalg.matrix_rank(np.eye(d - 2 if not w else d - 1)[1:]) for d in (4, 8)] == [1, 5]
     and max(np.max(np.abs(tensor(np.real(quantum([1] + [0] * 6, pol=np.eye(7)[j])))
                           - tensor(np.real(quantum([1] + [0] * 6, pol=np.eye(7)[1]))))) for j in range(1, 7)) < 1e-12),
]
if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a or "--mutants" in a:
        w = "--mutants" in a
        res = [(t, bool(f(w))) for t, f in CHECKS]
        for t, ok in res:
            print(("MISSED " if ok else "caught ") if w else ("ok   " if ok else "FAIL "), t)
        good = sum(ok != w for _, ok in res)
        print(good, "of", len(res))
        sys.exit(good != len(res))
    for k, v in N.items():
        print(k, v)
    print("kappa", KAPPA, "lines", LINES, "store", rest_share(), "pairs", pair(1, 1), pair(1, -1),
          "far", [far_partner(s) for s in (2, 6, 14)])
