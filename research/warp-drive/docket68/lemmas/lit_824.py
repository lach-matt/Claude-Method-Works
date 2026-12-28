#!/usr/bin/env python3
"""lit_824.py: the sums marked "by us" in LIT-824.md. One number is read from print
(KAPPA, with its place).
Computed: what a shape can know of light in n dimensions (S1 to S4), the weights and pushes of a throat that carries
charge (S5 to S8, S12 to S14), the signs (S9), gravity's own Maxwell field (S10), the counts of
the double copy (S11). Assumed: Einstein's law with light's usual energy; constants as CODATA 2022.
  python3 lit_824.py            prints the numbers
  --selftest                    one line a check
  --mutants                     each check run on a wrong version; all must fail"""
import sys
import numpy as np
G, C, HB, E = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
EPS, ME, GEV = 8.8541878188e-12, 9.1093837139e-31, 1.78266192e-27
rng = np.random.default_rng(824)


def eta(n):
    return np.diag([-1.0] + [1.0] * (n - 1))


def block(n, vals):
    """F with lower indices: one electric block (vals[0]) and turning blocks."""
    F = np.zeros((n, n))
    for i, v in enumerate(vals):
        F[2 * i, 2 * i + 1], F[2 * i + 1, 2 * i] = v, -v
    return F


def stress(F, n, quarter=0.25):
    g = eta(n)
    up = g @ F                                        # F^a_b
    ff = np.sum((g @ F @ g) * F)                      # F_ab F^ab
    return F @ g @ F.T - quarter * g * ff


def boost(n):
    """a random change of observer (Lorentz), built from exponentials."""
    A = rng.normal(size=(n, n)) * 0.4
    A = eta(n) @ (A - A.T)
    out, term = np.eye(n), np.eye(n)
    for k in range(1, 40):
        term = term @ A / k
        out = out + term
    return out


def rank_shape_to_light(n, quarter=0.25):
    """rank of d(shape's numbers)/d(sizes of the blocks): n/2 means the sizes come back, less means some are lost."""
    m, h = n // 2, 1e-6
    v0 = np.arange(1, m + 1) * 0.7 + 0.3

    def f(v):
        T = eta(n) @ stress(block(n, v), n, quarter)
        return np.diag(T)[::2]
    J = np.array([(f(v0 + h * np.eye(m)[i]) - f(v0 - h * np.eye(m)[i])) / (2 * h) for i in range(m)])
    return int(np.linalg.matrix_rank(J, tol=1e-5))


def light_back(n, wrong=False):
    """8D: give the shape's numbers, get the light's sizes back, seen by a moving observer."""
    m = n // 2
    v = np.array([1.3, 0.4, 0.9, 2.1])[:m]
    L = boost(n)
    F = L.T @ block(n, v) @ L
    M = eta(n) @ stress(F, n)
    lam = np.sort(np.linalg.eigvals(M).real)
    ff = np.trace(M) / (1 - n / 4.0) if n != 4 else np.nan
    sq = lam + ff / 4 * (0 if wrong else 1)           # -e^2 twice, then b^2 twice each
    got = np.sort(np.abs(sq[::2])) ** 0.5
    return np.max(np.abs(got - np.sort(v)))


