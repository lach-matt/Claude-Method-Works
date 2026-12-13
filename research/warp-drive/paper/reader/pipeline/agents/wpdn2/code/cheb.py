#!/usr/bin/env python3
"""WP-DN2: sup over x in [-1, 1] from values at Chebyshev nodes plus an analytic tail (the interface for the hierarchy).

THEOREM used (proved in the report, section "Interpolation"):  let x_i = cos((2i+1) pi / (2n)), i = 0..n-1, and let
f = p + g on [-1, 1] with p a polynomial of degree <= n - 1 and g analytic in the open Bernstein ellipse E_rho
(rho > 1, foci +-1, semi-axes (rho +- 1/rho)/2), continuous on its closure, |g| <= M on dE_rho.  Then
    sup_[-1,1] |f| <= Lam_n max_i |f(x_i)| + (1 + Lam_n) 2 M rho^(1-n) / (rho - 1),       Lam_n <= 2n.
(I_n p = p; |g - I_n g| <= (1 + Lam_n) E_{n-1}(g); the Chebyshev coefficients of g satisfy |a_k| <= 2 M rho^-k;
|l_i(cos t)| = |cos nt| sin t_i / (n |cos t - cos t_i|) <= sin t_i / |sin((t + t_i)/2)| <= 2 max(sin, cos)(t_i/2) <= 2.)

sup_enclose(values, n, M, rho, deg_poly) is the call: values[i] an upper bound of |f(x_i)| for EVERY i (a missing
node is refused), M an upper bound of |g| on dE_rho (from devr box runs covering dE_rho), deg_poly the degree of the
polynomial part (refused if > n - 1).  It returns a PROVED upper bound (an exact arb) of sup |f|.

cover_check(boxes, rho) checks that boxes (acb balls) cover the upper half of dE_rho in the parametrisation used by
devr.box_center_radius (each arc theta in [ib, ib+1] pi/nb lies in box ib), so that with conjugate symmetry (g real on
the real axis, so |g(conj z)| = |g(z)|) they cover dE_rho.
"""
from flint import arb, acb, ctx


def ub(a):
    a = abs(a)
    return a.mid() + a.rad()


def nodes(n):
    return [((2 * i + 1) * arb.pi() / (2 * n)).cos() for i in range(n)]


def lebesgue_bound(n):
    """Lam_n <= 2n for the first-kind nodes (proof in the module docstring and the report)"""
    return arb(2 * n)


def lebesgue_rivlin(n):
    """for the record only: Lam_n = (1/n) sum_{k=1}^n cot((2k-1) pi/(4n)) (Ehlich-Zeller / Rivlin), not used"""
    s = arb(0)
    for k in range(1, n + 1):
        s += 1 / ((2 * k - 1) * arb.pi() / (4 * n)).tan()
    return s / n


def tail(n, M, rho):
    rho = arb(rho)
    L = lebesgue_bound(n)
    return ub((1 + L) * 2 * arb(M) * rho ** (1 - n) / (rho - 1))


def sup_enclose(values, n, M, rho, deg_poly):
    if len(values) != n or any(v is None for v in values):
        raise ValueError('sup_enclose: %d of %d node values present' % (sum(v is not None for v in values), n))
    if deg_poly > n - 1:
        raise ValueError('sup_enclose: polynomial degree %d > n - 1 = %d' % (deg_poly, n - 1))
    if not arb(rho) > 1:
        raise ValueError('rho must exceed 1')
    vmax = arb(0)
    for v in values:
        u = ub(arb(v))
        vmax = vmax if u < vmax else u
    return ub(lebesgue_bound(n) * vmax) + tail(n, M, rho)


def ellipse_point(rho, th):
    rho = arb(rho)
    return (rho * acb(th.cos(), th.sin()) + acb(th.cos(), -th.sin()) / rho) / 2


