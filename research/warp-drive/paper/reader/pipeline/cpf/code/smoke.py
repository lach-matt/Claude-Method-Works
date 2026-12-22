import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpl, tmk as TK, cells as CL
TK.set_order(3)
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
Z = np.load(S + '/wpd/pilot/s1/store/L00/c00234.npz')
bx = Z['box'][:int(sys.argv[1])]
mm = int(sys.argv[2]); want = tuple(sys.argv[3].split(','))
bg = CL.Background(1)
tm = {}
c0 = time.process_time()
r = cpl.cell_quantities(bg, bx, ['1A', '1S'], N=4, mmax=mm, want=want, timing=tm)
print('cpu %.1f' % (time.process_time() - c0), tm)
for k in sorted(r): print(k, np.round(r[k], 6))
print('VmHWM', [l for l in open('/proc/self/status') if l.startswith('VmHWM')])
