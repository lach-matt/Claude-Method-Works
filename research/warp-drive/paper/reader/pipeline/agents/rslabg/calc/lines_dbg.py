"""R-SLAB-G diagnostic: the Lines of S_norm at depth 1 -- which base cells are not split, and whether a line's
height (taken from the first cell of its key) agrees with every cell of that key.  usage: lines_dbg.py DUMP2.npz"""
import sys
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/code'
sys.path.insert(0, G)
from fractions import Fraction as Fr
from collections import defaultdict
import validate as V, validate_r2 as VR, integrals as IG
from slabg import Domain, Slabs
D = V.load(sys.argv[1]); st = VR.setup_r(D)
us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau'); C = A.C
S1 = Slabs.uniform(-10, us_fr, 8)
base0 = [i for i in range(len(C)) if C.depth[i] == 0]
uns = [i for i in base0 if not C.splittable(i)]
print('base cells', len(base0), 'not splittable', len(uns), [(C.u0[i], C.u1[i], C.v0[i], C.v1[i]) for i in uns[:5]])
nk = [i for i in base0 if C.splittable(i) and len(C.children(i)) < 4]
print('split cells with fewer than 4 children', len(nk))
for which, key, hi_ in ((1, lambda i: C.v0[i], lambda i: C.v1[i]), (2, lambda i: C.u0[i], lambda i: C.u1[i])):
    L = IG.Lines(A, S1, which, depth=1)
    byk = defaultdict(set)
    for i in L.base:
        byk[key(i)].add((hi_(i), C.depth[i]))
    bad = {k: sorted(v) for k, v in byk.items() if len(set(x[0] for x in v)) > 1}
    print('which', which, 'lines', L.nl, 'keys whose cells disagree on the upper end:', len(bad))
    for k in sorted(bad)[:6]:
        j = sorted(byk).index(k)
        print('   key %.6f: (upper end, depth) %s; line height used %.6f' % (k, bad[k], float(L.h[j])))
    depths = defaultdict(int)
    for i in L.base:
        depths[C.depth[i]] += 1
    print('   depth of the base cells at depth 1:', dict(depths))
