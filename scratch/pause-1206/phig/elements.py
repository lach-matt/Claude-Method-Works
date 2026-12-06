"""PHI-G task 4: which elements of each case have a point of U_ij in the tilted domain (P-APPC2 lines 1219-1222: those
need targets, the others none), decided in exact rational arithmetic, and the cell counts and cost of G^rho_ij over them.

The sets.  P-APPC2 (md5 443c510e) eq:appc-regions: D_A = [-10, -2] x [1/2, 7/2], D* = [-10, -11/10] x [1/2, 7/2] in (u, v);
xi = arsinh((u + 1)/a), a = 1/500, so u = -1 + sinh(xi)/500, and the ends xi_0 = -arsinh 4500, xi_A = -arsinh 500,
xi* = -arsinh 50 are u = -10, -2, -11/10 exactly.  U_ij = [c_(i-1) - d, c_i + d] x [c'_(j-1) - d', c'_j + d'] with
c_0 - d := xi_0, c_(n_xi) + d := the region's top, c'_0 - d' := 1/2, c'_(n_v) + d' := 7/2 (def:appc-layout).
Chapter 87 def:tl5-wg-domains (line 2110): for kappa, kappa' in (0, 1/4] with kappa'(v* - 1/2) < u* + 10 and
kappa(u* + 10) < v* - 1/2, tau_1 = u + kappa'(v - 1/2), tau_2 = v + kappa(u + 10),
D^kappa = Dbar cap {tau_1 <= u*} cap {tau_2 <= v*}, Dbar = [-10, u*] x [1/2, v*] (line 2015), here u* = -2 (D_A) or
-11/10 (D*) and v* = 7/2 (the case's region is Dbar).

The reduction (proved here, used below).  On Dbar, u + 10 >= 0 and v - 1/2 >= 0, and tau_1, tau_2 are nondecreasing in u
and in v; so D^kappa is a down-set of Dbar: a point of Dbar below-left of a point of D^kappa is in D^kappa.  U_ij is a
box contained in Dbar (its u-range lies in [-10, u*] since u is increasing in xi and the ends are xi_0 and the top, its
v-range in [1/2, 7/2]).  Hence U_ij meets D^kappa if and only if its lower-left corner (u_lo, v_lo) is in D^kappa, that is
iff kappa' (v_lo - 1/2) <= u* - u_lo and kappa (u_lo + 10) <= v* - v_lo.  D^kappa shrinks as (kappa, kappa') grows, so the
answer depends on the tilt, which the chapter leaves free in (0, 1/4] and the program sets to kappa = kappa' = 1/100
(R-RIG-AUD1 N5, DZ-FIX2): each element has thresholds kappa'_ij := (u* - u_lo)/(v_lo - 1/2) and kappa_ij := (v* - v_lo)/
(u_lo + 10) (infinite when the denominator is 0), and needs targets iff kappa' <= kappa'_ij and kappa <= kappa_ij.  The
default of need_targets is the program's kappa = kappa' = 1/100; the report also gives the answer at 1/4.

phi_ij.  phi = Phi_o(tau_1) + Phi_i(tau_2) (prop:tl5-hf-linear), Phi_o(t) = int_(-10)^t a_o, Phi_i(t) = int_(1/2)^t a_i,
a_o, a_i >= 0: nondecreasing in u and in v.  So the minimum of phi over U_ij cap D^kappa is at the lower-left corner:
phi_ij = Phi_o(tau_1(u_lo, v_lo)) + Phi_i(tau_2(u_lo, v_lo)); phi_11 = Phi_o(-10) + Phi_i(1/2) = 0.  The rates are the
case's (def:tl5-hf-rates, def:tl5-hf4-constants), fixed by no number in the text; so only the corner's tau_1, tau_2 are
given here, and phi_ij >= 0 for every element (f e^(phi_ij/2) >= f: certifying B^Xi_ij <= f is always sufficient).

Exact arithmetic.  u_lo = -1 + sinh(xi_lo)/500 with xi_lo rational < 0 (or u_lo = -10 exactly when i = 1).  With
x = -xi_lo > 0: sinh x >= S_K := sum_(k<=K) x^(2k+1)/(2k+1)! (every term positive), so u_lo <= -1 - S_K/500 =: u_up, a
rational; and sinh x <= e^x/2 <= (sum_(n<=M) x^n/n! + x^(M+1)/(M+1)! / (1 - x/(M+2)))/2, so u_lo >= u_dn, rational.  The
D^kappa conditions are increasing in u, so they are decided on u_up; membership in Dbar on u_dn >= -10.  Every
comparison is between Fractions.

Cell counts (PHI-C's sizes): PHI-C's cells have half-width 2^-5 in t and 2^-4 in sigma and x of ITS chart, phic's global
chart cells.CHART = Chart(-10, -1.1, 0.5, 3.5) (t = (xi - xa)/h - 1, h = (xb - xa)/2 in xi; sigma = (2v - 3.5 - 0.5)/3),
and those widths are the ones PHI-C validated (F3, F4).  'global' counts use those widths (as phic.element_grid does);
'element' counts take the same numbers as half-widths in the element's own chart (t_el = (xi - m_i)/h_i, sigma_el =
(v - m'_j)/h'_j), which is finer by CHART.h/h_i in xi.  x: 2 x 8 = 16 cells over [-1, 1] at 2^-4.  Cost: PHI-C's
measured k <= 3, mu = 1 cost, 9-10 CPU-s per cell (PHI-C section 4)."""
import sys, os, math, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SPECIAL_U = {'xi0': Fr(-10), 'xiA': Fr(-2), 'xiS': Fr(-11, 10)}       # u at xi = -arsinh N: -1 - N/500
REGION = {'1A': ('D_A', Fr(-2)), '2A': ('D_A', Fr(-2)), '2S': ('D*', Fr(-11, 10)), '1S': ('D*', Fr(-11, 10))}
CASES = [('(1, D_A)', '1A', 'final for segments 0-5 (s1A.cfg)'), ('(2, D*)', '2S', 'provisional (P-APPC2 line 1309)'),
         ('(1, D*)', '1S', 'provisional (P-APPC2 line 1309)'), ('(2, D_A)', '2A', 'provisional; layout of (1, D_A)')]
