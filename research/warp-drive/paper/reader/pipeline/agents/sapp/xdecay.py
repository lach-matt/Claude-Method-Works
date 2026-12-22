"""S-APP (computed): Chebyshev spectra in x of the five fields at the (u, v) nodes of D*, from G0's runs of the record's
solver (M = 24 and M = 16 Chebyshev-Gauss angular nodes).  Reports per field and per (u, v) sub-region the coefficient
envelope |c_k| and a fitted geometric rate rho_x (|c_k| ~ A rho^-k), and the parity split (even/odd k)."""
import sys, numpy as np
G0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/runs/'
NAMES = ('R', 'm', 'n', 'W', 's')

def xcoef(F, x):
    """values at Chebyshev-Gauss nodes x_j = cos(pi (j+1/2)/M) along the last axis -> Chebyshev coefficients"""
    M = len(x)
    th = np.arccos(x)
    T = np.cos(np.outer(np.arange(M), th))           # T_k(x_j)
    c = (2.0 / M) * np.tensordot(F, T.T, axes=(-1, 0))
    c[..., 0] *= 0.5
    return c

def fit_rate(c, k0, k1):
    """least-squares slope of log10|c_k| over k0..k1 (upper envelope via running max from the right)"""
    a = np.abs(c[..., k0:k1 + 1])
    env = np.maximum.accumulate(a[..., ::-1], axis=-1)[..., ::-1]   # tail envelope
    k = np.arange(k0, k1 + 1)
    y = np.log10(env + 1e-300)
    kk = k - k.mean()
    slope = (y * kk).sum(-1) / (kk ** 2).sum()
    return 10 ** (-slope)

def main():
    Z24 = np.load(G0 + 'd1_M24_264.npz'); Z16 = np.load(G0 + 'd1_M16_264.npz')
    u, v = Z24['u'], Z24['v']
    iu = np.nonzero(u <= -1.1 + 1e-12)[0]; jv = np.nonzero((v >= 0.5 - 1e-12) & (v <= 3.5 + 1e-12))[0]
    regions = {
        'D*': (u[iu] <= -1.1 + 1e-12, np.ones(len(jv), bool)),
        'D_A': (u[iu] <= -2 + 1e-12, np.ones(len(jv), bool)),
        'u<=-4': (u[iu] <= -4, np.ones(len(jv), bool)),
        'u in [-2,-1.3]': ((u[iu] > -2) & (u[iu] <= -1.3), np.ones(len(jv), bool)),
        'u in [-1.3,-1.1], v<=2': ((u[iu] > -1.3), v[jv] <= 2),
        'u in [-1.3,-1.1], v>2': ((u[iu] > -1.3), v[jv] > 2),
    }
    for tag, Z in (('M24', Z24), ('M16', Z16)):
        x = Z['x']; M = len(x)
        print('=== run', tag, 'M =', M)
        for k in NAMES:
            F = Z[k][np.ix_(iu, jv)]
            c = xcoef(F, x)                       # (nu, nv, M)
            for rn, (mu, mv) in regions.items():
                cc = c[np.ix_(mu, mv)].reshape(-1, M)
                env = np.abs(cc).max(0)
                ev = np.abs(cc[:, 0::2]).max(); od = np.abs(cc[:, 1::2]).max()
                # rate from k = 2 .. M-4 on the max envelope
                r = fit_rate(env[None, :], 2, M - 4)[0]
                rmed = np.median(fit_rate(cc, 2, M - 4))
                print('%-2s %-24s rho_x(env) %.2f  median rho_x %.2f  |c_0| %.2e |c_1| %.2e |c_%d| %.1e |c_%d| %.1e  max even %.1e odd %.1e'
                      % (k, rn, r, rmed, env[0], env[1], M // 2, env[M // 2], M - 1, env[M - 1], ev, od))
            if tag == 'M24':
                print('   envelope over D*:', ' '.join('%.1e' % e for e in np.abs(c.reshape(-1, M)).max(0)))
    # angular convergence: M16 vs M24 at the same (u, v) nodes, compare coefficients k < 16
    print('=== coefficient difference M16 vs M24, k = 0..15, max over region')
    for k in NAMES:
        c24 = xcoef(Z24[k][np.ix_(iu, jv)], Z24['x']); c16 = xcoef(Z16[k][np.ix_(iu, jv)], Z16['x'])
        for rn, (mu, mv) in regions.items():
            d = np.abs(c24[np.ix_(mu, mv)][..., :16] - c16[np.ix_(mu, mv)]).reshape(-1, 16).max(0)
            print('%-2s %-24s ' % (k, rn) + ' '.join('%.0e' % e for e in d))

if __name__ == '__main__':
    main()
