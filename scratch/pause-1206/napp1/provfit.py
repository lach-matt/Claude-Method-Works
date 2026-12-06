"""N-APP1 pipeline test, stage 1 (computed): the provisional solution source.  The high-precision solver does not exist;
this stage stands in for it with G0/G0b's double-precision runs (Richardson combination (4 F_528 - F_264)/3, M = 16), so
that the representation, the printing, the checks and the certification can be run end to end.

Per element (i, j) and field F: G^F_ij by weighted least squares on the run's grid points in the box,
    min sum |(v - 1/2)^4 G(t, sigma, x_l) - (F - F_seed)(u, v, x_l)|^2,  G of degree (Nt, Ns) in (t, sigma),
which keeps (v - 1/2)^4 G (the field) well conditioned where (v - 1/2)^-4 is large; then exact interpolation in x at
the run's 16 Gauss nodes (degree 15).  Then z = round(G / 10^-p).  usage: provfit.py case [p] [Nt Ns]"""
import sys, json, time, numpy as np
from numpy.polynomial import chebyshev as Ch
import rep
G0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/runs/'


def load_rich(seed):
    f264 = np.load(G0 + 'd%d_M16_264.npz' % seed); f528 = np.load(G0 + 'd%d_M16_528.npz' % seed)
    Z = {k: f264[k] for k in ('u', 'v', 'x')}
    for k in rep.FIELDS:
        Z[k] = (4 * f528[k][::2, ::2] - f264[k]) / 3
    return Z


def fit_case(case, p=12, Nt=24, Ns=32):
    C = rep.CASES[case]
    Z = load_rich(C['seed'])
    u, v, x = Z['u'], Z['v'], Z['x']
    xi = np.arcsinh((u + 1) / float(rep.A_CH))
    L = rep.layout(case, enlarge=True, clip=(rep.xi_of_u(-10), 0.5, 3.5))
    U, V = np.meshgrid(u, v, indexing='ij')
    Rs, Ws = rep.seed_RW(U, V)
    H = {'R': Z['R'] - Rs[..., None], 'W': Z['W'] - Ws[..., None], 'm': Z['m'], 'n': Z['n'], 's': Z['s']}
    M = len(x)
    Tx = np.cos(np.outer(np.arange(M), np.arccos(x)))
    Txi = np.linalg.inv(Tx.T)
    out = {}
    for i, (mx, hx) in enumerate(L['xi']):
        for j, (mv, hv) in enumerate(L['v']):
            a, b = float(mx - hx), float(mx + hx); c, d = float(mv - hv), float(mv + hv)
            iu = np.nonzero((xi >= a - 1e-12) & (xi <= b + 1e-12))[0]
            jv = np.nonzero((v >= c - 1e-12) & (v <= d + 1e-12))[0]
            t = (xi[iu] - float(mx)) / float(hx); s = (v[jv] - float(mv)) / float(hv)
            T, S = np.meshgrid(t, s, indexing='ij')
            wgt = ((np.meshgrid(u[iu], v[jv], indexing='ij')[1] - 0.5) ** 4).ravel()
            Vm = Ch.chebvander2d(T.ravel(), S.ravel(), [Nt, Ns]) * wgt[:, None]
            rhs = np.concatenate([H[k][np.ix_(iu, jv)].reshape(-1, M) for k in rep.FIELDS], 1)
            # scale columns for conditioning
            cn = np.linalg.norm(Vm, axis=0); cn[cn == 0] = 1
            coef, *_ = np.linalg.lstsq(Vm / cn, rhs, rcond=None)
            coef = coef / cn[:, None]
            res = np.abs(Vm @ coef - rhs).max()
            for q, k in enumerate(rep.FIELDS):
                cxy = coef[:, q * M:(q + 1) * M] @ Txi.T
                out[(i, j, k)] = cxy.reshape(Nt + 1, Ns + 1, M)
            print('%s element (%d,%d) xi [%.3f, %.3f] v [%.4f, %.4f]: %d x %d run points, LS max misfit %.1e' %
                  (case, i + 1, j + 1, a, b, c, d, len(iu), len(jv), res), flush=True)
    return L, out


def main():
    case = sys.argv[1]; p = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    Nt, Ns = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (24, 32)
    t0 = time.time()
    L, G = fit_case(case, p, Nt, Ns)
    Z = {}; text = []; tot_rows = 0; tot_ent = 0; meta = []
    for (i, j, k), g in sorted(G.items(), key=lambda kv: (kv[0][0], kv[0][1], rep.FIELDS.index(kv[0][2]))):
        z = np.rint(g * 10.0 ** p).astype(np.int64)
        Z['%d_%d_%s' % (i, j, k)] = z
        mx, hx = L['xi'][i]; mv, hv = L['v'][j]
        head = ('element (%d,%d): xi in [%s, %s], v in [%s, %s]; field %s; p = %d' %
                (i + 1, j + 1, mx - hx, mx + hx, mv - hv, mv + hv, k, p))
        lines, nr, ne = rep.print_block(z, head)
        z2, ok, bad = rep.read_block([l[4:] for l in lines], z.shape)
        assert ok and (np.array(z2, dtype=object) == z.astype(object)).all(), 'read-back failed'
        text += lines + ['']
        tot_rows += nr; tot_ent += ne
        meta.append(dict(el=[i + 1, j + 1], field=k, rows=nr, entries=ne, maxabs=int(np.abs(z).max())))
    np.savez('prov_%s.npz' % case, **Z)
    open('prov_%s_tables.txt' % case, 'w').write('\n'.join(text))
    nlines = sum(1 for l in text if l.strip())
    json.dump(dict(case=case, p=p, Nt=Nt, Ns=Ns, layout={k: [[str(a), str(b)] for a, b in v] if isinstance(v, list) and v and isinstance(v[0], tuple) else str(v) for k, v in L.items()},
                   entries=tot_ent, rows=tot_rows, lines=nlines, pages79=nlines / 79, blocks=meta),
              open('prov_%s.json' % case, 'w'), indent=1)
    print('%s: %d blocks, %d entries, %d lines, %.0f pages at 79 lines; every line check and block sum read back; %.0f s'
          % (case, len(meta), tot_ent, nlines, nlines / 79, time.time() - t0))


if __name__ == '__main__':
    main()
