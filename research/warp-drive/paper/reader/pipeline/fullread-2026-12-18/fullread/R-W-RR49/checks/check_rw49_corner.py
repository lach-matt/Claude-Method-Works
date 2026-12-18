"""R-W-RR49: an independent exact model of the Borel construction of lem:loc-cone-borel at the corner, for the
formal density of a further family, built from the lemma's statement and proof (not from the referee's or the
writer's scripts).

What differs from the other models:
  * the higher-order cut-off scales are NOT all equal: in the proof the j-th term of a Borel sum has the scale
    eps_j = eps_B for j <= r and a smaller, freely chosen eps_j for j > r, and the three Borel sums of the proof
    (the u-sum f_1, the v-sums defining a~_j for v < 0, the v-sum of the d_k) choose them independently; here
    r = 2 and the three sums use the ratios 1/2, 1/3 and 3/4 above r;
  * transport field P = d_u + 2 d_v, data q = G((v - 2u - c)/w) with G(s) = (1 - s^2)^6 on |s| <= 1 (C^5 at
    s = +-1, degree 12, so every jet of order > 12 vanishes and the Borel sums are finite and exact);
  * chi is a C^3 septic smoothstep: chi = 1 on [-1, 1], 0 off (-2, 2).
All values are exact (fractions.Fraction); only the transport integrals of part 5 use floats, and there a zero
is produced structurally (a product with an exact 0), never by rounding.

Parts (each prints OK or FAIL; the script ends with ALL OK only if every part passes):
 1. faithfulness: the edge values and the transverse jets of orders 0..12 are reproduced exactly on both edges;
 2. the repaired support claim: q_hat != 0 only in B_new(eps_B) (strips plus corner box), at eps_B = delta_e and
    at eps_B = eta_A < delta_e, over four generators, in all four quadrants of the corner box;
 3. NEGATIVE CONTROL (the gap): points with q_hat != 0 outside the old set (strips only), in F, off the tube,
    with q_hat < 0; and B_old cap N already contains the corner segment, so "B_A cap N = K_A" fails either way;
 4. which jets each quadrant of the box holds (perturbation test): Q1 and Q3 hold the corner jets; Q2 never does
    off the strip; Q4 holds them when the scales of the two v-sums differ (CONTROL: with equal scales the corner
    terms cancel exactly in Q4); and a clause "jets at (0, v) if |u| < 2eps" without v >= 0 names, for v < 0,
    jets that the sum does not hold (it holds the corner jets there);
 5. the density row xi (P q) + (1 - xi) P (q - q_hat) = 0 along a characteristic from N minus K, off the tube:
    NEGATIVE CONTROL with an xi admissible for the old set (q != 0 off the tube, and q < 0 for another admissible
    xi); with xi = 1 near B_new, q = 0 exactly along every characteristic from N minus K on the grid;
 6. the choice of eta_A from K' alone (crossing sets open, K' cap S_c compact): it works for every K inside K';
    the referee's alternative (B_A cap N inside K') forces eta -> 0 as K approaches the boundary of K';
    NEGATIVE CONTROL: a segment of length 2 delta_e leaves a thin crossing set;
 7. U_hat = U_ring on {tau0 <= tau0'}: (delta_c - 2 eta)^2 >= 9 delta_c^2 / 16 iff eta <= delta_c / 8, with
    NEGATIVE CONTROL just above;
 8. composition with RR49-m2: a corner-box point in P can have rho_i < r_A although every point of
    supp xi_A cap N_o with rho_i <= r_A has v >= 2 v_A (the condition m2 states), so psi_A would have to be 1 and
    0 there; the same holds for the old strip (pre-existing); CONTROL: the condition of RW49-m1 excludes it.
Run: python3 check_rw49_corner.py      (about a minute)
"""
from fractions import Fraction as Fr
from math import factorial, comb
import sys

ALL = []


def report(name, ok, msg=''):
    ALL.append(ok)
    print(('OK   ' if ok else 'FAIL ') + name + (': ' + msg if msg else ''))


# ---------------------------------------------------------------- polynomials (exact)
def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def pder(a):
    return [i * a[i] for i in range(1, len(a))] or [Fr(0)]


def peval(a, x):
    s = Fr(0)
    for c in reversed(a):
        s = s * x + c
    return s


# G(s) = (1 - s^2)^6 on |s| <= 1, 0 outside; C^5 at +-1
NG = 6
Gp = [Fr(1)]
for _ in range(NG):
    Gp = pmul(Gp, [Fr(1), Fr(0), Fr(-1)])
