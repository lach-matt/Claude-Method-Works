import time, numpy as np, cells as CL
rng = np.random.default_rng(3)
ok = True; t_new = t_old = 0.0
for trial in range(12):
    w = 2.0 ** -int(rng.integers(2, 10)); lo = -1 + w * int(rng.integers(0, int(2 / w))); hi = lo + w
    for n in (1, 2, 6, 7, 8, 15, 40, 48):
        for M in (7, 8):
            c0 = time.process_time(); A = CL.remat(lo, hi, n, M); c1 = time.process_time(); B = CL._remat_rig2(lo, hi, n, M); c2 = time.process_time()
            t_new += c1 - c0; t_old += c2 - c1
            same = np.array_equal(A.mid, B.mid) and np.array_equal(A.rad, B.rad)
            # slices of the highest degree
            if n == 48:
                for n2 in (47, 46, 40, 7, 2):
                    C = CL._remat_rig2(lo, hi, n2, M)
                    same = same and np.array_equal(A.mid[:n2 + 1], C.mid) and np.array_equal(A.rad[:n2 + 1], C.rad)
            ok = ok and same
            if not same: print('MISMATCH', lo, hi, n, M)
print('remat identical to rig2 (and lower degrees = leading rows):', ok, '; time new %.2fs old %.2fs' % (t_new, t_old))
