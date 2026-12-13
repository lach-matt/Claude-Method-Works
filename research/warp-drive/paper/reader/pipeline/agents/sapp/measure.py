"""S-APP (computed): per-element measurements on G0's M = 24 run (seed 1) that feed the size model (model.py).

Element layout: nxi equal pieces of the xi-range [arsinh(-9/a), arsinh((umax+1)/a)], a = 0.002, and nv equal pieces
of v in [1/2, 7/2]; x one element.  For each element and field F:
  A      = max |c_ijk| (c from 8-point Lagrange resampling at Lobatto nodes of degree N in t and sigma, Gauss in x);
  floor  = max |c(8-point) - c(12-point)|, the resampling noise;
  rho_x  = geometric rate of a_k := max_ij |c_ijk| over the degrees with A*1e-1 > a_k > max(100 floor, A*1e-9);
  n2(q)  = #{(i,j): |c_ij^(k)| > a_k 10^-q}, pooled over the x-modes k with a_k > 1e-5 A, q = 1, ..., while
           a_k 10^-q > 100 floor; fitted as alpha (q + q0)^2 on q >= 3;
  dt(q), ds(q) = largest degree in t (sigma) with a coefficient above a_k 10^-q, pooled; fitted linear in q;
  Tucker: mode-wise singular values of the full tensor c (after scaling nothing), ranks r_t, r_s, r_x at A*10^-q
          for q = 2, 4, 6, 8, and the degrees n_t, n_s, n_x at the same thresholds, for comparison.
Writes measure_<nxi>_<nv>_<umax>.json.
usage: measure.py nxi nv [N] [umax]"""
import sys, json, numpy as np
from tensor3d import coeffs, A_CH
from xdecay import G0, NAMES

def lin_fit(q, y):
    q = np.asarray(q, float); y = np.asarray(y, float)
    if len(q) < 2:
        return [np.nan, np.nan]
    return list(np.polyfit(q, y, 1))

def quad_fit(q, n):
    """n = alpha (q + q0)^2  ->  sqrt(n) = sqrt(alpha) q + sqrt(alpha) q0"""
    q = np.asarray(q, float); n = np.asarray(n, float)
    if len(q) < 3:
        return [np.nan, np.nan]
    s, c = np.polyfit(q, np.sqrt(n), 1)
    return [s * s, c / s]

def main():
    nxi, nv = int(sys.argv[1]), int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    umax = float(sys.argv[4]) if len(sys.argv) > 4 else -1.1
    Z = np.load(G0 + 'd1_M24_264.npz'); Z = {k: Z[k] for k in Z.files}
    XA, XB = np.arcsinh(-9.0 / A_CH), np.arcsinh((umax + 1) / A_CH)
    xe = np.linspace(XA, XB, nxi + 1); ve = np.linspace(0.5, 3.5, nv + 1)
    out = []
    for a in range(nxi):
        for b in range(nv):
            C = coeffs(Z, xe[a], xe[a + 1], ve[b], ve[b + 1], N)
            C12 = coeffs(Z, xe[a], xe[a + 1], ve[b], ve[b + 1], N, kl=12)
            ua, ub = -1 + A_CH * np.sinh(xe[a]), -1 + A_CH * np.sinh(xe[a + 1])
            el = dict(xi=[xe[a], xe[a + 1]], u=[ua, ub], v=[ve[b], ve[b + 1]], fields={})
            for k in NAMES:
                c = C[k]; ac = np.abs(c); fl = float(np.abs(C12[k] - c).max())
                A = float(ac.max())
                ak = ac.max(axis=(0, 1))
                env = np.maximum.accumulate(ak[::-1])[::-1]
                kk = np.arange(len(ak))
                sel = (env < A * 1e-1) & (env > max(100 * fl, A * 1e-9)) & (kk >= 1)
                rho_x = float(np.exp(-np.polyfit(kk[sel], np.log(env[sel]), 1)[0])) if sel.sum() >= 3 else float('nan')
                qs, ns, dts, dss = [], [], [], []
                for m in range(len(ak)):
                    if ak[m] < 1e-5 * A:
                        continue
                    S = ac[:, :, m]
                    for q in range(1, 16):
                        thr = ak[m] * 10.0 ** -q
                        if thr < 100 * fl:
                            break
                        mask = S > thr
                        qs.append(q); ns.append(int(mask.sum()))
                        ii, jj = np.nonzero(mask)
                        dts.append(int(ii.max())); dss.append(int(jj.max()))
                qs = np.array(qs); ns = np.array(ns); dts = np.array(dts); dss = np.array(dss)
                sat = (dts < N - 2) & (dss < N - 2)        # not saturated by the resampling degree
                use = (qs >= 3) & sat
                # pool by q: mean over x-modes
                qq = sorted(set(qs[use].tolist()))
                nmean = [ns[use][qs[use] == q].mean() for q in qq]
                tmean = [dts[use][qs[use] == q].max() for q in qq]
                smean = [dss[use][qs[use] == q].max() for q in qq]
                al, q0 = quad_fit(qq, nmean)
                st = lin_fit(qq, tmean); ss = lin_fit(qq, smean)
                # Tucker / HOSVD mode ranks against degrees
                tuck = {}
                for q in (2, 4, 6, 8):
                    thr = A * 10.0 ** -q
                    if thr < 100 * fl:
                        continue
                    r = []; dg = []
                    for ax in range(3):
                        Mx = np.moveaxis(c, ax, 0).reshape(c.shape[ax], -1)
                        sv = np.linalg.svd(Mx, compute_uv=False)
                        r.append(int((sv > thr).sum()))
                        e = ac.max(axis=tuple(i for i in range(3) if i != ax))
                        dg.append(int(np.nonzero(e > thr)[0].max()) + 1)
                    tuck[q] = dict(rank=r, degree=dg, simplex=int((ac > thr).sum()),
                                   tucker_storage=int(r[0] * r[1] * r[2] + sum(rr * d for rr, d in zip(r, dg))))
                el['fields'][k] = dict(A=A, floor=fl, rho_x=rho_x, n2_alpha=al, n2_q0=q0, deg_t=st, deg_s=ss,
                                       n2_points=[[int(q), float(n)] for q, n in zip(qq, nmean)], tucker=tuck)
            out.append(el)
            print('u[%6.3f,%6.3f] v[%.2f,%.2f] ' % (ua, ub, ve[b], ve[b + 1]) + ' | '.join(
                '%s A %.0e rx %.2f a %.1f q0 %.1f dt/q %.1f ds/q %.1f' % (k, f['A'], f['rho_x'], f['n2_alpha'], f['n2_q0'], f['deg_t'][0], f['deg_s'][0])
                for k, f in el['fields'].items()), flush=True)
    json.dump(out, open('measure_%d_%d_%g.json' % (nxi, nv, umax), 'w'), indent=1)

if __name__ == '__main__':
    main()
