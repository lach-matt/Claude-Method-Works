"""G0 final evaluation (computed, floating point).  usage: final.py SOURCE [ustar ...]
SOURCE = seedD (the exact seed over [-10, u*] x [1/2, 7/2]), appD:<file> (provisional approximant on D*, chart
[-10, -1.1] x [1/2, 7/2]), pi (rcert5_C3R on Pi), seedPi (the seed on Pi's nodes).
For each region: level-0 rates (V, Sym^2), level-3 rates (Sym^2 + same-level commutator coupling; and + an estimated
cross-level surcharge with mu = 0.01), G from gconst, closing multipliers M1 (single) and Mw (weighted)."""
import sys, json, time
import numpy as np
import sources as S, lemmaF as LF, drive0 as D0, lvl3, gconst, evalapp as EA

MU = 0.01
C1 = 1.5 * (np.sqrt(5) + 4)          # first-order commutator coefficient (crude count), see G0.md


def build(src, ustar, nt=64, ns=49, nx=21):
    if src == 'seedD':
        xi = np.linspace(np.arcsinh(-9 / 0.002), np.arcsinh((ustar + 1) / 0.002), 72)
        u = -1 + 0.002 * np.sinh(xi); v = np.linspace(0.5, 3.5, ns); x = np.array([0.3])
        U, V, X = np.meshgrid(u, v, x, indexing='ij')
        F = S.seed(U, V, X, 3)
    else:
        if src.startswith('appD:'):
            Z = np.load(src[5:]); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
        else:
            Z = np.load(S.NPZ_R); ch = S.Chart(-4.0, -1.1, 11 / 20, 8 / 5)
        Cd = {k: Z[k] for k in Z.files}
        F, U, V, X = S.approx_from_cheb(Cd, ch, EA.nodes(nt), EA.nodes(ns), EA.gauss(nx), 3)
        if src == 'seedPi':
            F = S.seed(U, V, X, 3)
    return F, U, V, X


def restrict(geo, iu, jv):
    out = {}
    sh = geo['shape']
    for k, val in geo.items():
        if isinstance(val, np.ndarray) and val.shape[0] == int(np.prod(sh)):
            out[k] = val.reshape(sh + val.shape[1:])[np.ix_(iu, jv)].reshape((-1,) + val.shape[1:])
        else:
            out[k] = val
    out['shape'] = (len(iu), len(jv), sh[2])
    return out


def rates(geo, cd, U, V, Rs, Rsv, Rsu, u, v, par, mode):
    zL, zLb = D0.weights(par, U, V, Rs)
    k_i, k_o, e_i, e_o, l_v, l_u = par
    B, Eo, Ei = LF.assemble(geo, zL.ravel(), zLb.ravel(), (zL * (-e_i * Rsv / Rs - l_v)).ravel(),
                            (zLb * (-e_o * Rsu / Rs - l_u)).ravel(), full=(mode != 'V'))
    if mode in ('L3', 'L3x'):
        B = lvl3.add_comm(B, geo, cd)
    if mode == 'L3x':
        dpi = cd['dpiT'] + 3 * np.sqrt(cd['piE2'])
        a = np.array([0.5, 0.5, 0, 0, 0]); D2 = np.diag([0.5, 0.5, 1, 1, 0])
        coef = 2 * geo['O2'] * geo['nX'] * np.sqrt(MU) * C1 * 2 * dpi
        B = B + coef[:, None, None] * (0.5 * (np.outer(a, a) + D2))[None]
    ar = LF.ray_rates(B, Eo, Ei, D0.TS).reshape((len(D0.TS),) + U.shape).max(axis=3)
    a_o, a_i, A, Bv = LF.lp_rates(ar, D0.TS, u, v)
    return A, Bv, a_o, a_i


