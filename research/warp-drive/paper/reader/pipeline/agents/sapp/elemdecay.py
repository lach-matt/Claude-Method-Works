"""S-APP (computed): Chebyshev decay in t (affine in xi = arsinh((u+1)/0.002)) and in sigma (affine in v) per
spectral element, from G0's Richardson combination R(528, 264) of the record's solver at M = 16, seed 1.

For an element E = [xi_a, xi_b] x [v_a, v_b] the data are resampled (8-point Lagrange, as G0's fitD2) at the
Chebyshev-Lobatto nodes of degree N in each direction and converted to coefficients c_ij(x_l) at the 16 angular nodes.
The noise spectrum is that of the difference R(528,264) - R(264,132), resampled the same way (an over-estimate of the
error of R(528,264) by a factor >= 4).  The decay rate is fitted on the envelope max_{j,l}|c_ij| (in t) and
max_{i,l}|c_ij| (in sigma) over the degrees where the signal exceeds 30x the noise envelope.

usage: elemdecay.py nxi nv [N]   (equal splits of D*'s xi-range and v-range)"""
import sys, os, numpy as np
VERBOSE = os.environ.get('VERBOSE') == '1'
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0')
import fitD as FD
from fitD2 import lagrange_resample, cheb_coeffs_lobatto
RUNS = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/runs/'
NAMES = ('R', 'm', 'n', 'W', 's')
A = 0.002
XA, XB = np.arcsinh(-9.0 / A), np.arcsinh(-0.1 / A)       # D*: u in [-10, -1.1]

def load_all():
    f132, f264, f528 = (FD.load(RUNS + 'd1_M16_%d.npz' % n) for n in (132, 264, 528))
    R1 = FD.richardson(f528, f264)          # on the 264 grid
    R0 = FD.richardson(f264, f132)          # on the 132 grid
    return R1, R0

def elem_coeffs(Z, xa, xb, va, vb, N, kl=8):
    xi = np.arcsinh((Z['u'] + 1) / A); v = Z['v']
    tq = np.cos(np.pi * np.arange(N + 1) / N)
    xiq = xa + (tq + 1) * (xb - xa) / 2; vq = va + (tq + 1) * (vb - va) / 2
    out = {}
    for k in NAMES:
        D = lagrange_resample(xi, Z[k], xiq, 0, k=kl)
        D = lagrange_resample(v, D, vq, 1, k=kl)
        out[k] = cheb_coeffs_lobatto(cheb_coeffs_lobatto(D, 0), 1)       # (N+1, N+1, M)
    return out

def fit(env, noise, thr=30.0, kmin=2):
    k = np.arange(len(env))
    ok = (env > thr * noise) & (k >= kmin)
    # use the longest initial run of 'ok' degrees from kmin
    idx = [i for i in k if ok[i]]
    if len(idx) < 4:
        return np.nan, 0
    last = idx[-1]
    kk = np.arange(kmin, last + 1)
    y = np.log10(np.maximum.accumulate(env[kk][::-1])[::-1])
    p = np.polyfit(kk, y, 1)
    return 10 ** (-p[0]), last

def main():
    nxi, nv = int(sys.argv[1]), int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 36
    R1, R0 = load_all()
    # noise data: the difference on the 132 grid, as a dict with the 132 grid's u, v
    Dn = dict(R0); Dn = {kk: R0[kk] for kk in ('u', 'v', 'x')}
    for k in NAMES:
        Dn[k] = R1[k][::2, ::2] - R0[k]
    xe = np.linspace(XA, XB, nxi + 1); ve = np.linspace(0.5, 3.5, nv + 1)
    print('elements: %d in xi x %d in v, degree %d resampling' % (nxi, nv, N))
    for a in range(nxi):
        for b in range(nv):
            C = elem_coeffs(R1, xe[a], xe[a + 1], ve[b], ve[b + 1], N)
            E = elem_coeffs(Dn, xe[a], xe[a + 1], ve[b], ve[b + 1], N)
            C12 = elem_coeffs(R1, xe[a], xe[a + 1], ve[b], ve[b + 1], N, kl=12)
            for k in NAMES:
                E[k] = np.maximum(np.abs(E[k]), np.abs(C12[k] - C[k]))
            ua, ub = -1 + A * np.sinh(xe[a]), -1 + A * np.sinh(xe[a + 1])
            line = []
            for k in NAMES:
                c, e = np.abs(C[k]), np.abs(E[k])
                rt, lt = fit(c.max(axis=(1, 2)), e.max(axis=(1, 2)))
                rs, ls = fit(c.max(axis=(0, 2)), e.max(axis=(0, 2)))
                line.append('%s %4.1f/%-2d %4.1f/%-2d' % (k, rt, lt, rs, ls))
            if VERBOSE:
                for k in NAMES:
                    print('   %s t-env ' % k + ' '.join('%.0e' % y for y in np.abs(C[k]).max(axis=(1, 2))[:28:2]))
                    print('   %s t-flr ' % k + ' '.join('%.0e' % y for y in np.abs(E[k]).max(axis=(1, 2))[:28:2]))
                    print('   %s s-env ' % k + ' '.join('%.0e' % y for y in np.abs(C[k]).max(axis=(0, 2))[:36:2]))
                    print('   %s s-flr ' % k + ' '.join('%.0e' % y for y in np.abs(E[k]).max(axis=(0, 2))[:36:2]))
            print('u [%6.3f,%6.3f] v [%4.2f,%4.2f] noise(R) %.0e | ' % (ua, ub, ve[b], ve[b + 1], np.abs(E['R']).max()) + ' | '.join(line), flush=True)

if __name__ == '__main__':
    main()
