"""point diagnostic: phic's complex data at a thin cell, evaluated in the REAL frame (E+, E-, e_x, e_1, e_2) at phase
samples of the full torus, the text's Y_MN formed per phase (no mode triangle, no block Minkowski).  With p^(i) taken
as gres5 takes it (sup over the x-nodes) it must reproduce gres5's v5 at the node; the ratio phic/diag is the loss of
the mode triangle and the P-block.  usage: diag.py t s x1,x2,.. lay i j mu kmax nph"""
import sys, os, math, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH
from phic import TK, C3, CL, BJet, mul, smul, tr
from scipy.sparse import csr_matrix


def p_tables_nodes(bg, t, s, xnodes, N, eps):
    cells = np.array([[[t - eps, t + eps], [s - eps, s + eps], [xn - eps, xn + eps]] for xn in xnodes])
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    x = BJet.var(2, Xt, N); xp1 = x + 1.0; om = 1.0 - x
    m, n = F['m'], F['n']
    P = smul(smul(mul(xp1, m), 2.0) - mul(om, n), 1 / 3)
    Q = smul(smul(mul(om, n), 2.0) - mul(xp1, m), 1 / 3)
    fs = (('P', smul(P, 2.0).exp()), ('Q', smul(Q, 2.0).exp()), ('S', smul(P + Q, -2.0).exp()))
    idx = PH.basisN(N)
    out = {}
    for name, f in fs:
        out[name] = np.array([np.asarray(f.deriv_value(a).absup()).max() for a in idx])
    return out


def point_data(bg, pts, h, hv, mu, kmax, pmode='text', xnodes=None, eps=2.0 ** -24, mutant=None, side='A'):
    """pts: list of (t, s, x); p^(i) per (t, s): 'text' = sup over 41 x-samples of (-1, 1) (a lower estimate of the text's
    sup), 'nodes' = sup over xnodes (gres5's D2)"""
    TK.set_order(3)
    N = kmax
    cells = np.array([[[t - eps, t + eps], [s - eps, s + eps], [x - eps, x + eps]] for (t, s, x) in pts])
    nc = len(cells)
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    ub = Ut.to_ball(); nsup = PH.n_sup(ub.mid - ub.rad, ub.mid + ub.rad, h, hv, mu, kmax)
    ts = sorted(set((t, s) for (t, s, x) in pts)); pt = {}
    for (t, s) in ts:
        xl = list(np.linspace(-0.999, 0.999, 41)) if pmode == 'text' else list(xnodes)
        pt[(t, s)] = p_tables_nodes(bg, t, s, xl, N, eps)
    ptab = {k: np.stack([pt[(t, s)][k] for (t, s, x) in pts], axis=1) for k in ('P', 'Q', 'S')}
    psup = PH.p_sup(ptab, nsup, mu, kmax)
    Sd = PH.Side(F, Ut, Xt, N, side, mutant=mutant)
    xb = Sd.Xb.c[0].to_ball(); Xlo = np.maximum(xb.mid - xb.rad, 0); Xhi = xb.mid + xb.rad
    xo = BJet.var(2, Xt, N)
    P = smul(smul(mul(xo + 1.0, F['m']), 2.0) - mul(1.0 - xo, F['n']), 1 / 3)
    Q = smul(smul(mul(1.0 - xo, F['n']), 2.0) - mul(xo + 1.0, F['m']), 1 / 3)
    rhoP = [np.asarray(tr(mul(Sd.irho, smul(P, -2.0).exp()), 0).c[0].absup()), np.asarray(tr(mul(Sd.irho, smul(Q, -2.0).exp()), 0).c[0].absup())]
    tm = {}
    S1 = PH.stage1(Sd, kmax, tm)
    keep = {}
    res = PH.stage2(S1, Sd, kmax, 1, mu, nsup, psup, tm, Xlo, Xhi, rhoP, keep=keep, mutant=mutant)
    T2 = tr(Sd.T2, 0); w0 = tr(Sd.w, 0); iT2 = T2.recip()
    ex = smul(mul(iT2, iT2), 4.0) + smul(mul(T2, T2), 0.25) + mul(w0, smul(iT2, 4.0) + T2) + 5.0
    G0 = np.asarray(mul(tr(Sd.irho, 0), ex.sqrt()).c[0].absup())
    return dict(res=res, keep=keep, psup=psup, nsup=nsup, rhoP=rhoP, X=0.5 * (Xlo + Xhi), G0=G0, idx=S1['idx'], tm=tm, ptab=ptab, side=side)


