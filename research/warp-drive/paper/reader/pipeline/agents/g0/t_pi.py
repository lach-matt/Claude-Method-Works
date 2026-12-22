import numpy as np, sys
import sources as S, evalapp as EA
Z = np.load(S.NPZ_R); Cd = {k: Z[k] for k in Z.files}
ch = S.Chart(-4.0, -1.1, 11/20, 8/5)
res, geo, geos, grid = EA.run(Cd, ch, label='Pi', iters=40)
np.savez('pi_res.npz', **{t + '_' + k: v for t in res for k, v in res[t].items()}, u=grid[0], v=grid[1])
for um in (-3.0, -2.0, -1.5):
    EA.run(Cd, ch, label='Pi', umax=um, iters=25, full=False)
