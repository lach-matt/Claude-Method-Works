"""Chained rectangles against the weighted norm (computed), on measured rates.
Pieces: strips in u, [u_{k-1}, u_k] x [1/2, v*]; each strip's rates by its own LP (zeroth-order weights fixed).
Strip k: F_k^2 = 2 exp(A_k + B_k), G_k = g (du_k + dv) (the local quadratic constant g per unit extent, as in the single
rectangle's G1 = g (Du + Dv)).  Data passing with flux constant 1: a_k <= (1 + theta) F_k a_{k-1} (tight: theta -> 1, the
factor 2 of y <= 2A).  Closing of strip k: 4 F_k^2 G_k a_{k-1} x <= theta, x := (delta + eps) g / g (per unit data).
We report M with 'closes iff M x < 1' for: single (M1), weighted (Mw), the optimal greedy chain (Mc), the dyadic and the
golden partitions in ln F."""
import numpy as np, sys
import sources as S, lemmaF as LF, drive0 as D0, closing as CL

def strip_rates(ar, u, v, i0, i1):
    a_o, a_i, A, B = LF.lp_rates(ar[:, i0:i1 + 1], D0.TS, u[i0:i1 + 1], v)
    return A, B

def chain_eval(ar, u, v, cuts, theta=1.0, cache=None):
    amp = 1.0; worst = 0.0; rows = []
    for i0, i1 in zip(cuts[:-1], cuts[1:]):
        key = (i0, i1)
        if cache is not None and key in cache:
            Ak, Bk = cache[key]
        else:
            Ak, Bk = strip_rates(ar, u, v, i0, i1)
            if cache is not None:
                cache[key] = (Ak, Bk)
        F2 = 2 * np.exp(Ak + Bk); Gk = (u[i1] - u[i0]) + (v[-1] - v[0])
        need = 4 * F2 * Gk * amp / theta
        rows.append((u[i0], u[i1], Ak, Bk, np.log10(F2), need))
        worst = max(worst, need)
        amp *= (1 + theta) * np.sqrt(F2)
    return worst, rows

def greedy(ar, u, v, x, theta=1.0, cache=None):
    """longest strips that close at data level x; returns cuts or None if u* not reached"""
    cuts = [0]; amp = 1.0; i0 = 0
    while i0 < len(u) - 1:
        best = None
        for i1 in range(i0 + 1, len(u)):
            w, rows = chain_eval(ar, u, v, [i0, i1], theta, cache)
            if 4 * 2 * np.exp(rows[0][2] + rows[0][3]) * ((u[i1] - u[i0]) + v[-1] - v[0]) * amp * x <= theta:
                best = i1
            else:
                break
        if best is None:
            return None
        Ak, Bk = cache[(i0, best)]
        amp *= (1 + theta) * np.sqrt(2 * np.exp(Ak + Bk))
        cuts.append(best); i0 = best
    return cuts

if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else 'seed'
    ustar = float(sys.argv[2]) if len(sys.argv) > 2 else -1.1
    nu, nv = 72, 49
    xi = np.linspace(np.arcsinh(-9/0.002), np.arcsinh((ustar + 1)/0.002), nu)
    u = -1 + 0.002*np.sinh(xi); v = np.linspace(0.5, 3.5, nv); x = np.array([0.3])
    U, V, X = np.meshgrid(u, v, x, indexing='ij')
    F = S.seed(U, V, X, 2); geo = LF.pointwise(F, U, V, X, N=2)
    R = F['R'].val; Rv = F['R'].deriv_value((0,1,0)); Ru = F['R'].deriv_value((1,0,0))
    par = np.load('seed_sweep_%.2f.npz' % ustar)['par']
    A, B, a_o, a_i, ar = D0.solve(geo, U, V, R, Rv, Ru, par, u, v)
    sw = CL.single_and_weighted(u, v, a_o, a_i)
    print('%s u* = %.2f: A = %.3f B = %.3f log10 F0^2 = %.2f; M1 = %.3g, Mw = %.3g (S = %.1f, S_F = %.3g)' %
          (src, ustar, sw['A'], sw['B'], np.log10(sw['F2']), sw['M1'], sw['Mw'], sw['S'], sw['SF']), flush=True)
    cache = {}
    # optimal greedy chain: bisect on x
    for theta in (1.0, 0.5, 0.25):
        lo, hi = 1e-12, 1.0
        for _ in range(40):
            mid = np.sqrt(lo * hi)
            if greedy(ar, u, v, mid, theta, cache) is not None:
                lo = mid
            else:
                hi = mid
        cuts = greedy(ar, u, v, lo, theta, cache)
        w, rows = chain_eval(ar, u, v, cuts, theta, cache)
        print('  greedy chain theta = %.2f: Mc = %.3g, %d pieces; cuts u = %s' % (theta, 1 / lo, len(cuts) - 1,
              ' '.join('%.3f' % u[c] for c in cuts)), flush=True)
        for r in rows:
            print('     [%7.3f, %7.3f]: A_k = %.3f B_k = %.3f log10 F_k^2 = %.2f' % r[:5])
    # dyadic and golden partitions of the u-amplification
    for name, ratio in (('dyadic 1/2', 0.5), ('golden 1/phi', 2 / (1 + np.sqrt(5)))):
        for n in (2, 3, 4, 6):
            cuts = CL.geometric_cuts(u, a_o, ratio, n)
            w, rows = chain_eval(ar, u, v, cuts, 1.0, cache)
            first = rows[0][5]
            print('  %s, %d pieces: Mc = %.3g; per-piece need / first piece\'s: %s' % (name, len(cuts) - 1, w,
                  ' '.join('%.2g' % (r[5] / first) for r in rows)), flush=True)