def cover_check(boxes, rho, nb, nsub=64):
    """boxes[ib] = acb ball; checks that every arc [ib, ib+1] pi/nb is inside box ib: the arc is split into nsub
    pieces, each enclosed by an acb ball (centre +- (piece half-width) max|z'|), and each piece must lie in the box"""
    rho = arb(rho)
    dmax = (rho + 1 / rho) / 2
    for ib in range(nb):
        B = boxes[ib]
        for s in range(nsub):
            t0 = arb.pi() * (ib + arb(s) / nsub) / nb
            t1 = arb.pi() * (ib + arb(s + 1) / nsub) / nb
            c = ellipse_point(rho, (t0 + t1) / 2)
            r = ub((t1 - t0) / 2 * dmax)
            piece = acb(arb(c.real.mid(), ub(abs(c.real - c.real.mid())) + r),
                        arb(c.imag.mid(), ub(abs(c.imag - c.imag.mid())) + r))
            if not B.contains(piece):
                return False, ib
    return True, None


def selftest():
    """sup_enclose on known functions, with controls that must fail"""
    ctx.prec = 256
    lines, ok = [], True
    n, rho = 40, arb(2)
    xs = nodes(n)
    # f = 1/(x - 3) + x^5: g = 1/(x-3) analytic inside E_2 (|x| <= 1.25 on the real axis < 3); on dE_2, |x - 3| >= 1.75
    g = lambda x: 1 / (x - 3)
    p = lambda x: x ** 5
    vals = [abs(g(x) + p(x)) for x in xs]
    M = 1 / arb('1.75')
    b = sup_enclose(vals, n, M, rho, 5)
    true = arb(0)
    for k in range(2001):
        x = -1 + arb(2) * k / 2000
        v = abs(g(x) + p(x))
        true = true if v.mid() < true.mid() else v
    good = b >= true
    lines.append('sup_enclose(1/(x-3) + x^5, n=40): bound %s >= sampled max %s: %s' % (b.str(8), true.str(8), good))
    ok &= good
    # control: a node value perturbed downward (the value at the maximiser x = 1 region) -- the bound must drop below
    # the true sup when the node values are replaced by a function that is wrong near x = 1
    vals2 = [v * 0 if i == 0 else v for i, v in enumerate(vals)]
    b2 = sup_enclose(vals2, n, M, rho, 5)
    lines.append('control, perturbed node value (x_0 -> 0): bound %s, still >= true? %s (the bound is only as good as '
                 'its node values)' % (b2.str(8), b2 >= true))
    # control: a function whose polynomial part exceeds n - 1 is refused
    try:
        sup_enclose(vals, n, M, rho, n)
        lines.append('control, degree n: NOT refused')
        ok = False
    except ValueError:
        lines.append('control, degree n: refused')
    # control: a missing node is refused
    try:
        sup_enclose(vals[:-1] + [None], n, M, rho, 5)
        lines.append('control, missing node: NOT refused')
        ok = False
    except ValueError:
        lines.append('control, missing node: refused')
    # control: a lowered tail majorant with a function whose sup is attained between nodes: f = T_n(x)/1 (0 at every
    # node, sup 1); g = T_n is analytic with |T_n| <= (rho^n + rho^-n)/2 on dE_rho; with that M the bound is >= 1,
    # with M lowered by 10^6 it is < 1, so the lowered majorant gives a false bound
    Tn = lambda x: (n * x.acos()).cos()
    vals3 = [abs(Tn(x)) for x in xs]
    Mt = (rho ** n + rho ** -n) / 2
    b3 = sup_enclose(vals3, n, Mt, rho, 0)
    b4 = sup_enclose(vals3, n, Mt / 10 ** 6, rho, 0)
    lines.append('T_n: bound with the true majorant %s >= 1: %s; control, majorant / 1e6: bound %s < 1 (false): %s'
                 % (b3.str(5), b3 >= 1, b4.str(5), b4 < 1))
    ok &= bool(b3 >= 1) and bool(b4 < 1)
    lines.append('Lam_n bound 2n = %d; Rivlin exact Lam_n (record only) = %s' % (2 * n, lebesgue_rivlin(n).str(10)))
    return ok, lines


if __name__ == '__main__':
    ok, lines = selftest()
    print('\n'.join(lines))
    print('cheb selftest', 'PASS' if ok else 'FAIL')