GD = [Gp]
for m in range(1, 2 * NG + 2):
    GD.append(pder(GD[-1]))
J = 2 * NG  # all jets of order > J vanish


_GC = {}


def Gder(m, s):
    if m > J or abs(s) >= 1:
        return Fr(0)
    key = (m, s)
    r = _GC.get(key)
    if r is None:
        r = _GC[key] = peval(GD[m], s)
    return r


# chi: C^3 septic smoothstep
def S(t):
    return t**4 * (35 - 84 * t + 70 * t**2 - 20 * t**3)


_CC = {}


def chi(x):
    r = _CC.get(x)
    if r is None:
        r = _CC[x] = _chi(x)
    return r


def _chi(x):
    ax = abs(x)
    if ax <= 1:
        return Fr(1)
    if ax >= 2:
        return Fr(0)
    return S(2 - ax)


# ---------------------------------------------------------------- data on one generator
class Gen:
    """density q = G((v - mu u - c)/w) along P = d_u + mu d_v (Theta = 0), scaled by amp"""

    def __init__(self, name, c, w, mu=Fr(2), amp=Fr(1)):
        self.name, self.c, self.w, self.mu, self.amp = name, Fr(c), Fr(w), Fr(mu), Fr(amp)

    def q(self, u, v):
        return self.amp * Gder(0, (v - self.mu * u - self.c) / self.w)

    def a(self, j, v):  # d_u^j q at (0, v), v >= 0
        return self.amp * (-self.mu / self.w) ** j * Gder(j, (v - self.c) / self.w)

    def b(self, k, u):  # d_v^k q at (u, 0), u >= 0
        return self.amp * (1 / self.w) ** k * Gder(k, (-self.mu * u - self.c) / self.w)

    def cjk(self, j, k):
        return self.amp * (-self.mu) ** j * self.w ** (-j - k) * Gder(j + k, -self.c / self.w)

    # supports on the edges (closed intervals or None)
    def Ko(self):  # {v >= 0 : (0, v) in K}
        lo, hi = self.c - self.w, self.c + self.w
        lo = max(lo, Fr(0))
        return (lo, hi) if hi >= lo else None

    def Ki(self):  # {u >= 0 : (u, 0) in K}: -mu u - c in [-w, w]  <=>  u in [(-c - w)/mu, (-c + w)/mu]
        lo, hi = (-self.c - self.w) / self.mu, (-self.c + self.w) / self.mu
        lo = max(lo, Fr(0))
        return (lo, hi) if hi >= lo else None

    def corner_in_K(self):
        ko = self.Ko()
        return ko is not None and ko[0] == 0


class Gen2(Gen):
    """sum of two transported densities (for the perturbation tests): base + extra (arbitrary compatible jets)"""

    def __init__(self, base, extra):
        self.base, self.extra = base, extra
        self.name = base.name + '+pert'

    def q(self, u, v):
        return self.base.q(u, v) + self.extra.q(u, v)

    def a(self, j, v):
        return self.base.a(j, v) + self.extra.a(j, v)

    def b(self, k, u):
        return self.base.b(k, u) + self.extra.b(k, u)

    def cjk(self, j, k):
        return self.base.cjk(j, k) + self.extra.cjk(j, k)


class Pert:
    """a compatible perturbation given by a function of one variable: kind 'v' -> phi((v - x0)/s),
    kind 'u' -> phi((u - x0)/s); phi = G"""

    def __init__(self, kind, x0, s):
        self.kind, self.x0, self.s = kind, Fr(x0), Fr(s)

    def q(self, u, v):
        x = v if self.kind == 'v' else u
        return Gder(0, (x - self.x0) / self.s)

    def a(self, j, v):  # d_u^j at (0, v)
        if self.kind == 'v':
            return Gder(0, (v - self.x0) / self.s) if j == 0 else Fr(0)
        return self.s ** (-j) * Gder(j, (0 - self.x0) / self.s)

    def b(self, k, u):
        if self.kind == 'u':
            return Gder(0, (u - self.x0) / self.s) if k == 0 else Fr(0)
        return self.s ** (-k) * Gder(k, (0 - self.x0) / self.s)

    def cjk(self, j, k):
        if self.kind == 'v':
            return self.s ** (-k) * Gder(k, -self.x0 / self.s) if j == 0 else Fr(0)
        return self.s ** (-j) * Gder(j, -self.x0 / self.s) if k == 0 else Fr(0)


