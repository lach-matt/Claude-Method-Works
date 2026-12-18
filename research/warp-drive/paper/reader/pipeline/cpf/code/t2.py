import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpf, cpl, tmk as TK, cells as CL
TK.set_order(int(os.environ.get("CPF_K", "3")))
seed = int(sys.argv[1]); c = np.array([float(v) for v in sys.argv[2].split(',')]); ks = [int(k) for k in sys.argv[3].split(',')]
mm = int(sys.argv[4]); cen = len(sys.argv) > 5 and sys.argv[5] == 'c'
bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c] for k in ks])
bg = CL.Background(seed)
tm = {}
c0 = time.process_time()
r = cpf.cell_F(bg, bx, mmax=mm, batch=len(ks), timing=tm, centres=cen)
print(json.dumps(dict(cpu=time.process_time() - c0, tm=tm, ks=ks, vals={k: v.tolist() for k, v in r.items()},
                      vmhwm=[l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0])))
