"""PHI-F: profile one k <= 4 cell at the case mu (seed 2 u* validation cell v2_S210_0), deep = argv[1] ('off' or n0)"""
import sys, os, time, json, resource, cProfile, pstats, io, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL
dp = sys.argv[1]; dp = None if dp == 'off' else int(dp)
outp = sys.argv[2]
bg = CL.Background(2)
cells = np.array([[[0.9375, 1.0], [-1.0, -0.9375], [-0.25, -0.1875]]])
pr = cProfile.Profile()
t0 = time.time()
pr.enable()
out, tm = PH.gphi_cells(bg, cells, PH.LAY['S2']['h'][1], PH.HV[0], 3e-6, 4, 0, K=3, method='tm', nb=4, deep=dp)
pr.disable()
r = resource.getrusage(resource.RUSAGE_SELF)
res = dict(deep=dp, wall=time.time() - t0, cpu=r.ru_utime + r.ru_stime, maxrss=r.ru_maxrss / 1024, tm=tm,
           Gmax=[float(out[k]['Gmax'][0]) for k in range(5)], Gw=[float(out[k]['Gw'][0]) for k in range(5)])
print(json.dumps(res, default=str), flush=True)
s = io.StringIO(); pstats.Stats(pr, stream=s).sort_stats('cumulative').print_stats(45); print(s.getvalue())
s = io.StringIO(); pstats.Stats(pr, stream=s).sort_stats('tottime').print_stats(35); print(s.getvalue())
json.dump(res, open(outp, 'w'), indent=1, default=str)