class CornerPert:
    """a compatible perturbation supported near the corner: phi(u/s) phi(v/s) (1 + u - v), phi(x) = G(x)"""

    def __init__(self, s):
        self.s = Fr(s)
        # 1 + u - v as polynomial; derivatives by Leibniz
    def _phi(self, m, x):
        return self.s ** (-m) * Gder(m, x / self.s)

    def _D(self, j, k, u, v):  # d_u^j d_v^k of phi(u/s) phi(v/s) (1 + u - v)
        # (1 + u - v): d_u -> 1, d_v -> -1
        tot = self._phi(j, u) * self._phi(k, v) * (1 + u - v)
        if j >= 1:
            tot += j * self._phi(j - 1, u) * self._phi(k, v)
        if k >= 1:
            tot -= k * self._phi(j, u) * self._phi(k - 1, v)
        return tot

    def q(self, u, v):
        return self._D(0, 0, u, v)

    def a(self, j, v):
        return self._D(j, 0, Fr(0), v)

    def b(self, k, u):
        return self._D(0, k, u, Fr(0))

    def cjk(self, j, k):
        return self._D(j, k, Fr(0), Fr(0))


# ---------------------------------------------------------------- the Borel construction of the proof
class Scales:
    def __init__(self, eps, r=2, ru=Fr(1, 2), ra=Fr(1, 3), rd=Fr(3, 4)):
        self.eps = Fr(eps)
        self.u = [self.eps if j <= r else self.eps * ru ** (j - r) for j in range(J + 1)]   # f_1, in u
        self.a = [self.eps if k <= r else self.eps * ra ** (k - r) for k in range(J + 1)]   # a~_j for v < 0, in v
        self.d = [self.eps if k <= r else self.eps * rd ** (k - r) for k in range(J + 1)]   # sum of the d_k, in v


_CJ = {}


def cj(g, j, k):
    key = (id(g), j, k)
    r = _CJ.get(key)
    if r is None:
        r = _CJ[key] = g.cjk(j, k)
    return r


def borel(g, sc, u, v):
    """f(u, v) of the proof of lem:loc-cone-borel (Steps 1-3), truncated at order J (exact: higher jets are 0)"""
    u, v = Fr(u), Fr(v)
    tot = Fr(0)
    # f_1 = sum_j chi(u/eps_j) u^j a~_j(v)/j!
    for j in range(J + 1):
        cu = chi(u / sc.u[j])
        if cu == 0:
            continue
        if v >= 0:
            at = g.a(j, v)
        else:
            at = Fr(0)
            for k in range(J + 1):
                cv = chi(v / sc.a[k])
                if cv:
                    at += cv * v ** k * cj(g, j, k) / factorial(k)
        tot += cu * u ** j * at / factorial(j)
    # + sum_k chi(v/eps''_k) v^k d_k(u)/k!, d_k = b_k - sum_j chi(u/eps_j) u^j c_jk/j! for u >= 0, 0 for u < 0
    if u > 0:
        for k in range(J + 1):
            cv = chi(v / sc.d[k])
            if cv == 0:
                continue
            dk = g.b(k, u)
            for j in range(J + 1):
                cu = chi(u / sc.u[j])
                if cu:
                    dk -= cu * u ** j * cj(g, j, k) / factorial(j)
            tot += cv * v ** k * dk / factorial(k)
    return tot


def in_iv(x, iv):
    return iv is not None and iv[0] <= x <= iv[1]


def B_old(g, eps, u, v):
    """the narrow reading of the old text: strips only"""
    e2 = 2 * eps
    return (abs(u) <= e2 and v >= 0 and in_iv(v, g.Ko())) or (u >= 0 and abs(v) <= e2 and in_iv(u, g.Ki()))


def B_new(g, eps, u, v):
    e2 = 2 * eps
    return B_old(g, eps, u, v) or (abs(u) <= e2 and abs(v) <= e2 and g.corner_in_K())


# ---------------------------------------------------------------- the generators and the scales
DELTA_E = Fr(1)
ETA_A = Fr(3, 8)
GENS = [
    Gen('w1 (K meets S_c, short on both edges)', c=0, w=Fr(1, 4)),       # K: v in [0, 1/4], u in [0, 1/8]
    Gen('w2 (K on N_o only)', c=Fr(3, 2), w=Fr(1, 2)),                    # K: v in [1, 2]
    Gen('w3 (K on N_i only)', c=-3, w=Fr(1, 2)),                          # K: u in [5/4, 7/4]
    Gen('w4 (K meets S_c, longer on N_o)', c=Fr(1, 2), w=Fr(1)),          # K: v in [0, 3/2], u in [0, 1/4]
]


