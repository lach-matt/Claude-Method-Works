"""precision driver: boxes of half-widths 2^-k around a point (t, s, x) on the 2^-24 grid; prints every quantity"""
import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpl, tmk as TK, cells as CL
TK.set_order(3)
seed = int(sys.argv[1]); t, s, x = (float(v) for v in sys.argv[2].split(','))
ks = [int(k) for k in sys.argv[3].split(',')]; mm = int(sys.argv[4]); want = tuple(sys.argv[5].split(','))
cases = sys.argv[6].split(',') if len(sys.argv) > 6 else ['%dA' % seed, '%dS' % seed]
g = 2.0 ** -24
c = np.round(np.array([t, s, x]) / g) * g
bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c] for k in ks])
bg = CL.Background(seed)
tm = {}
c0 = time.process_time()
r = cpl.cell_quantities(bg, bx, cases, N=4, mmax=mm, want=want, batch=8, timing=tm)
cpu = time.process_time() - c0
out = dict(seed=seed, centre=c.tolist(), ks=ks, cpu=cpu, timing=tm, vals={k: v.tolist() for k, v in r.items()},
           vmhwm=[l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1])
print(json.dumps(out))
