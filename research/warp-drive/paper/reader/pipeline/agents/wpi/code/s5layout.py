"""S5 (WP-I): the layouts of def:appc-layouts exactly as the text states them, one case row at a time, the use intervals
U_ij, the boxes 𝔅 (sec:appc-box: U_ij rounded outward to multiples of 1/1000 in (t, sigma)), and the transition strips
of prop:appc-overlap.

The case row is a run parameter (use_row, from RUNDIR/run.json): '1DA' (the production this program was built for),
'2DA', '2Ds' (the case (2, D*)) and '1Ds' (the case (1, D*)).  A row fixes the layout (def:appc-layouts), the region's
end u* (eq:appc-regions), mu (sec:appc-outcomes) and the text's p, (N_t, N_s) and M (sec:appc-parameters) and targets
(the table of sec:appc-outcomes); p itself is a separate run parameter (s5own.open_run), so a production that chooses p
afterwards runs S5 once per candidate p with every output bound to that p.

Every number is a Fraction, except the two ends xi_0 = -arsinh 4500 and xi_A = arsinh((u* + 1)/a) of the region, which
are irrational; the rounding of U_ij to 1/1000 is decided with ball enclosures of them and refused if a floor or ceiling
is not decided.  boxes_by_rule() forms the boxes from the rule of def:appc-layouts and checks them against the printed
table; check_against_bsolv() checks the row against B-SOLV's float routine (cert.use_region with rep.layout(row's key)),
whose strips (overlap.strips) are used unchanged.
"""
import math, os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
NAPP1 = os.environ.get('NAPP1', os.path.join(HERE, 'reused', 'napp1B'))
if NAPP1 not in sys.path:
    sys.path.insert(0, NAPP1)
import flint
from flint import arb, fmpq

# def:appc-layouts: in every case n_v = 2, c'_1 = 2, d' = 3/80 and these v-boxes
CV = [Fr(2)]; DV = Fr(3, 80)
V_BOXES = [(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))]
A_CH = Fr(1, 500)                  # xi = arsinh((u + 1)/a)
U_LO = -10                         # eq:appc-regions: u in [-10, u*], v in [1/2, 7/2]
V_LO, V_HI = Fr(1, 2), Fr(7, 2)

# the rows: def:appc-layouts (cxi, dxi, xi_boxes), eq:appc-regions (ustar), sec:appc-outcomes (mu, targets),
# sec:appc-parameters (p, NtNs, M: the text's values; p is the run's own parameter)
_DA = dict(cxi=[Fr(-801, 100)], dxi=Fr(11, 200), xi_boxes=[(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))])
ROWS = {
    '1DA': dict(_DA, case='(1, D_A)', seed=1, ustar=Fr(-2), mu=Fr(1, 10 ** 5), p=52, NtNs=(104, 136), M=(184,),
                rho_t=-20.47, f=-20.62, rep='s1AB'),
    '2DA': dict(_DA, case='(2, D_A)', seed=2, ustar=Fr(-2), mu=Fr(3, 10 ** 5), p=55, NtNs=(104, 136), M=(168,),
                rho_t=-19.41, f=-19.53, rep='s2AB'),
    '2Ds': dict(case='(2, D*)', seed=2, ustar=Fr(-11, 10), cxi=[Fr(-343, 50)], dxi=Fr(14, 125),
                xi_boxes=[(Fr(-1821, 200), Fr(-827, 125)), (Fr(-1421, 200), Fr(-4473, 1000))],
                mu=Fr(3, 10 ** 6), p=61, NtNs=(152, 184), M=(184,), rho_t=-24.66, f=-24.70, rep='s2DB'),
    '1Ds': dict(case='(1, D*)', seed=1, ustar=Fr(-11, 10), cxi=[Fr(-761, 100), Fr(-611, 100)], dxi=Fr(3, 40),
                xi_boxes=[(Fr(-1821, 200), Fr(-7447, 1000)), (Fr(-7777, 1000), Fr(-5943, 1000)), (Fr(-6273, 1000), Fr(-4517, 1000))],
                mu=Fr(1, 10 ** 6), p=64, NtNs=(136, 200), M=(200, 328), rho_t=-27.53, f=-27.70, rep='s1DB'),
}
ROW = None
CXI = DXI = XI_BOXES = U_STAR = None


def use_row(row):
    """select the case row; every function below then works on its layout"""
    global ROW, CXI, DXI, XI_BOXES, U_STAR
    if row not in ROWS:
        raise ValueError('no case row %r (rows: %s)' % (row, sorted(ROWS)))
    R = ROWS[row]
    ROW, CXI, DXI, XI_BOXES, U_STAR = row, list(R['cxi']), R['dxi'], list(R['xi_boxes']), R['ustar']
    return R


def row_record():
    """the row as every output records it (exact numbers as strings)"""
    R = ROWS[ROW]
    return dict(row=ROW, case=R['case'], seed=R['seed'], ustar=str(R['ustar']), cxi=[str(c) for c in R['cxi']], dxi=str(R['dxi']),
                xi_boxes=[[str(a), str(b)] for a, b in R['xi_boxes']], mu=str(R['mu']))


use_row('1DA')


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


