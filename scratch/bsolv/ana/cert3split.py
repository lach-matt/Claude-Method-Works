# cert3 (prop:appc-element-bound) on a sub-box of an element's use region in (t, sigma): the certificate of U_ij is the
# largest over boxes covering it (a sup over a union is the largest sup). The solver's cert3.py and N-APP1's modules are
# used unchanged; only cert.use_region is replaced by the given box.
#   cert3split.py --majorant case table i j tc th sc sh rho1,rho2,rho3 ...
#   cert3split.py case table i j tc th sc sh N1 N2 N3 rho1 rho2 rho3 prec K out.json
import sys, os, json
from fractions import Fraction as Fr
SOL = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver'
sys.path.insert(0, SOL)
import cert3
a = sys.argv[1:]
maj = a[0] == '--majorant'
if maj: a = a[1:]
case, table, i, j = a[0], a[1], int(a[2]) - 1, int(a[3]) - 1
sub = tuple(Fr(q) for q in a[4:8])
full = cert3.cert.use_region(cert3.rep.layout(case), i, j)
assert -1 <= sub[0] - sub[1] and sub[0] + sub[1] <= 1 and -1 <= sub[2] - sub[3] and sub[2] + sub[3] <= 1, sub   # within the element box
cert3.cert.use_region = lambda L, ii, jj: sub
if maj:
    rhos = [tuple(float(q) for q in r.split(',')) for r in a[8:]]
    cert3.majorant_only(case, table, i, j, rhos); sys.exit(0)
N = tuple(int(q) for q in a[8:11]); rho = tuple(float(q) for q in a[11:14]); prec, K = int(a[14]), int(a[15])
r = cert3.certify(case, table, i, j, N, rho, prec, K)
r['sub'] = [str(q) for q in sub]; r['use_region'] = [str(q) for q in full]
json.dump(r, open(a[16], 'w'), indent=1)
