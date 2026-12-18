"""W-RR49: exact model of the Borel construction of lem:loc-cone-borel for a further density at the corner,
the support of the formal density, the density row of the system, and the repair (scale eta_A, corner box).

Everything is exact: rational arithmetic (fractions.Fraction) for values, sympy for the symbolic jets.  The cut-off
chi and the data are piecewise polynomial (C^2), which is enough here: every statement checked is about which jets
enter the construction at which point, and about the transport of the density along characteristics, not about
smoothness.

Model (one point of S^3 per generator, as the angle enters only as a parameter):
  transport field P = d_u + d_v (it crosses both edges), Theta = 0, Pbar = P;
  generator w1: q = F(v - u),  F(x) = (1 + x) phi(x),  phi = 1 on |x| <= 1/4, 0 on |x| >= 1/2;
      so q(0, v) = F(v) on N_o and q(u, 0) = F(-u) on N_i, both >= 0, and K := supp q meets the corner:
      K = [0, 1/2] on each edge.  Corner jets: c00 = 1, c10 = -1, c01 = 1, all others 0.
  generator w2: q = G(v - u), G supported in [1, 2]: K meets N_o only, away from the corner.
  K' := [0, 3/4] on each edge of w1 (a compact neighbourhood of K); tube from K' for w1: |v - u| <= 3/4.

Borel construction (proof of lem:loc-cone-borel, every eps_j equal to the scale eps, r large):
  f1 = sum_j chi(u/eps) u^j at_j(v)/j!,  at_j = a_j (v >= 0), = sum_k chi(v/eps) v^k c_jk/k! (v < 0),
  d_k = b_k(u) - sum_j chi(u/eps) u^j c_jk/j! (u >= 0), 0 (u < 0),   f = f1 + sum_k chi(v/eps) v^k d_k(u)/k!.

B_old(eps) = {|u| <= 2eps, (0, v) in K} u {u >= 0, |v| <= 2eps, (u, 0) in K}  (the set of the text, narrow reading)
B_new(eps) = B_old(eps) u {|u|, |v| <= 2eps, (0, 0) in K}                       (the repaired set: corner box added)

Checks:
 (1) edge values and transverse jets reproduced exactly (both scales, both generators);
 (2) on a grid, q_hat != 0 only in B_new: the repaired support claim;
 (3) NEGATIVE CONTROL: at the scale delta_e there are points of F with q_hat != 0 outside B_old and outside the
     tube (corner box left out), e.g. q_hat(3, 1) = 1, and some with q_hat < 0;
 (4) NEGATIVE CONTROL: the density row xi (P q + Theta q) + (1 - xi) Pbar (q - q_hat) = 0 with an admissible xi
     (1 near tube u B_old, 0 on a characteristic off both) gives q = -1 at (8, 6) in F, off the tube: the density
     is neither zero off the tube nor nonnegative;
 (5) with B_new and xi = 1 near tube u B_new, the same characteristic carries q = 0;
 (6) thin crossing sets (A crosses N_o only at v < 1, N_i only at u < 1): B_old and B_new at the scale delta_e = 4
     meet N outside the crossing sets (NEGATIVE CONTROL: no admissible xi), while at eta_A := min(delta_e, 1/4),
     fixed from K' and the crossing sets only, B_new meets N inside them, and (2), (5) hold at that scale.
Run: python3 check_corner_repair.py     (about 1 minute)
"""
from fractions import Fraction as Fr
from math import factorial
import sympy as sp

X = sp.Symbol('X')
t = sp.Symbol('t')


def S(x):
    return 6 * x**5 - 15 * x**4 + 10 * x**3