VSTAR = Fr(7, 2)


def sinh_bounds(x, K=60):
    """rational lo <= sinh(x) <= hi for rational x > 0"""
    assert x > 0
    lo = Fr(0); term = x; n = 1
    for k in range(K):
        lo += term
        term = term * x * x / ((n + 1) * (n + 2)); n += 2
    M = 120
    s = Fr(0); t = Fr(1)
    for m in range(M + 1):
        s += t
        t = t * x / (m + 1)
    assert M + 2 > x
    ex_hi = s + t / (1 - x / (M + 2))           # t = x^(M+1)/(M+1)! now
    hi = ex_hi / 2
    assert lo <= hi
    return lo, hi


def u_bounds(e):
    """(u_dn, u_up) rational bounds of u at a xi-end e (a Fraction < 0, or a special end)"""
    if isinstance(e, str):
        return SPECIAL_U[e], SPECIAL_U[e]
    assert e < 0
    slo, shi = sinh_bounds(-e)                  # sinh(e) = -sinh(-e)
    return Fr(-1) - shi / 500, Fr(-1) - slo / 500


def admissible(kap, kapp, ustar):
    return 0 < kap <= Fr(1, 4) and 0 < kapp <= Fr(1, 4) and kapp * (VSTAR - Fr(1, 2)) < ustar + 10 and kap * (ustar + 10) < VSTAR - Fr(1, 2)


def in_D(u_up, u_dn, v, kap, kapp, ustar):
    """corner (u, v) in D^kappa, decided exactly from u_dn <= u <= u_up: True / False / None (undecided)"""
    in_bar = u_dn >= -10 and u_up <= ustar and Fr(1, 2) <= v <= VSTAR
    t1u, t2u = u_up + kapp * (v - Fr(1, 2)), v + kap * (u_up + 10)
    t1d, t2d = u_dn + kapp * (v - Fr(1, 2)), v + kap * (u_dn + 10)
    if in_bar and t1u <= ustar and t2u <= VSTAR:
        return True
    if t1d > ustar or t2d > VSTAR or u_dn > ustar:
        return False
    return None


def elements_of(lay):
    import prodbg as PB
    L = PB.LAYOUTS[lay]
    nxi, nv = len(L['c']) + 1, len(PB.VLAY['c']) + 1
    out = []
    for i in range(1, nxi + 1):
        for j in range(1, nv + 1):
            xlo, xhi = PB.use_xi(lay, i)
            vlo, vhi = PB.use_v(j)
            out.append(dict(i=i, j=j, xi=(xlo, xhi), v=(vlo, vhi), box=L['box'][i - 1], vbox=PB.VLAY['box'][j - 1]))
    return out


