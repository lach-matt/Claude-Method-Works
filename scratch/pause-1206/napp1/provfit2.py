"""N-APP1 pipeline test, stage 1, second stand-in (computed): the elements are fitted to G0/G0b's smooth global
Chebyshev interpolant of the runs on D* (degrees 40 x 48 in (t, sigma) of the D* chart, 15 in x), an analytic function,
instead of to the grid data.  Weighted least squares per x-mode: min sum |(v-1/2)^4 G_k - (F_k - F_seed delta_k0)|^2 on
a Gauss grid of twice the degree in (t, sigma).  usage: provfit2.py case p Nt Ns"""
import sys, json, time, numpy as np
from numpy.polynomial import chebyshev as Ch
import rep
G0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/'

def main():
    case = sys.argv[1]; p = int(sys.argv[2]); Nt, Ns = int(sys.argv[3]), int(sys.argv[4])
    C = rep.CASES[case]
    Gl = dict(np.load(G0 + ('appC_R528_264_40_48.npz' if C['seed'] == 1 else 'appC2_R528_264_40_48.npz')))
    a = float(rep.A_CH); xa, xb = np.arcsinh(-9 / a), np.arcsinh(-0.1 / a); hg = (xb - xa) / 2
    L = rep.layout(case, enlarge=True)
    nt, ns = 2 * Nt + 2, 2 * Ns + 2
    tq = np.cos((np.arange(nt) + 0.5) * np.pi / nt); sq = np.cos((np.arange(ns) + 0.5) * np.pi / ns)
    Z = {}; text = []; tot = 0; meta = []
    for i, (mx, hx) in enumerate(L['xi']):
        for j, (mv, hv) in enumerate(L['v']):
            xi = float(mx) + float(hx) * tq; vv = float(mv) + float(hv) * sq
            U = -1 + a * np.sinh(xi)
            tg = (xi - xa) / hg - 1; sg = (2 * vv - 4) / 3
            Rs, Ws = rep.seed_RW(*np.meshgrid(U, vv, indexing='ij'))
            Vt = Ch.chebvander(tg, Gl['R'].shape[0] - 1); Vs = Ch.chebvander(sg, Gl['R'].shape[1] - 1)
            T, S = np.meshgrid(tq, sq, indexing='ij')
            wgt = ((np.meshgrid(U, vv, indexing='ij')[1] - 0.5) ** 4).ravel()
            A = Ch.chebvander2d(T.ravel(), S.ravel(), [Nt, Ns]) * wgt[:, None]
            cn = np.linalg.norm(A, axis=0); cn[cn == 0] = 1
            Q, Rr = np.linalg.qr(A / cn)
            for k in rep.FIELDS:
                Fk = np.einsum('pi,qj,ijk->pqk', Vt, Vs, Gl[k])          # x-Chebyshev coefficients at (t, s)
                if k == 'R':
                    Fk[..., 0] -= Rs
                if k == 'W':
                    Fk[..., 0] -= Ws
                rhs = Fk.reshape(-1, Fk.shape[-1])
                coef = np.linalg.solve(Rr, Q.T @ rhs) / cn[:, None]
                g = coef.reshape(Nt + 1, Ns + 1, -1)
                z = np.rint(g * 10.0 ** p).astype(np.int64)
                Z['%d_%d_%s' % (i, j, k)] = z
                head = ('element (%d,%d): xi in [%s, %s], v in [%s, %s]; field %s; p = %d' %
                        (i + 1, j + 1, mx - hx, mx + hx, mv - hv, mv + hv, k, p))
                lines, nr, ne = rep.print_block(z, head)
                z2, ok, bad = rep.read_block([l[4:] for l in lines], z.shape)
                assert ok and (np.array(z2, dtype=object) == z.astype(object)).all()
                text += lines + ['']; tot += ne
                meta.append(dict(el=[i + 1, j + 1], field=k, rows=nr, entries=ne))
    np.savez('prov2_%s.npz' % case, **Z)
    open('prov2_%s_tables.txt' % case, 'w').write('\n'.join(text))
    nl = sum(1 for l in text if l.strip())
    json.dump(dict(case=case, p=p, Nt=Nt, Ns=Ns, entries=tot, lines=nl, pages79=nl / 79, blocks=meta), open('prov2_%s.json' % case, 'w'), indent=1)
    print('%s: %d entries, %d lines, %.0f pages; all checks read back' % (case, tot, nl, nl / 79))

main()