def main():
    src = sys.argv[1]
    ustars = [float(s) for s in sys.argv[2:]] or [-1.1]
    results = {}
    if src == 'seedD':
        cases = [(us, None) for us in ustars]
    else:
        cases = [(None, us) for us in ustars]
    F = U = None
    for build_ustar, cut in cases:
        if F is None or build_ustar is not None:
            F, U, V, X = build(src, build_ustar if build_ustar is not None else -1.1)
            t0 = time.time()
            geo_all = LF.pointwise(F, U, V, X, N=2, full=True)
            cd_all = lvl3.commutator_data(F, U, V, X, N=3)
            Fs = S.seed(U, V, X, 2)
            print('[%s] geometry and commutator data %.0f s' % (src, time.time() - t0), flush=True)
        u = U[:, 0, 0]; v = V[0, :, 0]
        ust = build_ustar if build_ustar is not None else cut
        iu = np.nonzero(u <= ust + 1e-9)[0]; jv = np.arange(len(v))
        geo = restrict(geo_all, iu, jv)
        cd = {k: (val.reshape(U.shape)[np.ix_(iu, jv)].ravel() if isinstance(val, np.ndarray) else val) for k, val in cd_all.items()}
        Ur, Vr = U[np.ix_(iu, jv)], V[np.ix_(iu, jv)]
        Rs = Fs['R'].val[np.ix_(iu, jv)]; Rsv = Fs['R'].deriv_value((0, 1, 0))[np.ix_(iu, jv)]
        Rsu = Fs['R'].deriv_value((1, 0, 0))[np.ix_(iu, jv)]
        ur, vr = u[iu], v
        p, f = D0.optimise(geo, Ur, Vr, Rs, Rsv, Rsu, ur, vr, par0=np.array([0.008, -0.015, 2.844, 2.153, -0.016, 0.033]), iters=40)
        row = {'par': list(p)}
        for mode in ('V', 'S2', 'L3', 'L3x'):
            A, Bv, a_o, a_i = rates(geo, cd, Ur, Vr, Rs, Rsv, Rsu, ur, vr, p, mode)
            row[mode] = dict(A=A, B=Bv, log10F2=(A + Bv) / np.log(10) + np.log10(2))
            if mode == 'L3x':
                a_o3, a_i3 = a_o, a_i
            if mode == 'L3':
                a_o3s, a_i3s = a_o, a_i
        # G and closing (level 3 rates with the cross-level estimate)
        sh = Ur.shape
        O2 = geo['O2'].reshape(sh).min(axis=2); c = geo['c'].reshape(sh)[:, :, 0]
        Rmin = F['R'].val[np.ix_(iu, jv)].min(axis=2)
        Krec = cd['Krec'].reshape(sh).max(axis=2); lamM = cd['lamM'].reshape(sh).min(axis=2)
        zL, zLb = D0.weights(p, Ur, Vr, Rs)
        g = gconst.gq(ur, vr, O2, c, Rmin, Krec, lamM, zLb[:, :, 0], a_o3, a_i3)
        Sx = (ur[-1] - ur[0]) + (vr[-1] - vr[0])
        row['G'] = dict(CSmax=g['CSmax'], CSmed=g['CSmed'], cNL=g['cNL'], SNL=g['SNL'], G=g['G'], SFNL=g['SFNL'])
        F3sq = g['F2']
        row['closing'] = dict(F3sq=F3sq, log10_F3sqG=np.log10(F3sq * g['G']),
                              M1=4 * F3sq * g['G'], Mw=4 * np.sqrt(2) * g['cNL'] * g['SFNL'])
        row['maxpi'] = dict(piT=float(cd['piT'].max()), piE=float(np.sqrt(cd['piE2']).max()), dpiT=float(cd['dpiT'].max()),
                            Krec=float(cd['Krec'].max()))
        results['%.2f' % ust] = row
        print('[%s] u* = %.2f: V %.2f | S2 %.2f | L3 %.2f | L3x %.2f  (log10 F^2);  G = %.3g (C_S max %.3g, S_NL %.3g);'
              ' log10 F3^2 G = %.2f; M1 = %.3g, Mw = %.3g; max pi^T %.3f pi^E %.3f dpi^T %.3f' %
              (src, ust, row['V']['log10F2'], row['S2']['log10F2'], row['L3']['log10F2'], row['L3x']['log10F2'], g['G'],
               g['CSmax'], g['SNL'], row['closing']['log10_F3sqG'], row['closing']['M1'], row['closing']['Mw'],
               row['maxpi']['piT'], row['maxpi']['piE'], row['maxpi']['dpiT']), flush=True)
        np.savez('final_%s_%.2f.npz' % (src.replace(':', '_').replace('/', '_'), ust), u=ur, v=vr, a_o3=a_o3, a_i3=a_i3,
                 a_o3s=a_o3s, a_i3s=a_i3s)
    json.dump(results, open('final_%s.json' % src.replace(':', '_').replace('/', '_'), 'w'), indent=1, default=float)


if __name__ == '__main__':
    main()