class PW:
    """piecewise polynomial: list of (lo, hi, sympy poly in X); zero outside; pieces closed, disjoint interiors"""

    def __init__(self, pieces):
        self.pieces = [(Fr(lo), Fr(hi), sp.Poly(sp.expand(e), X)) for lo, hi, e in pieces]
        self.cache = {}

    def piece(self, x):
        for lo, hi, p in self.pieces:
            if lo <= x <= hi:
                return p
        return sp.Poly(0, X)

    def coeffs(self, n, x):  # coefficient list (Fractions, highest first) of the n-th derivative on x's piece
        p = self.piece(x)
        key = (id(p), n)
        if key not in self.cache:
            q = p.diff((X, n)) if n else p
            self.cache[key] = [Fr(int(c.p), int(c.q)) for c in q.all_coeffs()]
        return self.cache[key]

    def val(self, n, x):  # exact value at a rational x
        r = Fr(0)
        for c in self.coeffs(n, x):
            r = r * x + c
        return r

    def sym(self, n, expr, rep):  # n-th derivative as a sympy expression in expr, piece chosen at rep
        p = self.piece(rep)
        q = p.diff((X, n)) if n else p
        return q.as_expr().subs(X, expr)


h = sp.Rational(1, 4)
# F(x) = (1 + x) phi(x)
F = PW([(-2 * h, -h, (1 + X) * (1 - S((-X - h) / h))), (-h, h, 1 + X), (h, 2 * h, (1 + X) * (1 - S((X - h) / h)))])
# G: 1 on [5/4, 7/4], 0 outside [1, 2]
G = PW([(1, sp.Rational(5, 4), S((X - 1) * 4)), (sp.Rational(5, 4), sp.Rational(7, 4), sp.Integer(1)),
        (sp.Rational(7, 4), 2, 1 - S((X - sp.Rational(7, 4)) * 4))])
CHI = PW([(-2, -1, 1 - S(-X - 1)), (-1, 1, sp.Integer(1)), (1, 2, 1 - S(X - 1))])

J = 8  # F and G have degree <= 6 on each piece: every jet of order >= 7 vanishes identically


class Model:
    def __init__(self, D, eps):
        self.D, self.eps = D, Fr(eps)
        self.c = {(j, k): (-1)**j * D.val(j + k, Fr(0)) for j in range(J + 1) for k in range(J + 1)}

    # ----- exact values -----
    def chi(self, x):
        return CHI.val(0, x / self.eps)

    def a(self, j, v):  # d_u^j q(0, v) = (-1)^j F^(j)(v)
        return (-1)**j * self.D.val(j, v)

    def b(self, k, u):  # d_v^k q(u, 0) = F^(k)(-u)
        return self.D.val(k, -u)

    def at(self, j, v):
        if v >= 0:
            return self.a(j, v)
        cv = self.chi(v)
        return sum(cv * v**k * self.c[(j, k)] / factorial(k) for k in range(J + 1))

    def d(self, k, u):
        if u < 0:
            return Fr(0)
        cu = self.chi(u)
        return self.b(k, u) - sum(cu * u**j * self.c[(j, k)] / factorial(j) for j in range(J + 1))

    def f(self, u, v):
        u, v = Fr(u), Fr(v)
        cu, cv = self.chi(u), self.chi(v)
        f1 = sum(cu * u**j * self.at(j, v) / factorial(j) for j in range(J + 1)) if cu else Fr(0)
        f2 = sum(cv * v**k * self.d(k, u) / factorial(k) for k in range(J + 1)) if cv else Fr(0)
        return f1 + f2

    # ----- symbolic: one coordinate symbolic, its piece chosen at a representative -----
    def f_sym(self, u, v, ur, vr):
        e = sp.Rational(self.eps.numerator, self.eps.denominator)
        cu = CHI.sym(0, u / e, Fr(ur) / self.eps)
        cv = CHI.sym(0, v / e, Fr(vr) / self.eps)
        c = {key: sp.Rational(val.numerator, val.denominator) for key, val in self.c.items()}

        def at(j):
            if vr >= 0:
                return (-1)**j * self.D.sym(j, v, Fr(vr))
            return sum(cv * v**k * c[(j, k)] / sp.factorial(k) for k in range(J + 1))

        def d(k):
            if ur < 0:
                return 0
            return self.D.sym(k, -u, -Fr(ur)) - sum(cu * u**j * c[(j, k)] / sp.factorial(j) for j in range(J + 1))

        f1 = sum(cu * u**j * at(j) / sp.factorial(j) for j in range(J + 1))
        f2 = sum(cv * v**k * d(k) / sp.factorial(k) for k in range(J + 1))
        return sp.expand(f1 + f2)


