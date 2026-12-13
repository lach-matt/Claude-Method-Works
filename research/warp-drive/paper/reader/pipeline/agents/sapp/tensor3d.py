"""S-APP (computed): three-dimensional Chebyshev coefficient tensors c_ijk of the five fields per spectral element,
from G0's M = 24 run of the record's solver (264 x 288 null grid, seed 1).  Elements: equal splits of D*'s xi-range
(xi = arsinh((u+1)/0.002)) and v-range; x is one element [-1, 1] (24 Chebyshev-Gauss nodes, degree 23).

Per element and field it reports
  - the amplitude A = max|c| and the marginal decay rates rho_t, rho_s, rho_x (fit of the tail envelope between
    A*1e-1 and max(100*floor, A*1e-11), floor = 8- vs 12-point resampling difference);
  - the empirical count N(q) = #{|c_ijk| > A*10^-q}, q = 2, 4, 6, 8, 10, and the count predicted by the separable
    geometric model |c_ijk| = A rho_t^-i rho_s^-j rho_x^-k (lattice points of the simplex);
  - the digits sum_{|c|>eps} log10(|c|/eps) at eps = A*1e-8, empirical and model.
The model is used to extrapolate; the comparison says whether it is conservative.
usage: tensor3d.py nxi nv [N] [umax]"""
import sys, numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0')
from fitD2 import lagrange_resample, cheb_coeffs_lobatto
from xdecay import xcoef, G0, NAMES
A_CH = 0.002

def coeffs(Z, xa, xb, va, vb, N, kl=8):
    xi = np.arcsinh((Z['u'] + 1) / A_CH); v = Z['v']
    tq = np.cos(np.pi * np.arange(N + 1) / N)
    xiq = xa + (tq + 1) * (xb - xa) / 2; vq = va + (tq + 1) * (vb - va) / 2
    out = {}
    for k in NAMES:
        D = lagrange_resample(xi, Z[k], xiq, 0, k=kl)
        D = lagrange_resample(v, D, vq, 1, k=kl)
        c = cheb_coeffs_lobatto(cheb_coeffs_lobatto(D, 0), 1)
        out[k] = xcoef(c, Z['x'])
    return out

def rate(env, floor, A):
    lo = max(100 * floor.max() if np.ndim(floor) else 100 * floor, A * 1e-11)
    k = np.arange(len(env))
    e = np.maximum.accumulate(env[::-1])[::-1]
    sel = (e < A * 1e-1) & (e > lo)
    if sel.sum() < 3:
        return np.nan
    p = np.polyfit(k[sel], np.log(e[sel]), 1)
    return np.exp(-p[0])

def model_count(A, r, eps, nmax=4000):
    """lattice points (i, j, k) >= 0 with A r0^-i r1^-j r2^-k > eps, and the digit sum"""
    a, b, c = np.log(r)
    L = np.log(A / eps)
    if L <= 0:
        return 0, 0.0
    cnt = 0; dig = 0.0
    for i in range(int(L / a) + 1):
        for j in range(int((L - i * a) / b) + 1):
            rem = L - i * a - j * b
            kmax = int(rem / c)
            ks = np.arange(kmax + 1)
            cnt += kmax + 1
            dig += ((rem - ks * c) / np.log(10)).sum()
    return cnt, dig

def main():
    nxi, nv = int(sys.argv[1]), int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 36
    umax = float(sys.argv[4]) if len(sys.argv) > 4 else -1.1
    Z = np.load(G0 + 'd1_M24_264.npz'); Z = {k: Z[k] for k in Z.files}
    XA, XB = np.arcsinh(-9.0 / A_CH), np.arcsinh((umax + 1) / A_CH)
    xe = np.linspace(XA, XB, nxi + 1); ve = np.linspace(0.5, 3.5, nv + 1)
    print('# %d x %d elements on u in [-10, %.2f], degree %d resampling, x degree 23' % (nxi, nv, umax, N))
    rows = []
    for a in range(nxi):
        for b in range(nv):
            C = coeffs(Z, xe[a], xe[a + 1], ve[b], ve[b + 1], N)
            C12 = coeffs(Z, xe[a], xe[a + 1], ve[b], ve[b + 1], N, kl=12)
            ua, ub = -1 + A_CH * np.sinh(xe[a]), -1 + A_CH * np.sinh(xe[a + 1])
            for k in NAMES:
                c = np.abs(C[k]); fl = np.abs(C12[k] - C[k]).max()
                A = c.max()
                r = np.array([rate(c.max(axis=(1, 2)), fl, A), rate(c.max(axis=(0, 2)), fl, A), rate(c.max(axis=(0, 1)), fl, A)])
                emp = [(c > A * 10.0 ** -q).sum() for q in (2, 4, 6, 8, 10)]
                if np.all(np.isfinite(r)) and np.all(r > 1.05):
                    mod = [model_count(A, r, A * 10.0 ** -q)[0] for q in (2, 4, 6, 8, 10)]
                    dm = model_count(A, r, A * 1e-8)[1]
                else:
                    mod = [np.nan] * 5; dm = np.nan
                de = np.log10(c[c > A * 1e-8] / (A * 1e-8)).sum()
                rows.append((ua, ub, ve[b], ve[b + 1], k, A, fl, r, emp, mod, de, dm))
                print('u[%6.3f,%6.3f] v[%.2f,%.2f] %s A %.1e flr %.0e rho %5.2f %5.2f %5.2f | N emp %s | model %s | dig8 emp %.0f model %.0f'
                      % (ua, ub, ve[b], ve[b + 1], k, A, fl, r[0], r[1], r[2], emp, mod, de, dm), flush=True)
    np.save('tensor3d_%d_%d_%g.npy' % (nxi, nv, umax), np.array(rows, dtype=object), allow_pickle=True)

if __name__ == '__main__':
    main()
