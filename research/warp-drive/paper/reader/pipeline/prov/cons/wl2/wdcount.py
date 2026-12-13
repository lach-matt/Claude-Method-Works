import os, sys, pickle, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wpfrun as WR, face as FC
for seed in (1, 2):
    cov = pickle.load(open(os.path.join(WR.OUT, 'build_s%d_A_base.pkl' % seed), 'rb'))['cover']
    tr = FC.tau_ranges(cov); dom = FC.Domain('A')
    box = {1: [[-0.0539, -0.0234], [0.875, 0.9375], [0.8125, 0.875]], 2: [[-0.0844, -0.0234], [0.75, 0.875], [0.0, 0.125]]}[seed]
    b = np.array(box); m = np.all((cov[:, :, 1] >= b[:, 0]) & (cov[:, :, 0] <= b[:, 1]), axis=1)
    print(seed, len(cov), 'US_HI', dom.US_HI, {dt: int((tr[1] >= dom.US_HI - dt).sum()) for dt in (0.02, 0.05, 0.1, 0.15)},
          'cells meeting the WPF W box', int(m.sum()), 'their tau1_hi min', float(tr[1][m].min()) if m.any() else None,
          'chart t of cells with tau1_hi >= u*-0.15: min', float(cov[tr[1] >= dom.US_HI - 0.15][:, 0, 0].min()))
