"""RIG-LIE2: the program's k3 (floats) at the boundary of D^kappa: for each (sigma, x) node pair, k3 along the t nodes,
interpolated (piecewise linear in u; beyond the last node, linear extrapolation from the last two, flagged) to
u_b(v) = min(u* - kappa (v - 1/2), (7/2 - v)/kappa - 10); max over (sigma, x).  -> bdry_interp.json"""
import json, glob, numpy as np
KAP = 0.01
out = {}
CS = {('1', '-2.0'): '1A', ('2', '-2.0'): '2A', ('1', '-1.1'): '1S', ('2', '-1.1'): '2S'}
for fn in sorted(glob.glob('k3n_s*_*.npz')):
    p = fn[:-4].split('_'); sd, us, var = p[1][1:], p[2], p[3]
    Z = np.load(fn)
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']
    sh = (len(tg), len(sg), len(xg))
    U = Z['U'].reshape(sh); V = Z['V'].reshape(sh); k3 = Z['k3'].reshape(sh)
    ust = float(us)
    best = (-1, None); bestN = (-1, None)
    for j in range(sh[1]):
        v = V[0, j, 0]
        ub = min(ust - KAP * (v - 0.5), (3.5 - v) / KAP - 10.0)
        u = U[:, j, 0]
        for k in range(sh[2]):
            f = k3[:, j, k]
            inn = u <= ub - KAP * 0 
            # D^kappa test at the nodes (tau_1 and tau_2)
            ok = (u + KAP * (v - 0.5) <= ust) & (v + KAP * (u + 10) <= 3.5)
            if ok.any():
                fn_ = f[ok].max()
                if fn_ > bestN[0]: bestN = (fn_, (float(tg[ok][np.argmax(f[ok])]), float(sg[j]), float(xg[k])))
            if ub >= u[-1]:
                val = f[-1] + (f[-1] - f[-2]) / (u[-1] - u[-2]) * (ub - u[-1]); ext = True
            else:
                i = np.searchsorted(u, ub) - 1
                val = f[i] + (f[i + 1] - f[i]) * (ub - u[i]) / (u[i + 1] - u[i]); ext = False
            if val > best[0]:
                best = (float(val), dict(sigma=float(sg[j]), x=float(xg[k]), u_b=float(ub), v=float(v), extrapolated=ext))
    key = CS[(sd, us)] + '_' + var
    out[key] = dict(k3_rect=float(k3.max()), k3_nodes_in_Dkappa=float(bestN[0]), at_node=bestN[1], k3_at_boundary=best[0], at_boundary=best[1])
    print('%-8s rect %9.1f  nodes in D^k %9.1f  at D^k boundary (interp in u) %9.1f  %s' % (key, k3.max(), bestN[0], best[0], best[1]))
json.dump(out, open('bdry_interp.json', 'w'), indent=1)
