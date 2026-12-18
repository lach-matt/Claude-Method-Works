"""diag4.py -- WP-DN0 diagnostic: the Lagrange remainder of one seed coefficient on one sub-box, against the order N
and against splitting the thick box into P pieces.  Diagnostic only; nothing here enters the record.

    python3 diag4.py <case> <case.pkl> <box index> [K] [w]
"""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb
import seed, tm


def main():
    casename, pkl, ib = sys.argv[1], sys.argv[2], int(sys.argv[3])
    K = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    w = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(1, 20)
    seed.set_prec(256)
    case = tm.Case(casename, pkl)
    e, lo, hi, kind = tm.subboxes(case, w)[ib]
    sb = tm.SubBox(case, e, lo, hi, K)
    M = tm.TAIL_M
    thin = seed.seed_xi_series(sb.xc, K + M)
    jet, q, fn = [t for t in tm.terms('S4N')['11'] if t[0] == 'J_m_v0_u1_x0'][0]
    f = lambda S: fn(S['R'], S['u'], arb(0))*S['dxidu']
    cf = f(thin).coeffs()
    print('box', ib, 'xi', float(lo), float(hi), 'w', float(sb.w.mid()))
    for P in (1, 4, 16, 64):
        mx = [arb(0)]*(K + M + 2)
        for p in range(P):
            a_ = A(lo + (hi - lo)*p/P)
            b_ = A(lo + (hi - lo)*(p + 1)/P)
            th = f(seed.seed_xi_series(a_.union(b_), K + M + 1)).coeffs()
            for N in range(K + M + 2):
                u = th[N].abs_upper()
                if u > mx[N]:
                    mx[N] = u
        rows = []
        acc = arb(0)
        wp = sb.w**(K + 1)
        for N in range(K + 1, K + M + 2):
            cand = acc + mx[N]*wp
            if N in (K + 1, K + 5, K + 10, K + 15, K + 20, K + 28):
                rows.append('N%d:%.1e' % (N, float(cand.mid())))
            if N < len(cf):
                acc += cf[N].abs_upper()*wp
            wp *= sb.w
        print('P %3d' % P, ' '.join(rows), ' thin c_17 %.1e c_40 %.1e' % (float(abs(cf[17]).mid()), float(abs(cf[40]).mid())))


def A(q):
    return arb(q.numerator)/q.denominator


if __name__ == '__main__':
    main()