def turned(n, angle=0.6):
    """does turning the electric into the magnetic block leave the shape alone?"""
    a = np.array([1.1, 0.7] + [0.0] * (n // 2 - 2))
    b = np.array([np.cos(angle) * a[0] + np.sin(angle) * a[1], np.cos(angle) * a[1] - np.sin(angle) * a[0]]
                 + [0.0] * (n // 2 - 2))
    return np.max(np.abs(stress(block(n, a), n) - stress(block(n, b), n)))


def beam(n, flip=1):
    """a plain beam k ^ s: the shape for two directions s at right angles."""
    k = np.zeros(n)
    k[0], k[1] = -1.0, 1.0
    T = []
    for j in (2, 3):
        s = np.zeros(n)
        s[j] = 1.0 if j == 2 else flip
        T.append(stress(np.outer(k, s) - np.outer(s, k), n))
    return np.max(np.abs(T[0] - T[1]))


def numbers():
    q2 = E * E / (4 * np.pi * EPS)
    mq = np.sqrt(q2 / G)                              # the weight whose pull equals one charge's push
    alpha = q2 / (HB * C)
    mp = np.sqrt(HB * C / G)
    lp = np.sqrt(HB * G / C**3)
    return dict(alpha=alpha, mq=mq, mq_gev=mq / GEV, ratio=mq / ME, push=(mq / ME)**2, throat=np.sqrt(alpha) * lp,
                pole=mp / (2 * np.sqrt(alpha)) / mp, tune=ME / mp)


def like_mouths(q1, q2, m1, m2):
    """force between two far mouths in units of G/r^2, + is apart."""
    return q1 * q2 - m1 * m2


def killing(D=8, lam=-1.0, factor=1.0):
    """a turn in a curved space with R_ab = lam g_ab: is div(d xi) = 2 lam xi (up to sign)? done on a sphere of D sizes
    by numbers: for S^D of radius 1, R_ab = (D-1) g_ab, and xi a turn. Returns the miss."""
    # a turn xi_A = W_AB X^B on the unit sphere in D+1 flat sizes; its field's divergence worked in flat space:
    # nabla^a nabla_a xi_b = - R_b^a xi_a is checked with the flat Laplacian: Lap_S xi = -(D-1) xi (tangent part).
    W = rng.normal(size=(D + 1, D + 1))
    W = W - W.T
    X = rng.normal(size=D + 1)
    X /= np.linalg.norm(X)
    h = 1e-3

    def field(Y):
        r = np.linalg.norm(Y)
        return W @ (Y / r)                            # kept constant along the radius
    lap = sum((field(X + h * e) + field(X - h * e) - 2 * field(X)) / h**2 for e in np.eye(D + 1))
    P = np.eye(D + 1) - np.outer(X, X)
    tangent = P @ lap + factor * (P @ (W @ X))        # second fundamental form gives back one xi
    return np.max(np.abs(tangent + (D - 1) * (W @ X)))


def copies(D, light=None):
    s = D - 2 if light is None else light
    return s * s, s * (s + 1) // 2 - 1, s * (s - 1) // 2, 1


N = numbers()
KAPPA = 0.6366                                       # read: 2612.02548, weight = kappa Q^2/size (its eq. 22)
R_E = N['alpha'] * HB / (ME * C)                     # the electron's classical size
SEEN = (5e-21, 8e-21)                                # read in LITERATURE-754: no parts down to here


def unsigned(n, linear=0.0):
    """does the shape know plus from minus? every sign of every block, and the whole field turned over."""
    v = np.array([1.3, 0.4, 0.9, 2.1])[:n // 2]
    base = stress(block(n, v), n) + linear * block(n, v)
    worst = 0.0
    for k in range(2 ** (n // 2)):
        sg = np.array([1 if k >> i & 1 else -1 for i in range(n // 2)])
        worst = max(worst, np.max(np.abs(stress(block(n, v * sg), n) + linear * block(n, v * sg) - base)))
    return worst


def turned4(quarter):
    x, y, t = 1.1, 0.7, 0.6
    u, w = np.cos(t) * x + np.sin(t) * y, np.cos(t) * y - np.sin(t) * x
    return np.max(np.abs(stress(block(4, [x, y]), 4, quarter) - stress(block(4, [u, w]), 4, quarter)))


CHECKS = [
    ("S1 four dimensions: one of light's two sizes is lost", lambda w: rank_shape_to_light(4, 0.3 if w else 0.25) == 1),
    ("S2 eight: all four sizes come back", lambda w: rank_shape_to_light(8, 0.125 if w else 0.25) == 4),
    ("S2b eight: sizes read back by a moving observer", lambda w: light_back(8, w) < 1e-6),
    ("S3 the angle: unseen in four, seen in eight",
     lambda w: turned4(0.125 if w else 0.25) < 1e-12 and turned(8) > 1e-2),
    ("S4 a plain beam: its way of swinging is lost, four and eight",
     lambda w: beam(4, 2 if w else 1) + beam(8) < 1e-12),
    ("S5 least weight of a throat with one electron's charge, 1.86e-9 kg",
     lambda w: abs(N['mq'] * (0.5 if w else 1) / 1.859e-9 - 1) < 1e-3),
    ("S6 that is 2.04e21 electrons", lambda w: abs((N['push'] if w else N['ratio']) / 2.041e21 - 1) < 1e-3),
    ("S7 like mouths at the bound: no force; above it they pull; unlike pull twice",
     lambda w: like_mouths(1, 1, 1, 1) == 0 and like_mouths(1, 1, 1.2, 1.2 * (-1 if w else 1)) < 0
     and like_mouths(1, -1, 1, 1) == -2),
    ("S8 the least throat, 1.38e-36 m",
     lambda w: abs(N['throat'] * (N['alpha']**-0.5 if w else 1) / 1.381e-36 - 1) < 1e-3),
    ("S9 the shape never tells plus from minus", lambda w: unsigned(4, w * 0.1) + unsigned(8, w * 0.1) < 1e-12),
    ("S10 every turn of an evenly bent shape is a Maxwell field with a current",
     lambda w: killing(8, 0, 3.0 if w else 1.0) < 1e-3),
    ("S11 squares: 36 = 20+15+1 and 4 = 2+1+1", lambda w: copies(8, 7 if w else None) == (36, 20, 15, 1)
     and copies(4) == (4, 2, 1, 1)),
    ("S12 electron over Planck weight, 4.2e-23",
     lambda w: abs(N['tune'] * (1836.15 if w else 1) / 4.185e-23 - 1) < 1e-2),
    ("S13 a line-made throat of an electron's weight is 1.8e-15 m, 2e5 to 4e5 times too wide",
     lambda w: abs(KAPPA * (N['throat'] if w else R_E) / 1.794e-15 - 1) < 1e-2 and 2e5 < KAPPA * R_E / SEEN[1]
     and KAPPA * R_E / SEEN[0] < 4e5),
    ("S14 the same at one Planck length: 5.7e16 GeV, 1.1e20 electrons",
     lambda w: abs(KAPPA * N['alpha'] ** (0.5 if w else 1) / N['tune'] / 1.11e20 - 1) < 1e-2),
]
if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a or "--mutants" in a:
        wrong = "--mutants" in a
        res = [(t, bool(f(wrong))) for t, f in CHECKS]
        for t, ok in res:
            print(("caught " if not ok else "MISSED ") if wrong else ("ok   " if ok else "FAIL "), t)
        good = sum((not ok) if wrong else ok for _, ok in res)
        print(good, "of", len(res))
        sys.exit(good != len(res))
    for k, v in N.items():
        print(f"{k:8s} {v:.4g}")
    print("ranks", {n: rank_shape_to_light(n) for n in (4, 6, 8)}, "turn felt", turned(4), turned(8))
