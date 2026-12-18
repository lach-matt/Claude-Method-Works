"""tracemalloc peak per statement of cpfp.algebra: usage prof3.py SEED t,s,x K MMAX NC"""
import sys, os, time, json, inspect, tracemalloc, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpfp, cpf, cpl, tmk as TK, cells as CL, che as CH
TK.set_order(3)
seed = int(sys.argv[1]); c = np.array([float(v) for v in sys.argv[2].split(',')]); k = float(sys.argv[3]); mm = int(sys.argv[4]); nc = int(sys.argv[5])
bx = np.array([[[ci - 2.0 ** -k + 2.0 ** (1 - k) * j * (d == 0), ci + 2.0 ** -k + 2.0 ** (1 - k) * j * (d == 0)] for d, ci in enumerate(c)] for j in range(nc)])
bg = CL.Background(seed)
N = max(5, mm + 3)
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, 'A', N)
C = CH.Chart(F, Ut, Xt, N, side='A'); V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0)
WS = cpfp.WordSet(mm + 1); B0 = cpfp.Background0(C, V0, Fm)
h, Dh, DDh = cpfp.word_inputs(C, V0, Fm, B0, WS)
src = inspect.getsource(cpfp.algebra).split('\n')
out = []
LOG = []
def chk(tag):
    cur, pk = tracemalloc.get_traced_memory()
    LOG.append((tag, cur >> 20, pk >> 20)); tracemalloc.reset_peak()
for i, l in enumerate(src):
    out.append(l)
    st = l.strip()
    if i > 0 and l.startswith('    ') and not l.startswith('     ') and st and not st.startswith(('return', '#', 'for')) and not l.rstrip().endswith((',', '(', '\\')) and src[i+1:i+2] and not src[i+1].startswith('        '):
        out.append('    chk(%r)' % ('L%d ' % i + st[:40]))
code = '\n'.join(out)
ns = dict(vars(cpfp)); ns['chk'] = chk
exec(code, ns)
tracemalloc.start()
chk('begin')
ops = ns['algebra'](WS, h, Dh, DDh, B0, V0.nc)
chk('end')
for t in LOG:
    print('%-55s cur %6d MB  peak-in-step %6d MB' % t)