def lagrange_derivs(xs, ys, order):
    """exact derivatives at 0 of the interpolating polynomial through (xs, ys)"""
    n = len(xs)
    # build polynomial coefficients by solving Vandermonde exactly (small n)
    A = [[x ** p for p in range(n)] for x in xs]
    bvec = list(ys)
    # Gaussian elimination
    M = [row[:] + [bvec[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fct = M[r][col]
                M[r] = [x - fct * y for x, y in zip(M[r], M[col])]
    coef = [M[i][n] for i in range(n)]
    return [coef[p] * factorial(p) for p in range(order + 1)]


def part1():
    ok = True
    msgs = []
    for eps in (DELTA_E, ETA_A):
        sc = Scales(eps)
        h = sc.u[J] / 4  # inside every cut-off's plateau in u
        hv = min(sc.a[J], sc.d[J]) / 4
        for g in GENS:
            # d_u^j f(0, v) = a_j(v)
            for v in [Fr(0), Fr(1, 16), Fr(1, 5), Fr(1, 2), Fr(9, 8), Fr(3, 2), Fr(5, 2)]:
                xs = [h * (i - J // 2) / (J // 2) for i in range(J + 1)]
                ys = [borel(g, sc, x, v) for x in xs]
                ds = lagrange_derivs(xs, ys, J)
                for j in range(J + 1):
                    if ds[j] != g.a(j, v):
                        ok = False
                        msgs.append(f'{g.name} eps={eps} d_u^{j} at v={v}')
            # d_v^k f(u, 0) = b_k(u)
            for u in [Fr(0), Fr(1, 16), Fr(1, 9), Fr(1, 3), Fr(1, 2), Fr(3, 2), Fr(5, 2)]:
                xs = [hv * (i - J // 2) / (J // 2) for i in range(J + 1)]
                ys = [borel(g, sc, u, x) for x in xs]
                ds = lagrange_derivs(xs, ys, J)
                for k in range(J + 1):
                    if ds[k] != g.b(k, u):
                        ok = False
                        msgs.append(f'{g.name} eps={eps} d_v^{k} at u={u}')
    report('1 faithfulness: edge values and jets of orders 0..12 reproduced exactly, both scales, four generators',
           ok, '; '.join(msgs[:5]))


def grid(eps, lo_mult=3, hi=Fr(3), n=None):
    """grid points, including points strictly inside the corner box in every quadrant"""
    step = eps / 6
    pts = []
    x = -lo_mult * eps + step / 3
    while x <= hi:
        pts.append(x)
        x += step
    return pts


def quadrant(u, v):
    if u > 0 and v > 0:
        return 'Q1'
    if u < 0 and v > 0:
        return 'Q2'
    if u < 0 and v < 0:
        return 'Q3'
    if u > 0 and v < 0:
        return 'Q4'
    return 'axis'


def part2_3():
    ok2, ok3 = True, True
    ex3 = None
    neg3 = 0
    count_out = 0
    seg_ok = False
    for eps in (DELTA_E, ETA_A):
        sc = Scales(eps)
        pts = grid(eps)
        for g in GENS:
            nz = 0
            quads = {}
            for u in pts:
                for v in pts:
                    val = borel(g, sc, u, v)
                    if val == 0:
                        continue
                    nz += 1
                    if not B_new(g, eps, u, v):
                        ok2 = False
                        print('   outside B_new:', g.name, eps, u, v, val)
                    if abs(u) < 2 * eps and abs(v) < 2 * eps and not B_old(g, eps, u, v):
                        q = quadrant(u, v)
                        quads[q] = quads.get(q, 0) + 1
                        # gap: in F, off the old set; tube from K' (K' = K enlarged by 1/8 on each edge)
                        if q == 'Q1':
                            count_out += 1
                            ko, ki = g.Ko(), g.Ki()
                            bp = (ko[1] + Fr(1, 8)) if ko else None
                            ap = (ki[1] + Fr(1, 8)) if ki else None
                            s = v - g.mu * u
                            in_tube = (bp is not None and ap is not None and -g.mu * ap <= s <= bp)
                            if not in_tube and val < 0:
                                neg3 += 1
                                if ex3 is None:
                                    ex3 = (g.name, eps, u, v, val)
            if g.corner_in_K():
                print(f'   {g.name}, eps_B = {eps}: {nz} nonzero grid values; nonzero corner-box points outside the '
                      f'old set by quadrant: {dict(sorted(quads.items()))}')
                # Q3 always carries nonzero values outside the old set; Q1 does unless the old strips already
                # cover the Q1 part of the box (K reaching 2 eps along one edge, as w4 at eps_B = 3/8)
                ko, ki = g.Ko(), g.Ki()
                q1_covered = (ko is not None and ko[1] >= 2 * eps) or (ki is not None and ki[1] >= 2 * eps)
                need = ('Q3',) if q1_covered else ('Q1', 'Q3')
                for q in need:
                    if quads.get(q, 0) == 0:
                        ok2 = False
                        print('   expected nonzero values in', q)
                if q1_covered and quads.get('Q1', 0):
                    ok2 = False
                    print('   Q1 values outside the old set although the strips cover Q1 of the box')
            else:
                print(f'   {g.name}, eps_B = {eps}: {nz} nonzero grid values, none in a corner box (corner not in K)')
                if any(q for q in quads):
                    ok2 = False
        # the old set meets N in more than K: the corner segment of N_i lies in the N_o strip over (0, 0)
        g = GENS[0]
        u_seg = 2 * eps * Fr(3, 4)
        if B_old(g, eps, u_seg, Fr(0)) and not in_iv(u_seg, g.Ki()):
            seg_ok = True
    report('2 repaired support claim: q_hat != 0 only in B_new (strips + corner box), at delta_e and at eta_A', ok2)
    ok3 = count_out > 0 and neg3 > 0 and seg_ok
    report('3 NEGATIVE CONTROL (gap): q_hat != 0 in F outside the old set', ok3,
           f'{count_out} such grid points in Q1, {neg3} of them off the tube with q_hat < 0, e.g. {ex3[0]}, '
           f'eps_B = {ex3[1]}: q_hat({ex3[2]}, {ex3[3]}) = {float(ex3[4]):.4f}; and the old set contains the '
           f'segment of N_i from the corner point, outside K')


def part4():
    """perturbation test of which jets each quadrant holds"""
    eps = DELTA_E
    base = GENS[0]
    ok = True
    pts = grid(eps, hi=Fr(5, 2))
    # (P1) jets on N_o near v* = 7/4 only: differences only where |u| < 2eps and |v - v*| < s, v >= 0
    p1 = Gen2(base, Pert('v', Fr(7, 4), Fr(1, 4)))
    p2 = Gen2(base, Pert('u', Fr(7, 4), Fr(1, 4)))
    sc = Scales(eps)
    bad1 = bad2 = 0
    for u in pts:
        for v in pts:
            f0 = borel(base, sc, u, v)
            d1 = borel(p1, sc, u, v) - f0
            if d1 and not (abs(u) < 2 * eps and Fr(3, 2) < v < 2):
                bad1 += 1
            d2 = borel(p2, sc, u, v) - f0
            if d2 and not (abs(v) < 2 * eps and Fr(3, 2) < u < 2):
                bad2 += 1
    report('4a perturbing the jets on N_o near v* changes f only at |u| < 2eps, v near v* (first clause, v >= 0)',
           bad1 == 0, f'{bad1} violations')
    report('4b perturbing the jets on N_i near u* changes f only at |v| < 2eps, u near u* (second clause, u >= 0)',
           bad2 == 0, f'{bad2} violations')
    # (P3) corner perturbation of width s: which quadrants of the box, off the strips {u < s} u {v < s}, change?
    s = Fr(1, 8)
    p3 = Gen2(base, CornerPert(s))
    res = {}
    for label, scl in (('distinct scales', Scales(eps)),
                       ('equal scales (CONTROL)', Scales(eps, ru=Fr(1), ra=Fr(1), rd=Fr(1)))):
        ch = {}
        for u in pts:
            for v in pts:
                if not (abs(u) < 2 * eps and abs(v) < 2 * eps):
                    continue
                if abs(u) <= s or abs(v) <= s:
                    continue  # stay off the strips where a_j, b_k themselves changed
                d = borel(p3, scl, u, v) - borel(base, scl, u, v)
                if d:
                    q = quadrant(u, v)
                    ch[q] = ch.get(q, 0) + 1
        res[label] = ch
        print(f'   corner jets perturbed, {label}: box points off the strips that change, by quadrant: '
              f'{dict(sorted(ch.items()))}')
    dsc, esc = res['distinct scales'], res['equal scales (CONTROL)']
    ok4c = (dsc.get('Q1', 0) > 0 and dsc.get('Q3', 0) > 0 and dsc.get('Q4', 0) > 0 and dsc.get('Q2', 0) == 0
            and esc.get('Q1', 0) > 0 and esc.get('Q3', 0) > 0 and esc.get('Q4', 0) == 0 and esc.get('Q2', 0) == 0)
    report('4c corner jets enter Q1, Q3 and (distinct scales) Q4, never Q2; CONTROL: equal scales cancel them in Q4',
           ok4c)
    # (4d) for v < 0 the u-sum holds a~_j(v), built from the corner jets, not jets "at (0, v)" (no such point):
    # perturb only the corner jets' Taylor data (CornerPert) and look at u < 0, v < 0 (Q3): it changes, although no
    # point (0, v) with v < 0 exists on N; so a first clause read without v >= 0 names nothing that Q3 holds
    d = borel(p3, Scales(eps), Fr(-1, 2), Fr(-1, 2)) - borel(base, Scales(eps), Fr(-1, 2), Fr(-1, 2))
    report('4d at (u, v) = (-1/2, -1/2) the sum holds the corner jets only (third clause); the first clause needs v >= 0',
           d != 0, f'change {float(d):.4f} from the corner jets alone')


def part5():
    """the density row along a characteristic, P = Pbar = d_u + 2 d_v, Theta = 0:
    xi P q + (1 - xi) P (q - q_hat) = 0  <=>  dq/dt = (1 - xi) d q_hat/dt along (u0 + t, 2t)."""
    g = GENS[0]  # K: v in [0, 1/4] on N_o, u in [0, 1/8] on N_i; K' = [0, 3/8] and [0, 1/4]; tube |v - 2u| ...
    eps = DELTA_E
    sc = Scales(eps)
    ap, bp = Fr(1, 4), Fr(3, 8)  # K' on N_i, N_o
    u0 = Fr(5, 8)  # start on N_i \ K', off the tube: v - 2u = -5/4 < -2 a' = -1/2

    def qhat(t):
        return borel(g, sc, u0 + t, 2 * t)

    def run(xi_of_t, T=Fr(3), n=1200):
        q = Fr(0)  # q = q_hat = 0 at the start, a point of N \ K
        prev = qhat(Fr(0))
        for i in range(1, n + 1):
            t = T * i / n
            cur = qhat(t)
            tm = T * (Fr(i) - Fr(1, 2)) / n
            q += (1 - xi_of_t(tm)) * (cur - prev)
            prev = cur
        return q

    # the old set along this curve: t <= 1/8 (v <= 1/4, |u| <= 2: N_o strip over K); then the curve is in the
    # corner box until u = 2 (t = 11/8) or v = 2 (t = 1), off the old set and off the tube for t > 1/8.
    def xi_A(t):  # 1 near the old set, then 0: admissible for the old set
        return Fr(1) if t <= Fr(1, 4) else (Fr(0) if t >= Fr(3, 8) else 1 - S((t - Fr(1, 4)) * 8))

    def xi_B(t):  # 1, then 0, then 1 again inside the box: also admissible (xi is free off the old set and tube)
        if t <= Fr(1, 4):
            return Fr(1)
        if t < Fr(3, 8):
            return 1 - S((t - Fr(1, 4)) * 8)
        if t <= Fr(5, 8):
            return Fr(0)
        if t < Fr(3, 4):
            return S((t - Fr(5, 8)) * 8)
        return Fr(1)

    qa, qb = run(xi_A), run(xi_B)
    print(f'   along (5/8 + t, 2t): q_hat(1/4 .. 3/4) = {float(qhat(Fr(1,4))):.4f} .. {float(qhat(Fr(3,4))):.4f}; '
          f'q at t = 3 (v = 6, off the tube): {float(qa):.4f} for xi_A, {float(qb):.4f} for xi_B')
    okneg = qa != 0 and qb < 0 and qhat(Fr(3)) == 0
    report('5a NEGATIVE CONTROL: with xi admissible for the old set, q != 0 off the tube, and q < 0 for another xi',
           okneg)
    # with the corner box in B_A: xi = 1 on B_new u tube (and near it); scan characteristics from N \ K
    bad = 0
    bad_sharp = 0
    starts = [(Fr(k, 16), Fr(0)) for k in range(1, 48)] + [(Fr(0), Fr(k, 16)) for k in range(1, 48)]
    for (us, vs) in starts:
        if (vs == 0 and in_iv(us, g.Ki())) or (us == 0 and in_iv(vs, g.Ko())):
            continue  # starts in K: not the claim
        q = Fr(0)
        n = 120
        T = Fr(3)
        prev = borel(g, sc, us, vs)
        for i in range(1, n + 1):
            t = T * i / n
            cur = borel(g, sc, us + t, vs + 2 * t)
            tm = T * (Fr(i) - Fr(1, 2)) / n
            um, vm = us + tm, vs + 2 * tm
            # the worst admissible xi: 1 on a neighbourhood of B_new one step wide (the text has xi_A = 1 NEAR
            # B_A), 0 elsewhere; a step then contributes only if both its ends lie off B_new, where q_hat = 0
            inb = B_new(g, eps, um, vm) or B_new(g, eps, us + T * (i - 1) / n, vs + 2 * T * (i - 1) / n) \
                or B_new(g, eps, us + t, vs + 2 * t)
            xi = Fr(1) if inb else Fr(0)
            q += (1 - xi) * (cur - prev)
            prev = cur
        if q != 0:
            bad += 1
        # diagnostic: xi = 1 on B_new itself only (midpoint rule), not an admissible xi
        q2 = Fr(0)
        prev = borel(g, sc, us, vs)
        for i in range(1, n + 1):
            t = T * i / n
            cur = borel(g, sc, us + t, vs + 2 * t)
            tm = T * (Fr(i) - Fr(1, 2)) / n
            xi = Fr(1) if B_new(g, eps, us + tm, vs + 2 * tm) else Fr(0)
            q2 += (1 - xi) * (cur - prev)
            prev = cur
        if q2 != 0:
            bad_sharp += 1
    report('5b with xi = 1 near B_new, q = 0 exactly along every characteristic from N \\ K (94 start points)',
           bad == 0, f'{bad} nonzero; with xi = 1 on B_new only (not near it) {bad_sharp} start points pick up the '
           f'jump of the step that leaves B_new, a discretisation of a xi the text does not allow')


def part6():
    """eta_A from K' alone; crossing sets on N_o: {v < e_o(w)}, on N_i: {u < e_i(w)}, angles w in [0, 1]"""
    def e_o(w):
        return Fr(1, 2) + w

    def e_i(w):
        return Fr(3, 4) - w / 2

    # K' cap S_c: the angles [0, 1/2]; the crossing sets are open and contain it
    Kp = (Fr(0), Fr(1, 2))
    angles = [Kp[0] + (Kp[1] - Kp[0]) * k / 50 for k in range(51)]
    eta = min(min(e_o(w), e_i(w)) for w in angles) / 2 * Fr(99, 100)  # segments [0, 2 eta] strictly inside
    ok = all(2 * eta < e_o(w) and 2 * eta < e_i(w) for w in angles)
    # every K inside K' (any closed sub-interval of angles) is served by the same eta
    Ks = [(Fr(0), Fr(k, 100)) for k in range(1, 50)]
    ok = ok and all(all(2 * eta < e_o(w) and 2 * eta < e_i(w) for w in [K[0], K[1]]) for K in Ks)
    # the referee's alternative: B_A cap N inside K', with K' = {v <= h(w)} on N_o near the corner, h(w) -> 0 at the
    # edge w = 1/2 of K' (K' a neighbourhood of K means h > 0 on the angles of K); then eta <= h(w_max(K))/2 -> 0
    def h(w):
        return (Fr(1, 2) - w) * 2 + Fr(1, 1000) if w < Fr(1, 2) else Fr(1, 1000)

    need = [h(Fr(1, 2) - Fr(1, 2) ** k) / 2 for k in range(2, 12)]
    ok_ref = need[-1] < need[0] / 100 and all(x > 0 for x in need)
    # negative control: delta_e = 1 > e_o(0)/2: the segment of length 2 delta_e from the corner leaves the crossing set
    neg = 2 * DELTA_E >= e_o(Fr(0))
    report('6 eta_A from K\', u_ring_A and the background alone serves every K inside K\'', ok,
           f'eta_A = {eta} (< delta_e = {DELTA_E})')
    report('6b referee\'s B_A cap N inside K\': the admissible eta shrinks with K (pair-dependent)', ok_ref,
           f'eta from {float(need[0]):.4f} down to {float(need[-1]):.6f}')
    report('6c NEGATIVE CONTROL: the segment of length 2 delta_e leaves the crossing set', neg)


def part7():
    ok = True
    dc = Fr(1)
    for k in range(1, 9):
        eta = dc * k / 64  # up to delta_c / 8
        ok = ok and (dc - 2 * eta) ** 2 >= Fr(9, 16) * dc ** 2
    ok = ok and (dc - 2 * dc / 8) ** 2 == Fr(9, 16)
    neg = (dc - 2 * (dc / 8 + Fr(1, 1000))) ** 2 < Fr(9, 16)
    # strictness: chi(x/eps) = 0 at |x| = 2 eps, so q_hat = 0 at the box corner (-2 eta, -2 eta)
    g = GENS[0]
    z = borel(g, Scales(ETA_A), -2 * ETA_A, -2 * ETA_A) == 0 and borel(g, Scales(DELTA_E), -2, -2) == 0
    report('7 (delta_c - 2 eta)^2 >= 9 delta_c^2/16 for eta <= delta_c/8, equality only at delta_c/8; q_hat = 0 at '
           'the box corner', ok and z)
    report('7b NEGATIVE CONTROL: eta = delta_c/8 + 1/1000 gives < 9/16', neg)


def part8():
    """rho_i in the chart y = ((v + delta_c)/(u + delta_c)) w: rho_i(u, v, w) = ((v + dc)/(u + dc)) rho_i(w)"""
    dc = Fr(1)
    eta = dc / 8  # eta_A = delta_e
    rA = Fr(1, 10)
    rho_w = rA * Fr(6, 5)  # an angle of K_A cap S_c with rho_i slightly above r_A ((F-a) allows it)

    def rho(u, v, rw):
        return (v + dc) / (u + dc) * rw

    # m2's condition on supp xi_A cap N_o cap {rho_i <= r_A}: the corner point (0, 0, w) has rho = 6/5 r_A > r_A,
    # and the N_o segment (0, v >= 0, w) too; so the condition is met there
    m2_ok_here = rho(0, 0, rho_w) > rA and all(rho(0, Fr(k, 100) * 2 * eta, rho_w) > rA for k in range(101))
    # the corner-box point x = (-1/1000, -(99/100) 2 eta, w) is in supp xi_A (xi_A = 1 near B_A), u <= 2 u_A, v < 0
    x = (Fr(-1, 1000), -Fr(99, 100) * 2 * eta)
    clash_new = rho(*x, rho_w) <= rA and x[1] <= 0
    # pre-existing: the old N_i strip over the corner point, (0, v, w) with -2 delta_e <= v < 0
    x_old = (Fr(0), -Fr(99, 100) * 2 * eta)
    clash_old = rho(*x_old, rho_w) <= rA
    report('8 composition with RR49-m2: a box point of supp xi_A in P has rho_i < r_A and v < 0 although m2\'s '
           'condition holds', m2_ok_here and clash_new,
           f'rho_i(x) = {float(rho(*x, rho_w)):.4f} <= r_A = {float(rA)}; psi_A must be 1 near x and 0 at x')
    report('8b the same clash for the old strip point (0, v < 0) over the corner (pre-existing)', clash_old)
    # control: with RW49-m1's condition (supp xi_A cap {rho_i <= r_A} cap {u <= 0} in {v >= 2 v_A}) r_A must be
    # below the box's least rho_i over this angle, min over the box with u <= 0 of (v + dc)/(u + dc) rho(w)
    least = min(rho(Fr(0), -2 * eta, rho_w), rho(-2 * eta, -2 * eta, rho_w))
    rA2 = least * Fr(9, 10)
    ctrl = all(rho(u, v, rho_w) > rA2 for u in [-2 * eta * k / 20 for k in range(21)]
               for v in [-2 * eta + 4 * eta * k / 20 for k in range(21)])
    report('8c CONTROL: with RW49-m1\'s condition the radius is below every rho_i of the box, and the clash is gone',
           ctrl, f'r_A <= {float(least):.4f}')


if __name__ == '__main__':
    part1()
    part2_3()
    part4()
    part5()
    part6()
    part7()
    part8()
    print('ALL OK' if all(ALL) else 'SOME FAILED')
    sys.exit(0 if all(ALL) else 1)
