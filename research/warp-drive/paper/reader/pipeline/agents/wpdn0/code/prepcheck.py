"""prepcheck.py -- WP-DN0: dry check of the (2, D*) and (1, D*) layouts before their productions exist.

    python3 prepcheck.py [w]

For each case it builds the layout, the blend windows, xi* = xi(u*), and b3's sub-box cover of [xi_lo, xi*] at width w
(default 1/20), with every assertion tm.subboxes makes (each sub-box inside its element box(es), xi_lo below xi(-10));
then the seed on each sub-box's u-range (b5's thick seed) and the (3.5) factors A_c, which must be finite.  It reads
no production output.  Prints the counts b3 and b5 would meet.
"""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb
import seed, caseio, tm


class Stub(object):
    def __init__(self, name):
        self.L = caseio.layout(name)


def main():
    w = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(1, 20)
    seed.set_prec(256)
    for name in ('2Ds', '1Ds', '1DA', 'pilot'):
        st = Stub(name)
        L = st.L
        wins = tm.windows(st)
        xs = tm.xi_star(st)
        boxes = tm.subboxes(st, w)
        npure = sum(1 for b in boxes if b[3] == 'pure')
        ok = True
        nb5 = 0
        for (e, lo, hi, kind) in boxes:
            ulo, uhi = seed.u_of_xi(tm.A(lo)), seed.u_of_xi(tm.A(hi))
            a_, b_ = ulo.lower(), uhi.upper()
            if b_ < -10 or a_ > tm.A(L['ustar']):
                continue
            a_ = arb(-10) if a_ < -10 else a_
            b_ = tm.A(L['ustar']) if b_ > tm.A(L['ustar']) else b_
            S = seed.seed(a_.union(b_))
            for c in ('uu', 'vv', 'ux', 'xx'):
                import b5
                v = b5.Afac(c, S)
                ok = ok and v.is_finite()
            ok = ok and S.Om2.is_finite() and S.c.lower() > 0
            nb5 += 1
        print('%-5s seed %d u* %s  elements %d  windows %s  xi* %s  sub-boxes %d (%d pure, %d window)  b5 pieces %d  '
              'seed and A_c finite: %s' % (name, L['seed'], L['ustar'], len(L['xi']),
                                          [(float(a), float(b)) for a, b in wins], xs.str(8), len(boxes), npure,
                                          len(boxes) - npure, nb5, ok))
    print('PREPCHECK DONE')


if __name__ == '__main__':
    main()
