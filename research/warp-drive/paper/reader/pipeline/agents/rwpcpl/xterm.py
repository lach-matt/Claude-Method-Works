"""R-WP-CPL: finding 2's size: bfloat's B_3_3 with and without the b d_x zb term, at the test point and at the four
precv centres (FLOAT)"""
import sys, os
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(R, 'orig', 'code')); sys.path.insert(0, os.path.join(R, 'orig', 'code', 'eng'))
import bfloat as BF
for seed, case, p in ((1, '1A', (-0.03, -0.27, -0.9)), (1, '1A', (-0.300516, 0.232, -0.5)), (1, '1S', (0.744248, 0.417567, -0.5)),
                      (2, '2A', (-0.819645, -0.248, -0.5)), (2, '2S', (-0.661715, 0.621, -0.5))):
    r = BF.run(seed, [p], [case])[0]
    a, b = r['B_3_3_%s' % case], r['B_3_3_noxterm_%s' % case]
    print('%s %s B_3_3 %.10g  no x-term %.10g  difference %.3e (relative %.3e)' % (case, p, a, b, a - b, (a - b) / a))
