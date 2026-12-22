import sys, os, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpf, cpl, tmk as TK, cells as CL
TK.set_order(3)
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
Z = np.load(S + '/wpd/pilot/s1/store/L00/c00234.npz')
n = int(sys.argv[1]); mm = int(sys.argv[2])
bx = Z['box'][:n]
print(bx.tolist())
bg = CL.Background(1)
tm = {}
c0 = time.process_time()
r = cpf.cell_F(bg, bx, mmax=mm, batch=n, timing=tm, centres=(len(sys.argv) > 3))
print('cpu %.1f' % (time.process_time() - c0), {k: round(v, 1) for k, v in tm.items()})
for k in sorted(r): print(k, r[k])
print('VmHWM', [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')])
