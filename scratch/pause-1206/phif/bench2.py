"""PHI-F: stage 1's cost against the batch size.  usage: bench2.py KMAX DEEP NC1,NC2,... out.json
cells: nc default-size cells (2^-5, 2^-4, 2^-4) of seed 2's element S2(1,0), side A, in a row along t then sigma."""
import sys, os, json, time, resource, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL, C3, TK

kmax = int(sys.argv[1]); deep = None if sys.argv[2] == 'off' else int(sys.argv[2])
ncs = [int(a) for a in sys.argv[3].split(',')]; outp = sys.argv[4]
bg = CL.Background(2)


def cpu():
    r = resource.getrusage(resource.RUSAGE_SELF); return r.ru_utime + r.ru_stime


res = []
for nc in ncs:
    cells = []
    for a in range(nc):
        t0 = 0.0 + 2 ** -4 * (a % 12); s0 = -1.0 + 2 ** -3 * (a // 12)
        cells.append([[t0, t0 + 2 ** -4], [s0, s0 + 2 ** -3], [-0.25, -0.125]])
    cells = np.array(cells)
    TK.set_order(3)
    c0 = cpu(); w0 = time.time()
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, kmax)
    c1 = cpu()
    Sd = PH.Side(F, Ut, Xt, kmax, 'A')
    c2 = cpu()
    tm = {}
    t_ = time.time(); cw0 = cpu()
    S1 = PH.stage1(Sd, kmax, tm, lin=True, deep=deep)
    c3 = cpu()
    r = dict(nc=nc, deep=deep, kmax=kmax, cpu_jets=c1 - c0, cpu_side=c2 - c1, cpu_stage1=c3 - c2, wall_stage1=time.time() - t_,
             tm=tm, maxrss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
    print(json.dumps(r), flush=True)
    res.append(r)
    del S1, Sd, F
    json.dump(res, open(outp, 'w'), indent=1)
