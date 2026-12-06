import numpy as np, cells as CL, tmk as TK, tier2g as TG
TK.set_order(3)
bg = CL.Background(1)
rng = np.random.default_rng(12)
cap = {}
orig = TG.lam_max_upper
def wrap(lo, hi):
    mu, ok = orig(lo, hi)
    cap.setdefault('calls', []).append((lo.copy(), hi.copy(), mu, ok))
    return mu, ok
TG.lam_max_upper = wrap
bx = []
for (dt, ds, dx) in [(1/64, 1/64, 1/32)]*16:
    t0 = CL.snap(rng.uniform(-1, 1 - dt)); s0 = CL.snap(rng.uniform(-1, 1 - ds)); x0 = CL.snap(rng.uniform(-1, 1 - dx))
    if x0 < 0 < x0 + dx: x0 = CL.snap(-dx)
    bx.append([[t0, t0 + dt], [s0, s0 + ds], [x0, x0 + dx]])
bx = np.array(bx, float)
B = TG.cell_bounds_all(bg, bx)
print('okM', B['lamM0_ok'][0])
for lo, hi, mu, ok in cap['calls']:
    for i in np.nonzero(~ok)[0][:3]:
        mid = 0.5*(lo[i]+hi[i]); rad = 0.5*(hi[i]-lo[i])
        mid = np.triu(mid) + np.triu(mid,1).T; rad = np.triu(rad)+np.triu(rad,1).T
        print('fail: ev', np.linalg.eigvalsh(mid), 'rad max', rad.max(), 'mu', mu[i], 'diag', np.diag(mid))
        print(np.array2string(mid, precision=4)); print(np.array2string(rad, precision=2))