def need_targets(lay, kap=Fr(1, 100), kapp=Fr(1, 100)):
    """the (i, j) of layout lay with a point of U_ij in D^kappa (default kappa = kappa' = 1/100, the program's tilt);
    raises if a decision is not reached"""
    name, ustar = REGION[lay]
    assert admissible(kap, kapp, ustar)
    res = []
    for E in elements_of(lay):
        ud, uu = u_bounds(E['xi'][0])
        r = in_D(uu, ud, E['v'][0], kap, kapp, ustar)
        if r is None:
            raise ValueError('undecided at element (%d,%d)' % (E['i'], E['j']))
        if r:
            res.append((E['i'], E['j']))
    return res


def fmt_u(ud, uu):
    return '%.6f' % float(uu) if ud == uu else '[%.6f, %.6f]' % (float(ud), float(uu))


def report(log=sys.stdout):
    import prodbg as PB
    import cells as CL
    import phic as PH
    CH = CL.CHART
    out = {}
    print('global chart cells.CHART: xa %r, xb %r, h %r, va %r, vb %r' % (CH.xa, CH.xb, CH.h, CH.va, CH.vb), file=log)
    for cname, lay, status in CASES:
        name, ustar = REGION[lay]
        L = PB.LAYOUTS[lay]
        print('\n== case %s, layout %s (%s), region %s: u* = %s, v* = %s; %s' % (cname, lay, 'n_xi %d, n_v 2' % (len(L['c']) + 1),
              name, ustar, VSTAR, status), file=log)
        for kk in (Fr(1, 4), Fr(1, 100)):
            print('   kappa = kappa\' = %s admissible: %s (kappa\'(v* - 1/2) = %s < u* + 10 = %s; kappa(u* + 10) = %s < v* - 1/2 = 3)'
                  % (kk, admissible(kk, kk, ustar), kk * 3, ustar + 10, kk * (ustar + 10)), file=log)
        rows = []
        tot = dict(glob=0, elem=0)
        for E in elements_of(lay):
            i, j = E['i'], E['j']
            ud, uu = u_bounds(E['xi'][0]); hd, hu = u_bounds(E['xi'][1])
            vlo, vhi = E['v']
            # thresholds (exact rational bounds from u_dn <= u_lo <= u_up)
            thr_kp = None if vlo == Fr(1, 2) else ((ustar - uu) / (vlo - Fr(1, 2)), (ustar - ud) / (vlo - Fr(1, 2)))
            thr_k = None if ud == -10 == uu else ((VSTAR - vlo) / (uu + 10), (VSTAR - vlo) / (ud + 10))
            r = {}
            for kk in (Fr(1, 4), Fr(1, 100)):
                r[str(kk)] = in_D(uu, ud, vlo, kk, kk, ustar)
            # the whole of U_ij in D^kappa? (upper-right corner)
            whole = {str(kk): in_D(hu, hd, vhi, kk, kk, ustar) for kk in (Fr(1, 4), Fr(1, 100))}
            # tau at the lower-left corner, kappa = kappa' = 1/100 (the program's value; the chapter's is free)
            kk = Fr(1, 100)
            t1 = (float(ud + kk * (vlo - Fr(1, 2))), float(uu + kk * (vlo - Fr(1, 2))))
            t2 = (float(vlo + kk * (ud + 10)), float(vlo + kk * (uu + 10)))
            # cell counts
            xa, xb = PB.xi_arb(E['xi'][0]), PB.xi_arb(E['xi'][1])
            dxi_hi = float(PB.arb_hi(xb - xa))
            m, h = (E['box'][0] + E['box'][1]) / 2, (E['box'][1] - E['box'][0]) / 2
            mv, hv = (E['vbox'][0] + E['vbox'][1]) / 2, (E['vbox'][1] - E['vbox'][0]) / 2
            dv = vhi - vlo
            nt_g = math.ceil(dxi_hi / CH.h / (2 * 2.0 ** -5)); ns_g = math.ceil(float(dv) * 2 / (CH.vb - CH.va) / (2 * 2.0 ** -4))
            nt_e = math.ceil(dxi_hi / float(h) / (2 * 2.0 ** -5)); ns_e = math.ceil(float(dv / hv) / (2 * 2.0 ** -4))
            nx = 16
            # phic's own count (its float layout tables) for the global chart, as a cross-check
            phl = {'1A': 'A', '2A': 'A', '2S': 'S2', '1S': 'S1'}[lay]
            try:
                g_ph = PH.element_grid(phl, i - 1, j - 1)
                nph = g_ph[0] * g_ph[1] * 2 * g_ph[2]
            except Exception as ex:
                g_ph, nph = None, None
            cg, ce = nt_g * ns_g * nx, nt_e * ns_e * nx
            need = r['1/100'] is True
            if need:
                tot['glob'] += cg; tot['elem'] += ce
            row = dict(i=i, j=j, xi=[str(E['xi'][0]), str(E['xi'][1])], u_lo=[str(ud), str(uu)] if ud != uu else str(uu),
                       v=[str(vlo), str(vhi)], need_1_4=r['1/4'], need_1_100=r['1/100'], whole_1_4=whole['1/4'],
                       whole_1_100=whole['1/100'], tau1_corner=t1, tau2_corner=t2, h_el=str(h), hv_el=str(hv),
                       kappa_prime_threshold=None if thr_kp is None else [float(thr_kp[0]), float(thr_kp[1])],
                       kappa_threshold=None if thr_k is None else [float(thr_k[0]), float(thr_k[1])],
                       cells_global=[nt_g, ns_g, nx, cg], cells_element=[nt_e, ns_e, nx, ce], phic_element_grid=g_ph, phic_count=nph)
            rows.append(row)
            print('   element (%d,%d): U = xi [%s, %s] x v [%s, %s]; u_lo %s; corner in D^kappa: kappa = 1/4 %s, 1/100 %s '
                  '-> %s; U_ij inside D^kappa: %s / %s; tau_1, tau_2 at the corner (kappa = 1/100): %.4f, %.4f%s'
                  % (i, j, E['xi'][0], E['xi'][1], vlo, vhi, fmt_u(ud, uu), r['1/4'], r['1/100'],
                     'kappa = 1/100: NEEDS TARGETS' if need else 'kappa = 1/100: needs none', whole['1/4'], whole['1/100'], t1[1], t2[1],
                     '; phi_11 = 0' if (i, j) == (1, 1) else ''), file=log)
            print('      thresholds: kappa\'_ij %s, kappa_ij %s' % (
                'none (v_lo = 1/2)' if thr_kp is None else '[%.6f, %.6f]' % (float(thr_kp[0]), float(thr_kp[1])),
                'none (u_lo = -10)' if thr_k is None else '[%.6f, %.6f]' % (float(thr_k[0]), float(thr_k[1]))), file=log)
            print('      cells at (2^-5, 2^-4, 2^-4): global chart %d x %d x %d = %d (phic.element_grid %s = %s); element chart '
                  '(h_i %s, h\'_j %s) %d x %d x %d = %d' % (nt_g, ns_g, nx, cg, g_ph, nph, h, hv, nt_e, ns_e, nx, ce), file=log)
        tot['need_1_4'] = [(rw['i'], rw['j']) for rw in rows if rw['need_1_4'] is True]
        tot['glob_1_4'] = sum(rw['cells_global'][3] for rw in rows if rw['need_1_4'] is True)
        tot['elem_1_4'] = sum(rw['cells_element'][3] for rw in rows if rw['need_1_4'] is True)
        print('   at kappa = kappa\' = 1/4 the elements needing targets are %s: %d cells (global), %d (element)' % (
            tot['need_1_4'], tot['glob_1_4'], tot['elem_1_4']), file=log)
        print('   total over the elements that need targets (kappa = 1/100): %d cells (global-chart widths, PHI-C\'s), %d (element-chart widths); '
              'at 9-10 CPU-s per cell: %.1f-%.1f CPU-hours (global), %.1f-%.1f (element)'
              % (tot['glob'], tot['elem'], tot['glob'] * 9 / 3600, tot['glob'] * 10 / 3600, tot['elem'] * 9 / 3600,
                 tot['elem'] * 10 / 3600), file=log)
        out[cname] = dict(layout=lay, status=status, rows=rows, total=tot, need=need_targets(lay))
    return out


if __name__ == '__main__':
    res = report()
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'elements.json'), 'w'), indent=1, default=str)
