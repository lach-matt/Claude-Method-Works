"""diag3.py -- WP-DN0 diagnostic of b3's enclosure on one sub-box: where the width of the S4 bound comes from.

    python3 diag3.py <case> <case.pkl> <box index (0-based)> <comp> [K] [w]

Prints, for every term of the generated S4 component on the box, the coefficient's sup and Lagrange remainder, the
jet's sup and truncation remainder, and the product's three remainder parts; then the l1 norm of the summed polynomial
part (the cancellation level) against the summed remainders.  Diagnostic only: nothing here is an enclosure written to
the record.
"""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb, arb_mat
import seed, tm


def main():
    casename, pkl, ib, comp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    K = int(sys.argv[5]) if len(sys.argv) > 5 else 16
    w = Fr(sys.argv[6]) if len(sys.argv) > 6 else Fr(1, 20)
    seed.set_prec(256)
    case = tm.Case(casename, pkl)
    boxes = tm.subboxes(case, w)
    e, lo, hi, kind = boxes[ib]
    print('box', ib, 'elem', e, 'xi', float(lo), float(hi), kind, 'K', K)
    sb = tm.SubBox(case, e, lo, hi, K)
    wa = sb.w
    tab = 'S4U' if comp in ('U2', 'U3') else 'S4N'
    tot = None
    for (jet, q, fn) in tm.terms(tab).get(comp, []):
        F, iv, iu, ix = tm.parse_jet(jet)

        def coef_series(S, fn=fn, iu=iu):
            val = fn(S['R'], S['u'], arb(0))
            if iu == 1:
                val = val*S['dxidu']
            return val
        a, ea = sb.coef_tm(coef_series)
        J = sb.jet_tm(F, iv, ix, iu)
        supa = sum((tm.ub(a[j])*wa**j for j in range(K + 1)), arb(0))
        Jc = tm.TM(J.c, arb(0)).sup(wa)
        T = tm.mul_series_tm(a, ea, J, wa)
        Tc = tm.TM(T.c, arb(0)).sup(wa)
        print('%-16s q %d  sup|a| %.3e  ea %.3e | sup|J| %.3e  J.eps %.3e | term poly %.3e  term eps %.3e  (ea*supJ %.3e, '
              'supa*Jeps %.3e)' % (jet, q, float(supa.mid()), float(ea.mid()), float(Jc.mid()), float(J.eps.mid()),
                                  float(Tc.mid()), float(T.eps.mid()), float((ea*Jc).mid()), float((supa*J.eps).mid())))
        term = tm.xmul_tm(T, q, case.MX)
        tot = term if tot is None else tot + term
    P = tm.TM(tot.c, arb(0)).sup(wa)
    rad = arb(0)
    for j in range(tot.c.nrows()):
        for k in range(tot.c.ncols()):
            rad += arb(tot.c[j, k].rad())*wa**j
    print('SUM: poly part l1 %.3e (of which ball radii %.3e)  remainder %.3e' % (float(P.mid()), float(rad.mid()),
                                                                                float(tot.eps.mid())))
    # Taylor coefficients of the seed series on the box (thin centre vs thick), for R and Om2
    thin, thick = sb.series()
    for nm in ('R', 'Om2', 'a', 'dxidu'):
        ct, cT = thin[nm].coeffs(), thick[0][nm].coeffs()   # thick: first piece only (diagnostic)
        print('seed %-6s thin |c_K| %.3e  thick |c_(K+1)| %.3e  thick |c_K| %.3e' %
              (nm, float(abs(ct[K]).mid()) if len(ct) > K else 0.0, float(cT[K + 1].abs_upper().mid()) if len(cT) > K + 1 else 0.0,
               float(cT[K].abs_upper().mid()) if len(cT) > K else 0.0))
    # jet tails
    for F in ('m', 'n', 'R', 's'):
        Pf = sb.full(F, 0, 0)
        rows = []
        for j in (K - 2, K, K + 1, K + 4, K + 10):
            if j < Pf.nrows():
                rows.append('%d:%.2e' % (j, float(sum((tm.ub(Pf[j, k]) for k in range(Pf.ncols())), arb(0)).mid())))
        print('jet %s tau-coefficient l1 by row' % F, ' '.join(rows))


if __name__ == '__main__':
    main()