# supports K on the generators: w1: [0, 1/2] on both edges; w2: [1, 2] on N_o only
def inK_o(w, v):
    return (0 <= v <= Fr(1, 2)) if w == 1 else (1 <= v <= 2)


def inK_i(w, u):
    return (0 <= u <= Fr(1, 2)) if w == 1 else False


def B_old(w, u, v, eps):
    return (abs(u) <= 2 * eps and v >= 0 and inK_o(w, v)) or (u >= 0 and abs(v) <= 2 * eps and inK_i(w, u))


def B_new(w, u, v, eps):
    return B_old(w, u, v, eps) or (abs(u) <= 2 * eps and abs(v) <= 2 * eps and w == 1)


def tube(u, v):  # integral curves of P from K' = [0, 3/4] (w1), in F
    return u >= 0 and v >= 0 and abs(v - u) <= Fr(3, 4)


delta_e = Fr(4)

# ---------------- (1) edge values and transverse jets ----------------
small = Fr(1, 100)  # representative on the piece of u = 0+ (resp. v = 0+): chi = 1, F on its middle piece
for eps in (delta_e, Fr(1, 4)):
    for w, D in ((1, F), (2, G)):
        M = Model(D, eps)
        for v0 in [Fr(i, 7) for i in (1, 2, 3, 8, 11, 13, 20)]:
            e = M.f_sym(t, sp.Rational(v0.numerator, v0.denominator), small, v0)
            for j in range(5):
                got = sp.diff(e, t, j).subs(t, 0)
                assert got == sp.Rational(M.a(j, v0).numerator, M.a(j, v0).denominator), (eps, w, v0, j)
        for u0 in [Fr(i, 7) for i in (1, 2, 3, 20)]:
            e = M.f_sym(sp.Rational(u0.numerator, u0.denominator), t, u0, small)
            for k in range(5):
                got = sp.diff(e, t, k).subs(t, 0)
                assert got == sp.Rational(M.b(k, u0).numerator, M.b(k, u0).denominator), (eps, w, u0, k)
print('(1) edge values and transverse jets (orders 0-4) of q reproduced exactly at both scales, both generators')

# ---------------- (2), (3) support on a grid ----------------
grid = [Fr(i, 7) for i in range(-63, 64)]  # step 1/7 avoids every breakpoint (1/4, 1/2, 1, 2, eps, 2 eps)


def support_scan(eps):
    M1, M2 = Model(F, eps), Model(G, eps)
    off_new, off_old_F, nonzero = 0, [], 0
    for u in grid:
        for v in grid:
            for w, M in ((1, M1), (2, M2)):
                val = M.f(u, v)
                if val != 0:
                    nonzero += 1
                    if not B_new(w, u, v, eps):
                        off_new += 1
                    if w == 1 and u >= 0 and v >= 0 and not B_old(w, u, v, eps) and not tube(u, v):
                        off_old_F.append((u, v, val))
    return off_new, off_old_F, nonzero


off_new, off_old_F, nz = support_scan(delta_e)
assert off_new == 0
print('(2) scale delta_e = 4: of %d grid values, %d nonzero, all in B_new (corner box included)'
      % (2 * len(grid) ** 2, nz))
neg = [p for p in off_old_F if p[2] < 0]
assert len(off_old_F) > 0 and len(neg) > 0
print('(3) NEGATIVE CONTROL, corner box left out: %d grid points of F with q_hat != 0 outside B_old and outside '
      'the tube, %d of them with q_hat < 0' % (len(off_old_F), len(neg)))
M = Model(F, delta_e)
assert M.f(3, 1) == 1
print('    e.g. q_hat(3, 1) = %s: (0, 1) and (3, 0) are not in K, and |v - u| = 2 > 3/4' % M.f(3, 1))

