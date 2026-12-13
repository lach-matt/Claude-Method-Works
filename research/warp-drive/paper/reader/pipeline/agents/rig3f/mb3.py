import time, numpy as np, ball as BL
rng = np.random.default_rng(1)
nt, ns, nx, M0, M1, M2 = 41, 49, 16, 8, 8, 7
Cd = BL.Ball(rng.standard_normal((nt, ns, nx)), np.abs(rng.standard_normal((nt, ns, nx))) * 1e-16)
for u in (26, 64):
    Bt = BL.Ball(rng.standard_normal((u, nt, M0)), np.abs(rng.standard_normal((u, nt, M0))) * 1e-16)
    for rep in range(2):
        c0 = time.process_time()
        for _ in range(10): D = BL.einsum('ijk,uim->umjk', Cd, Bt)
        t1 = (time.process_time() - c0) / 10
    # direct matmul
    C2 = Cd.mid.reshape(nt, ns * nx); aC = np.abs(C2); rC = Cd.rad.reshape(nt, ns * nx)
    W1 = rC + (nt + 2) * 4.4e-16 * aC; W2 = aC + rC
    for rep in range(2):
        c0 = time.process_time()
        for _ in range(10):
            BT = Bt.mid.transpose(0, 2, 1).reshape(u * M0, nt)
            m = BT @ C2
            r = np.abs(BT) @ W1 + Bt.rad.transpose(0, 2, 1).reshape(u * M0, nt) @ W2
        t2 = (time.process_time() - c0) / 10
    print('u %d: ball.einsum %.2f ms, matmul %.2f ms, flop rate %.1f GF/s, maxdiff %.2g' % (u, 1e3 * t1, 1e3 * t2, 3 * 2 * u * M0 * nt * ns * nx / t2 / 1e9, np.abs(m.reshape(u, M0, ns, nx) - D.mid).max()))
# step 2 batched: (p, M0, ns, nx) x (p, ns, M1)
for p in (52, 128):
    Dt = BL.Ball(rng.standard_normal((p, M0, ns, nx)), 1e-16 * np.ones((p, M0, ns, nx)))
    Bs = BL.Ball(rng.standard_normal((p, ns, M1)), 1e-16 * np.ones((p, ns, M1)))
    for rep in range(2):
        c0 = time.process_time()
        for _ in range(10): D = BL.einsum('pmjk,pjn->pmnk', Dt, Bs)
        t1 = (time.process_time() - c0) / 10
    for rep in range(2):
        c0 = time.process_time()
        for _ in range(10):
            BsT = Bs.mid.transpose(0, 2, 1)[:, None]           # (p, 1, M1, ns)
            m = np.matmul(BsT, Dt.mid)                         # (p, M0, M1, nx)
            aB = np.abs(Bs.mid).transpose(0, 2, 1)[:, None]; rB = Bs.rad.transpose(0, 2, 1)[:, None]
            r = np.matmul(aB, Dt.rad + 1e-14 * np.abs(Dt.mid)) + np.matmul(rB, np.abs(Dt.mid) + Dt.rad)
        t2 = (time.process_time() - c0) / 10
    print('p %d: ball.einsum %.2f ms, bcast matmul %.2f ms, maxdiff %.2g' % (p, 1e3 * t1, 1e3 * t2, np.abs(m - D.mid).max()))
