"""S-APP (computed): per-element decay rates and calibrated amplitudes for the size model.

For each element (equal splits of the xi-range of [-10, umax] and of v in [1/2, 7/2]; x one element) and field:
  A          max |c_ijk| (G0's M = 24 run, 8-point Lagrange resampling to Lobatto nodes of degree N, Gauss in x);
  rho_t, rho_s, rho_x   geometric rates of the tail envelopes (fit between A/10 and max(100 floor, A 1e-11));
  dq         calibration: the separable model |c| = A 10^dq rho_t^-i rho_s^-j rho_x^-k reproduces the empirical
             count #{|c| > A 10^-qref} at qref (4, or 6 where the x-box of 24 modes is not saturated there).
Writes rates_<nxi>_<nv>_<umax>.json.  usage: rates.py nxi nv [N] [umax]"""
import sys, os, json, numpy as np
RUN = os.environ.get('RUN', 'd1_M24_264.npz')
from tensor3d import coeffs, rate, A_CH
from xdecay import G0, NAMES

def model_count(lnA, lr, lneps):
    a, b, c = lr; L = lnA - lneps
    if L <= 0:
        return 0
    n = 0
    for i in range(int(L / a) + 1):
        for j in range(int((L - i * a) / b) + 1):
            n += int((L - i * a - j * b) / c) + 1
    return n

def calibrate(A, r, emp, qref):
    lr = np.log(r); lneps = np.log(A) - qref * np.log(10)
    lo, hi = -6.0, 12.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if model_count(np.log(A) + mid * np.log(10), lr, lneps) < emp:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def main():
    nxi, nv = int(sys.argv[1]), int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    umax = float(sys.argv[4]) if len(sys.argv) > 4 else -1.1
    Z = np.load(G0 + RUN); Z = {k: Z[k] for k in Z.files}
    XA, XB = np.arcsinh(-9.0 / A_CH), np.arcsinh((umax + 1) / A_CH)
    xe = np.linspace(XA, XB, nxi + 1); ve = np.linspace(0.5, 3.5, nv + 1)
    out = []
    for a in range(nxi):
        for b in range(nv):
            C = coeffs(Z, xe[a], xe[a + 1], ve[b], ve[b + 1], N)
            C12 = coeffs(Z, xe[a], xe[a + 1], ve[b], ve[b + 1], N, kl=12)
            ua, ub = -1 + A_CH * np.sinh(xe[a]), -1 + A_CH * np.sinh(xe[a + 1])
            el = dict(xi=[float(xe[a]), float(xe[a + 1])], u=[float(ua), float(ub)], v=[float(ve[b]), float(ve[b + 1])], fields={})
            txt = []
            for k in NAMES:
                c = np.abs(C[k]); fl = float(np.abs(C12[k] - C[k]).max()); A = float(c.max())
                r = [rate(c.max(axis=(1, 2)), fl, A), rate(c.max(axis=(0, 2)), fl, A), rate(c.max(axis=(0, 1)), fl, A)]
                r = [float(min(max(x, 1.2), 40.0)) if np.isfinite(x) else 1.2 for x in r]
                # reference threshold: deepest of 6, 4 at which the x-box (24 modes) is not saturated by the model
                qref = 6 if np.log(10 ** 6) / np.log(r[2]) < 20 else 4
                emp = int((c > A * 10.0 ** -qref).sum())
                dq = calibrate(A, r, emp, qref)
                emp8 = int((c > A * 1e-8).sum())
                el['fields'][k] = dict(A=A, floor=fl, rho=r, qref=qref, emp=emp, dq=float(dq), emp8=emp8)
                txt.append('%s A %.0e rho %4.1f %4.1f %4.2f dq %+.1f@%d' % (k, A, r[0], r[1], r[2], dq, qref))
            out.append(el)
            print('u[%6.3f,%6.3f] v[%.2f,%.2f] ' % (ua, ub, ve[b], ve[b + 1]) + ' | '.join(txt), flush=True)
    json.dump(out, open('rates_%s%d_%d_%g.json' % ('' if RUN.startswith('d1') else 's2_', nxi, nv, umax), 'w'), indent=1)

if __name__ == '__main__':
    main()
