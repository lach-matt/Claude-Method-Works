"""production g-hat of the case (1, D_A) (S/prodprep/run_s1A/out/case.txt, read in place, read only) through prodbg:
the enclosures of cpl.py on boxes of half-width 2^-k (element chart) around the point of element (2, 2) that is the
centre of V0x's tightest 1DA cell, k = 10, 12, 16, beside the provisional background at the same (u, v, x); then the cost per cell at 8 of the
long run's own level-0 cells (S/wpdp/runs/p1A/levels/L00.npz, read only).
usage: prodtest.py   (prints JSON on one line)"""
import sys, os, json, time, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import prodbg as PB          # installs prodbg's dispatcher in cells3
import cpl, cells as CL
import tmk as TK
TK.set_order(3)
S = os.path.dirname(os.path.dirname(HERE))
P = os.path.join(S, 'prodprep', 'run_s1A')
G24 = 2.0 ** -24
t0 = time.process_time()
case = PB.Case(os.path.join(P, 'out', 'case.txt'), os.path.join(P, 's1A.cfg'), '1A',
               digests=os.path.join(P, 'out', 'digests.txt'))
tload = time.process_time() - t0
# V0x's tightest 1DA cell, global chart (t, sigma): its centre in (xi, v)
a = 0.002
xa = math.asinh((-10 + 1) / a); xb = math.asinh((-1.1 + 1) / a); h = (xb - xa) / 2
tc = 0.5 * (-0.304685 - 0.296346); sc = 0.5 * (0.226667 + 0.237333)
xi = xa + h * (tc + 1); v = 0.5 * (sc * (3.5 - 0.5) + 3.5 + 0.5)
E = case.el[(2, 2)]
te = (xi - float(E['m'])) / float(E['h']); se = (v - float(E['mv'])) / float(E['hv'])
c = np.round(np.array([te, se, -0.5]) / G24) * G24
bg = case.bg(2, 2)
out = dict(xi=xi, v=v, elem=[2, 2], centre_elem=c.tolist(), load_cpu=tload, rows={})
for k in (10, 12, 16):
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
    t1 = time.process_time()
    r = cpl.cell_quantities(bg, bx, ['1A'], N=4, mmax=3, want=('M', 'B'))
    out['rows'][k] = dict(cpu=time.process_time() - t1, q={q: float(np.asarray(v_)[0]) for q, v_ in r.items()})
# the provisional background at the same (u, v, x), global chart, half-width 2^-16
tg = (xi - xa) / h - 1; sg = (2 * v - 0.5 - 3.5) / 3.0
cg = np.round(np.array([tg, sg, -0.5]) / G24) * G24
bx = np.array([[[ci - 2.0 ** -16, ci + 2.0 ** -16] for ci in cg]])
r = cpl.cell_quantities(CL.Background(1), bx, ['1A'], N=4, mmax=3, want=('M', 'B'))
out['prov16'] = {q: float(np.asarray(v_)[0]) for q, v_ in r.items()}
# cost at the long run's own cells: 8 level-0 cells of element (2, 2), side A, from S/wpdp/runs/p1A/levels/L00.npz
# (read only), in one batch of 8 as cplmod does by default, couplings and bulk timed apart
L0 = np.load(os.path.join(S, 'wpdp', 'runs', 'p1A', 'levels', 'L00.npz'))
sel = np.nonzero((L0['elem'][:, 0] == 2) & (L0['elem'][:, 1] == 2) & (L0['box'][:, 2, 1] <= 0))[0][:8]
bx = L0['box'][sel]
cost = dict(cells=bx.tolist())
for want in (('M',), ('B',)):
    t1 = time.process_time()
    r = cpl.cell_quantities(bg, bx, ['1A'], N=4, mmax=3, want=want, batch=8)
    cost[want[0]] = dict(cpu_per_cell=(time.process_time() - t1) / len(bx),
                         finite=int(sum(np.all(np.isfinite(np.asarray(v_))) for v_ in r.values())), names=len(r),
                         sample={q: np.asarray(r[q]).tolist() for q in ('M_0', 'M_3', 'H_3', 'B_0_3_1A', 'B_2_3_1A', 'T_lo') if q in r})
out['p1A_cost'] = cost
out['cpu'] = time.process_time() - t0
print(json.dumps(out))