# ---------------- (4) the density row with an admissible xi for B_old ----------------
# characteristic gamma(t) = (2 + t, t) from (2, 0) on N_i, where the data F(-2) = 0.
# xi = 1 for t <= 3/4 (a neighbourhood of B_old: gamma(t) is in B_old exactly for t <= 1/2), xi = 0 for t >= 1
# (gamma([1, 6]) is at distance >= 1/2 from B_old and has |v - u| = 2 > 3/4), xi in [0, 1] between.
# Row in F: xi P q + (1 - xi) P (q - q_hat) = 0, i.e. (q o gamma)' = (1 - xi) (q_hat o gamma)'.
assert all(B_old(1, 2 + Fr(i, 100), Fr(i, 100), delta_e) == (i <= 50) for i in range(0, 101))
qg = M.f_sym(2 + t, t, Fr(11, 4), Fr(5, 4))  # piece of t in (1/2, 2): chi = 1, the F-terms are zero
assert sp.simplify(qg - 1) == 0
print('(4) q_hat o gamma = %s identically for t in (1/2, 2): the transition of xi on [3/4, 1] adds nothing' % qg)
q1 = F.val(0, Fr(-2))  # q(gamma(t)) = q(2, 0) = 0 for t <= 1, since (1 - xi)(q_hat o gamma)' = 0 there
q_end = q1 + (M.f(8, 6) - M.f(3, 1))  # xi = 0 on [1, 6]: q - q_hat is constant along gamma
assert q_end == -1 and M.f(8, 6) == 0
assert not tube(8, 6) and not B_old(1, Fr(8), Fr(6), delta_e)
for tt in (Fr(13, 2), Fr(7), Fr(9)):  # beyond: chi(u/eps) = 0 and the F-terms vanish, q_hat = 0, q stays -1
    assert M.f(2 + tt, tt) == 0
print('    NEGATIVE CONTROL: q(8, 6) = %s, and q = -1 on gamma beyond (8, 6): a negative density in F off the tube'
      % q_end)

# ---------------- (5) with B_new at the scale delta_e and xi = 1 near it ----------------
assert all(B_new(1, 2 + Fr(i, 7), Fr(i, 7), delta_e) for i in range(0, 43))
print('(5) with the corner box in B_A, xi = 1 along gamma([0, 6]); beyond it q_hat = 0, so q = q(2, 0) = 0 on gamma')

# ---------------- (6) thin crossing sets ----------------
crossing_o = lambda v: v < 1  # A crosses N_o at (0, v) iff v < 1 (near the corner)
crossing_i = lambda u: u < 1  # A crosses N_i at (u, 0) iff u < 1
Kp = Fr(3, 4)
assert crossing_o(Kp) and crossing_i(Kp)  # K' satisfies (F-b)
# B cap N: K together with the generator segments of length 2 eps from K cap S_c
assert not all(crossing_o(Fr(i, 7)) for i in range(0, 57))  # [0, 8] at delta_e = 4
print('(6) NEGATIVE CONTROL: at the scale delta_e = 4 the segment {0} x [0, 8] of B_A cap N_o leaves the crossing '
      'set at v = 1: no xi equal to 1 near B_A has its support on N in the crossing sets')
eta_A = min(delta_e, Fr(1, 4))  # fixed from K' cap S_c (the corner) and the crossing sets only
assert all(crossing_o(Fr(i, 1000) * 2 * eta_A) and crossing_i(Fr(i, 1000) * 2 * eta_A) for i in range(0, 1001))
print("    eta_A = %s: the segments of length 2 eta_A = %s from K' cap S_c lie in the crossing sets"
      % (eta_A, 2 * eta_A))
off_new, _, nz = support_scan(eta_A)
assert off_new == 0
print('    scale eta_A: %d nonzero grid values of q_hat, all in B_new(eta_A)' % nz)
Me = Model(F, eta_A)
assert Me.f(Fr(-1, 7), Fr(-1, 7)) != 0 and not B_old(1, Fr(-1, 7), Fr(-1, 7), eta_A)
print('    NEGATIVE CONTROL: q_hat(-1/7, -1/7) = %s != 0, a point of the corner box not in B_old(eta_A)'
      % Me.f(Fr(-1, 7), Fr(-1, 7)))
assert all(Me.f(2 + Fr(i, 7), Fr(i, 7)) == 0 for i in range(0, 64))
print('    scale eta_A: q_hat = 0 along gamma, so the row is homogeneous there and q = 0 along gamma')
print('ALL OK')
