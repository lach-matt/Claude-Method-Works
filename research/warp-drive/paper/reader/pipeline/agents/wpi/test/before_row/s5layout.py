"""S5 (WP-I): layout B of case (1, D_A) exactly as def:appc-layouts states it, the use intervals U_ij, the boxes 𝔅
(sec:appc-box: U_ij rounded outward to multiples of 1/1000 in (t, sigma)), and the transition strips of
prop:appc-overlap.

Every number is a Fraction, except the two ends xi_0 = -arsinh 4500 and xi_A = -arsinh 500 of D_A, which are
irrational; the rounding of U_ij to 1/1000 is decided with ball enclosures of them and refused if a floor or ceiling is
not decided.  The result is checked against B-SOLV's float routine (cert.use_region with rep.layout('s1AB')), which
the strips of overlap.strips use unchanged.
"""
import math, os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
NAPP1 = os.environ.get('NAPP1', os.path.join(HERE, 'reused', 'napp1B'))
if NAPP1 not in sys.path:
    sys.path.insert(0, NAPP1)
import flint
from flint import arb, fmpq

# def:appc-layouts, case (1, D_A): n_xi = n_v = 2, c_1 = -801/100, d = 11/200, c'_1 = 2, d' = 3/80
CXI = [Fr(-801, 100)]; DXI = Fr(11, 200)
CV = [Fr(2)]; DV = Fr(3, 80)
XI_BOXES = [(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))]
V_BOXES = [(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))]
A_CH = Fr(1, 500)                  # xi = arsinh((u + 1)/a)
U_LO, U_STAR = -10, -2             # D_A: u in [-10, u*], v in [1/2, 7/2]
V_LO, V_HI = Fr(1, 2), Fr(7, 2)


def xi_ball(u):
    """enclosure of arsinh((u + 1)/a) for rational u"""
    return (arb(fmpq(Fr(u).numerator, Fr(u).denominator)) + 1) / arb(fmpq(1, 500))


def mh(box):
    a, b = box
    return (a + b) / 2, (b - a) / 2


def layout():
    """the layout in the dict format of B-SOLV's rep.layout (exact Fractions; xlo, xhi as floats as there)"""
    old = flint.ctx.prec; flint.ctx.prec = 256
    xlo = float((xi_ball(U_LO)).asinh().mid()); xhi = float((xi_ball(U_STAR)).asinh().mid())
    flint.ctx.prec = old
    return dict(xi=[mh(b) for b in XI_BOXES], v=[mh(b) for b in V_BOXES], cxi=list(CXI), dxi=DXI, cv=list(CV), dv=DV,
                xlo=xlo, xhi=xhi)


def _floor1000(x):
    """floor(1000 x) for a Fraction (exact) or a ball enclosing an irrational number (refused unless decided)"""
    if isinstance(x, Fr):
        return math.floor(1000 * x)
    y = x * 1000
    n = math.floor(float(y.lower()))
    if not (y.lower() > n and y.upper() < n + 1):
        raise RuntimeError('floor of 1000 x undecided for x = %s' % x)
    return n


def use_interval(i, j):
    """U_ij in (xi, v): xi from xi_0 (or the cut minus d) to xi_A (or the cut plus d), v from 1/2 (or the cut minus d')
    to 7/2 (or the cut plus d'); rational ends as Fractions, xi_0 and xi_A as balls (256 bits)"""
    old = flint.ctx.prec; flint.ctx.prec = 256
    xlo = xi_ball(U_LO).asinh() if i == 0 else CXI[i - 1] - DXI
    xhi = xi_ball(U_STAR).asinh() if i == len(XI_BOXES) - 1 else CXI[i] + DXI
    vlo = V_LO if j == 0 else CV[j - 1] - DV
    vhi = V_HI if j == len(V_BOXES) - 1 else CV[j] + DV
    flint.ctx.prec = old
    return xlo, xhi, vlo, vhi


