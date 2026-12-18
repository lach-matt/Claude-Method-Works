"""WP-Z div Z check (b), Ball/TMK: on cells of half-width 2^-k about R-WP-CPL's five xterm points, the fixed cpl.py's own
covariant divergence of Z (C.cov(Z) traced, recorded through cpl.TRACE inside side_quantities) against the remark's
formula of rem:tl5-hf-blocks enclosed independently here in BJet arithmetic from the same jets:
    div Z = z d_v L + zb (d_u L + d_x b + b d_x L) + d_v z + d_u zb,   L = log(Omega^2 R^3) = 2W + 3 log R - log 2,
    b = (1 - x^2) s.
D = (cpl's divZ) - (formula) is enclosed over the cell.  For the (u, v) weights D must contain 0 with a width at rounding
level; for WP-CPL's x-dependent weights (negative control) D must contain b d_x zb at the centre (bfloat, FLOAT) and,
where the cell is small enough, exclude 0.  usage: python3 divz_ball.py K [K ...]"""
import sys, os, json, time
import numpy as np
CODE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpz/run/code'
sys.path.insert(0, CODE)
import cpl, seedr as SR, bfloat as BF
import tmk as TK, cells as CL, bjet as BJ
TK.set_order(3)
N = 4
G24 = 2.0 ** -24
PTS = [('1A', (-0.03, -0.27, -0.9)), ('1A', (-0.300516, 0.232, -0.5)), ('1S', (0.744248, 0.417567, -0.5)),
       ('2A', (-0.819645, -0.248, -0.5)), ('2S', (-0.661715, 0.621, -0.5))]
KS = [int(a) for a in sys.argv[1:]] or [16]
BG = {}


def remark(F, Ut, Vt, Xt, case, w):
    uj = BJ.BJet.var(0, Ut, N); vj = BJ.BJet.var(1, Vt, N); xj = BJ.BJet.var(2, Xt, N)
    Rj = SR.seed_jets(Ut, Vt, uj, N)[0] if w == 'seed' else F['R']
    k_i, k_o, e_i, e_o, l_v, l_u = cpl.case_par(case)
    lR = Rj.log()
    zj = (lR * (-e_i) + vj * (-l_v) + 0.5 * l_v + k_i).exp()
    zbj = (lR * (-e_o) + uj * (-l_u) + (-10.0 * l_u) + k_o).exp()
    L = F['W'] * 2.0 + F['R'].log() * 3.0
    b = (1.0 - xj * xj) * F['s']
    z1, zb1, b1 = zj.trunc(N - 1), zbj.trunc(N - 1), b.trunc(N - 1)
    return (z1 * L.d(1) + zb1 * (L.d(0) + b.d(2) + b1 * L.d(2)) + zj.d(1) + zbj.d(0)).c[0]


out = []
for k in KS:
    for case, p in PTS:
        seed = int(case[0])
        if seed not in BG:
            BG[seed] = CL.Background(seed)
        c0 = np.round(np.array(p) / G24) * G24
        bx = np.array([[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c0])[None]
        F, Ut, Vt, Xt, rho = cpl.jets_rho(BG[seed], bx, 'A', N)
        g = BF.geometry(seed, [tuple(c0)])[0]
        row = dict(k=k, case=case, pt=p)
        for w in ('seed', 'approx'):
            cpl.WEIGHTS = w; cpl.TRACE = []
            t0 = time.process_time()
            cpl.side_quantities(BG[seed], bx, 'A', [case], N=N, want=('B',))
            dt = time.process_time() - t0
            dz = cpl.TRACE[0]['divZ']
            rem = remark(F, Ut, Vt, Xt, case, w)
            D = dz - rem
            lo, hi = float(D.lower()[0]), float(D.upper()[0])
            dlo, dhi = float(dz.lower()[0]), float(dz.upper()[0])
            _, cov, xt = BF.divz(g, cpl.case_par(case), w)
            row[w] = dict(D_lo=lo, D_hi=hi, D_width=hi - lo, divZ_lo=dlo, divZ_hi=dhi, xterm_float=xt, cov_float=cov,
                          contains0=bool(lo <= 0 <= hi), contains_xterm=bool(lo <= xt <= hi),
                          divZ_contains_cov=bool(dlo <= cov <= dhi), cpu=dt)
        cpl.WEIGHTS = 'seed'; cpl.TRACE = None
        s, a = row['seed'], row['approx']
        print('k=%d %s %-28s seed: D in [%+.2e, %+.2e] (0 in: %s; divZ holds float cov: %s) | approx: D in [%+.3e, %+.3e], '
              'b dx zb %+.3e in: %s, 0 in: %s  (%.1f s)' % (k, case, p, s['D_lo'], s['D_hi'], s['contains0'],
              s['divZ_contains_cov'], a['D_lo'], a['D_hi'], a['xterm_float'], a['contains_xterm'], a['contains0'],
              s['cpu'] + a['cpu']), flush=True)
        out.append(row)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'divz_ball_%s.json' % '_'.join(map(str, KS))), 'w'), indent=1)
