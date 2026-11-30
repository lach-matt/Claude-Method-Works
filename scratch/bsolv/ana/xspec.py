# x-spectra of the solution at element nodes: Chebyshev coefficients in x (DCT-I over the Lobatto nodes), max over the
# element's (t, sigma) nodes, per field; geometric fit of the decay above the floor
import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import bsio
FN = 'RmnWs'
def xcoef(vals):            # vals (..., M+1) at x_k = cos(pi k / M) -> Chebyshev coefficients
    M = vals.shape[-1] - 1
    k = np.arange(M + 1); C = np.cos(np.pi * np.outer(k, k) / M)
    w = np.ones(M + 1); w[0] = w[-1] = 0.5
    c = (2.0 / M) * (vals * w) @ C.T
    c[..., 0] *= 0.5; c[..., -1] *= 0.5
    return c
def fit(sp, floor_fac=30):
    fl = np.median(sp[-8:]); top = sp.max()
    ks = [k for k in range(len(sp)) if sp[k] > floor_fac * fl]
    k1 = max(ks) if ks else len(sp) - 1
    k0 = max(4, k1 // 3)
    kk = np.arange(k0, k1 + 1); y = np.log10(np.maximum(sp[k0:k1 + 1], 1e-300))
    # envelope: running max from the right
    env = np.maximum.accumulate(y[::-1])[::-1]
    a, b = np.polyfit(kk, env, 1)
    return 10 ** (-a), k1, fl, top
for fn in sys.argv[1:]:
    E = bsio.read_elem(fn)
    for e, el in enumerate(E):
        G = el['hi'] + el['lo']
        out = []
        for f in range(5):
            c = xcoef(G[f])
            sp = np.abs(c).reshape(-1, c.shape[-1]).max(0)
            rho, k1, fl, top = fit(sp)
            out.append('%s rho %.2f (max %.0e, floor %.0e at k>%d)' % (FN[f], rho, top, fl, k1))
        print(fn, 'elem', e + 1, 'filled', el['filled'], ' | '.join(out))