def _round_half_even(x, unit):
    """x rounded to the nearest multiple of unit, a tie going to the even multiple (x a Fraction or a ball; a ball must
    decide the rounding)"""
    if isinstance(x, Fr):
        q = x / unit
        n = math.floor(q); r = q - n
        k = n + 1 if (r > Fr(1, 2) or (r == Fr(1, 2) and n % 2 == 1)) else n
        return k * unit
    q = x / arb(fmpq(unit.numerator, unit.denominator))
    n = math.floor(float(q.mid()))
    for k in (n - 1, n, n + 1):
        lo, hi = arb(k) - arb(1) / 2, arb(k) + arb(1) / 2
        if q > lo and q < hi:
            return k * unit
    raise RuntimeError('rounding of %s to %s undecided' % (x, unit))


def _least_h(w, unit):
    """the least multiple h of unit with (9/10) h >= w (w a Fraction or a ball; a ball must decide it)"""
    if isinstance(w, Fr):
        return math.ceil(w * Fr(10, 9) / unit) * unit
    q = w * 10 / 9 / arb(fmpq(unit.numerator, unit.denominator))
    k = math.ceil(float(q.upper()))
    if not (q.upper() <= k and q.lower() > k - 1):
        raise RuntimeError('least h undecided for %s' % w)
    return k * unit


def boxes_by_rule():
    """the boxes formed by the rule of def:appc-layouts from the use intervals: m the midpoint rounded to the nearest
    multiple of 1/1000 (1/10000 in v), a tie to the even multiple; h the least multiple with (9/10) h >= max(y2 - m,
    m - y1); [m - h, m + h], except that each first box in xi starts at xi_0 rounded down to 1/1000 and each first box
    in v at 1/2.  Returns (xi boxes, v boxes) and refuses unless they equal the printed ones of the row."""
    old = flint.ctx.prec; flint.ctx.prec = 256
    xi0 = xi_ball(U_LO).asinh(); xiA = xi_ball(U_STAR).asinh()
    n = len(CXI) + 1
    xb = []
    for i in range(n):
        y1 = xi0 if i == 0 else CXI[i - 1] - DXI
        y2 = xiA if i == n - 1 else CXI[i] + DXI
        A = lambda q: q if not isinstance(q, Fr) else arb(fmpq(q.numerator, q.denominator))
        both = isinstance(y1, Fr) and isinstance(y2, Fr)
        mid = (y1 + y2) / 2 if both else (A(y1) + A(y2)) / 2
        u = Fr(1, 1000)
        m = _round_half_even(mid, u)
        if both:
            w = max(y2 - m, m - y1)
        else:
            a1, a2 = A(y2) - A(m), A(m) - A(y1)
            w = a1 if (a1 > a2) else (a2 if a2 > a1 else None)
            if w is None:
                raise RuntimeError('max undecided in xi box %d' % (i + 1))
        h = _least_h(w, u)
        lo = Fr(_floor1000(xi0), 1000) if i == 0 else m - h
        xb.append((lo, m + h))
    vb = []
    for j in range(len(CV) + 1):
        y1 = V_LO if j == 0 else CV[j - 1] - DV
        y2 = V_HI if j == len(CV) else CV[j] + DV
        u = Fr(1, 10000)
        m = _round_half_even((y1 + y2) / 2, u)
        h = _least_h(max(y2 - m, m - y1), u)
        vb.append((V_LO if j == 0 else m - h, m + h))
    flint.ctx.prec = old
    if xb != XI_BOXES:
        raise RuntimeError('row %s: xi boxes by the rule %s differ from the printed %s' % (ROW, xb, XI_BOXES))
    if vb != V_BOXES:
        raise RuntimeError('v boxes by the rule %s differ from the printed %s' % (vb, V_BOXES))
    return xb, vb


def check_against_bsolv():
    """the exact layout and boxes of the row against B-SOLV's float routines (rep.layout(row's key), cert.use_region),
    and the printed boxes against the rule of def:appc-layouts"""
    import rep, cert
    key_b = ROWS[ROW]['rep']
    boxes_by_rule()
    LB = rep.layout(key_b); L = layout()
    for key in ('xi', 'v'):
        if [tuple(Fr(x) for x in b) for b in LB[key]] != [tuple(b) for b in L[key]]:
            raise RuntimeError('layout %s differs from rep.layout(%s): %s vs %s' % (key, key_b, LB[key], L[key]))
    if [Fr(c) for c in LB['cxi']] != CXI or Fr(LB['dxi']) != DXI or [Fr(c) for c in LB['cv']] != CV or Fr(LB['dv']) != DV:
        raise RuntimeError('cuts differ from rep.layout(%s)' % key_b)
    if Fr(rep.CASES[key_b]['ustar']) != U_STAR:
        raise RuntimeError('u* differs from rep.CASES[%s]' % key_b)
    for (i, j) in elements():
        a = tuple(Fr(x) for x in cert.use_region(LB, i, j)); b = box_B(i, j)
        if a != b:
            raise RuntimeError('box of (%d,%d): cert.use_region %s, exact %s' % (i + 1, j + 1, a, b))
    return True


if __name__ == '__main__':
    for row in (sys.argv[1:] or ['1DA']):
        use_row(row)
        check_against_bsolv()
        L = layout()
        print('row %s, case %s' % (row, ROWS[row]['case']))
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
        print('row %s: boxes follow the rule of def:appc-layouts; layout and boxes agree with rep.layout(%s) and cert.use_region'
              % (row, ROWS[row]['rep']))
