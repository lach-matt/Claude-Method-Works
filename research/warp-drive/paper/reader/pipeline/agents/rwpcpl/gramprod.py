"""R-WP-CPL: old and corrected gram_top on prodtest's 8 level-0 cells of p1A (element (2,2), side A, production
background of S/prodprep/run_s1A read in place, read only; L00.npz copied into S/rwpcpl).  One pass; each gram call
records both bounds."""
import sys, os, json, time, math, numpy as np
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(R, 'orig', 'code')); sys.path.insert(0, os.path.join(R, 'orig', 'code', 'eng'))
import prodbg as PB
import cpl, cells as CL, tmk as TK
sys.path.insert(0, R)
import gramfix
TK.set_order(3)
S = os.path.dirname(R); P = os.path.join(S, 'prodprep', 'run_s1A')
case = PB.Case(os.path.join(P, 'out', 'case.txt'), os.path.join(P, 's1A.cfg'), '1A', digests=os.path.join(P, 'out', 'digests.txt'))
bg = case.bg(2, 2)
L0 = np.load(os.path.join(R, 'L00.npz'))
sel = np.nonzero((L0['elem'][:, 0] == 2) & (L0['elem'][:, 1] == 2) & (L0['box'][:, 2, 1] <= 0))[0][:8]
bx = L0['box'][sel]
cpl.gram_top = gramfix.gram_top_fixed
t1 = time.process_time()
r = cpl.cell_quantities(bg, bx, ['1A'], N=4, mmax=3, want=('M',), batch=8)
print('cpu %.1f, gram calls %d' % (time.process_time() - t1, len(gramfix.LOG)))
names = ['M_%d_%s' % (m, f) if f != 'full' else 'M_%d' % m for m in range(4) for f in cpl.FAM]
worst = 0
for nm, d in zip(names, gramfix.LOG):
    o = np.sqrt(np.maximum(d['lam_old'], 0)); n = np.sqrt(np.maximum(d['lam_new'], 0))
    rel = (n - o) / o
    worst = max(worst, rel.max())
    print('%-8s old %s\n         new %s\n         rel %s  (short entries %d)' % (nm, np.array2string(o, precision=6), np.array2string(n, precision=6),
          np.array2string(rel, precision=3), d['n_short']))
print('largest (fixed - old)/old over the 8 cells and 16 quantities: %.3e' % worst)