def box_B(i, j):
    """𝔅 of element (i, j): (t_c, t_h, sigma_c, sigma_h) as Fractions, U_ij rounded outward to 1/1000 in (t, sigma) and
    clipped to [-1, 1] (as cert.use_region)"""
    old = flint.ctx.prec; flint.ctx.prec = 256
    q = lambda f: arb(fmpq(f.numerator, f.denominator))
    xlo, xhi, vlo, vhi = use_interval(i, j)
    (mx, hx), (mv, hv) = mh(XI_BOXES[i]), mh(V_BOXES[j])
    def loc(e, m, h):
        return (e - m) / h if isinstance(e, Fr) else (e - q(m)) / q(h)
    def one(lo, hi, m, h):
        na = _floor1000(loc(lo, m, h)); nb = -_floor1000(-loc(hi, m, h))
        ta, tb = max(Fr(na, 1000), Fr(-1)), min(Fr(nb, 1000), Fr(1))
        return (ta + tb) / 2, (tb - ta) / 2
    tc, th = one(xlo, xhi, mx, hx)
    sc, sh = one(vlo, vhi, mv, hv)
    flint.ctx.prec = old
    return tc, th, sc, sh


def elements():
    return [(i, j) for i in range(len(XI_BOXES)) for j in range(len(V_BOXES))]


def strips(i, j):
    """the transition strips of element (i, j) with their neighbours (overlap.strips, unchanged), slivers of width
    below 1/1000 dropped as in overlapK (they lie outside U_ij)"""
    import overlap
    S, _ = overlap.strips(layout(), i, j)
    return [s for s in S if (s[0][1] - s[0][0]) >= Fr(1, 1000) and (s[1][1] - s[1][0]) >= Fr(1, 1000)]


def strip_regions():
    """the distinct strip regions with the elements that meet them: a region is shared by the elements whose strips
    coincide (the xi-strip of (1, j) and (2, j), the v-strip of (i, 1) and (i, 2), the corner of all four)"""
    reg = {}
    for (i, j) in elements():
        for (xr, vr, kind, nb) in strips(i, j):
            key = (tuple(xr), tuple(vr), kind)
            members = tuple(sorted(set([(i, j)] + list(nb))))
            if key in reg and reg[key] != members:
                raise RuntimeError('strip %s met by different element sets' % (key,))
            reg[key] = members
    return reg


def check_against_bsolv():
    """the exact layout and boxes against B-SOLV's float routines (rep.layout('s1AB'), cert.use_region)"""
    import rep, cert
    LB = rep.layout('s1AB'); L = layout()
    for key in ('xi', 'v'):
        if [tuple(Fr(x) for x in b) for b in LB[key]] != [tuple(b) for b in L[key]]:
            raise RuntimeError('layout %s differs from rep.layout(s1AB): %s vs %s' % (key, LB[key], L[key]))
    if [Fr(c) for c in LB['cxi']] != CXI or Fr(LB['dxi']) != DXI or [Fr(c) for c in LB['cv']] != CV or Fr(LB['dv']) != DV:
        raise RuntimeError('cuts differ from rep.layout(s1AB)')
    for (i, j) in elements():
        a = tuple(Fr(x) for x in cert.use_region(LB, i, j)); b = box_B(i, j)
        if a != b:
            raise RuntimeError('box of (%d,%d): cert.use_region %s, exact %s' % (i + 1, j + 1, a, b))
    return True


if __name__ == '__main__':
    check_against_bsolv()
    L = layout()
    for (i, j) in elements():
        tc, th, sc, sh = box_B(i, j)
        (mx, hx), (mv, hv) = L['xi'][i], L['v'][j]
        print('element (%d,%d): xi box %s..%s, v box %s..%s; B: t in [%s, %s], sigma in [%s, %s]' % (
            i + 1, j + 1, mx - hx, mx + hx, mv - hv, mv + hv, tc - th, tc + th, sc - sh, sc + sh))
        for (xr, vr, kind, nb) in strips(i, j):
            print('   strip %-6s xi [%s, %s] v [%s, %s] with %s' % (kind, xr[0], xr[1], vr[0], vr[1], [(a + 1, b + 1) for a, b in nb]))
    print('regions:')
    for k, m in strip_regions().items():
        print('  ', k[2], [str(x) for x in k[0]], [str(x) for x in k[1]], [(a + 1, b + 1) for a, b in m])
    print('layout and boxes agree with rep.layout(s1AB) and cert.use_region')