def phase_eval(D, k, ic, nph, domain=False):
    kp = D['keep'][k]
    Gm = kp['Gm'][..., ic]; Am = kp['Am'][..., ic]; Z = kp['Z'][..., ic]; off = kp['off']
    rowJ, m1, m2 = kp['rowJ'], kp['rowm1'], kp['rowm2']
    rows, NA = Gm.shape[0], Gm.shape[1]
    nJ = 7 ** k
    idx = D['idx']; alen = np.array([sum(a) for a in idx]); a3 = np.array([a[2] for a in idx])
    psup = D['psup'][:, :, ic]; rhoP = [D['rhoP'][0][ic], D['rhoP'][1][ic]]
    zabs = math.sqrt(D['X'][ic])
    Pm = csr_matrix((np.ones(rows), (rowJ, np.arange(rows))), shape=(nJ, rows))
    q = m1[:, None] + off[None, :]
    zq = zabs ** np.abs(q)
    G2 = Gm.reshape(rows, NA * 8, 15)
    wtop = [np.where(alen == k, np.minimum(a3 + 1, 2), 0) * psup[i_] * rhoP[i_] for i_ in range(2)]
    best = np.zeros(nJ); bestw = 0.0; imagmax = 0.0; amax = 0.0
    r2 = 1 / math.sqrt(2)
    phs = np.arange(nph) * (2 * math.pi / nph) if not domain else (np.arange(nph) + 0.5) * (math.pi / 4 / nph)
    for p1 in phs:
        e1 = np.exp(1j * p1)
        T = np.zeros((5, 5), complex)
        T[0, 0] = 1; T[1, 1] = 1
        T[2, 2] = r2 * e1; T[2, 3] = r2 / e1
        T[3, 2] = 1j * r2 * e1; T[3, 3] = -1j * r2 / e1
        T[4, 4] = -1j
        for p2 in phs:
            fac = zq * np.exp(1j * (q * p1 + m2[:, None] * p2))                  # (rows, 15)
            V = (G2 * fac[:, None, :]).reshape(rows, -1)
            GUc = (Pm @ V).reshape(nJ, NA, 8, 15)
            GU = np.zeros((nJ, NA, 8, 5, 5), complex)
            for c, (M, N) in enumerate(PH.CIJ):
                GU[..., M, N] = GUc[..., c]; GU[..., N, M] = GUc[..., c]
            GR = np.einsum('MK,jaqKL,NL->jaqMN', T, GU, T, optimize=True)
            imagmax = max(imagmax, float(np.abs(GR.imag).max())); amax = max(amax, float(np.abs(GR).max()))
            Y = np.einsum('jaqMN,aq->jMN', np.abs(GR.real), Z, optimize=True)
            fa = zabs ** np.abs(m1) * np.exp(1j * (m1 * p1 + m2 * p2))
            Aa = Pm @ (Am * fa[:, None])
            imagmax = max(imagmax, float(np.abs(Aa.imag).max()))
            sl = (3, 4) if D.get('side', 'A') == 'A' else (4, 3)          # chart B: its P is Q (as stage2t's slot)
            Y[:, sl[0], sl[0]] += np.abs(Aa.real) @ wtop[0]
            Y[:, sl[1], sl[1]] += np.abs(Aa.real) @ wtop[1]
            G = np.sqrt((Y ** 2).sum(axis=(1, 2)))
            np.maximum(best, G, out=best); bestw = max(bestw, float(np.sqrt((G ** 2).sum())))
    if domain:
        best = best[PH.word_orbits(k)].max(axis=0)
    return best, bestw, imagmax / max(amax, 1e-300)


if __name__ == '__main__':
    t, s = float(sys.argv[1]), float(sys.argv[2]); xs = [float(a) for a in sys.argv[3].split(',')]
    lay, i, j = sys.argv[4], int(sys.argv[5]), int(sys.argv[6]); mu = float(sys.argv[7]); kmax = int(sys.argv[8])
    nph = int(sys.argv[9]); pmode = sys.argv[10] if len(sys.argv) > 10 else 'nodes'
    bg = CL.Background(int(os.environ.get('SEED', '1')))
    T0 = time.time()
    D = point_data(bg, [(t, s, x) for x in xs], PH.LAY[lay]['h'][i], PH.HV[j], mu, kmax, pmode=pmode, xnodes=xs)
    print('data %.1f s' % (time.time() - T0), D['tm'], flush=True)
    out = dict(G0=[float(g) for g in D['G0']])
    for k in range(1, kmax + 1):
        T1 = time.time()
        per = []
        for ic in range(len(xs)):
            best, bw, im = phase_eval(D, k, ic, nph, domain=bool(int(os.environ.get('DOMAIN', '0'))))
            r = D['res'][k]
            per.append(dict(x=xs[ic], diag_Gmax=float(best.max()), diag_arg=int(best.argmax()), diag_Gw=bw, imag_rel=im,
                            phic_Gmax=float(r['Gmax'][ic]), phic_arg=int(r['Garg'][ic]), phic_Gw=float(r['Gw'][ic])))
            print(k, per[-1], '%.1f s' % (time.time() - T1), flush=True)
        out[k] = per
    json.dump(out, open(os.environ.get('DIAG_OUT', 'out/diag.json'), 'w'), indent=1)
