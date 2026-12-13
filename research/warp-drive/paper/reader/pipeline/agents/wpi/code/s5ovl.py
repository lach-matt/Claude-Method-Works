"""S5 (WP-I): the overlaps, prop:appc-overlap for the derivatives of order <= K (K + 2-jets), on every transition strip
of every element of the run's case row (built for case (1, D_A), layout B; the row and p are run parameters, s5own.open_run).

This is B-SOLV's overlapK.py (solver/overlapK.py, b8b93c59): the loop body that forms Lambda from the bounds of the
polynomial parts is copied verbatim (lines 279-367) and uses overlapK's MI, DM, dmexp, seed_bounds, series_p, coef_bounds,
PHI and U unchanged.  Changes, for memory and work:
  1. The strip coefficients of G_e and of G_e' - G_e (the D_q's inputs of prop:appc-overlap, "exact by
     lem:appc-reexpand (both polynomials re-expanded in the variables of the strip)") are formed by that re-expansion:
     the exact rational matrices of cert.affine_matrix for t and sigma (the strip covers all x, where the map is the
     identity), applied one t-row at a time in balls (256 bits, as overlapK), instead of evaluating each polynomial at
     the strip's (N+1)^3 Lobatto points and transforming (overlapK.strip_coeffs_signed, which holds several full
     2.66M-entry ball arrays).  In exact arithmetic the two are the same numbers (interpolation of a polynomial of
     degree <= N at N + 1 Chebyshev-Lobatto points returns its coefficients); here both are enclosures of them.
  2. A strip region shared by several elements (the xi-strip by (1, j) and (2, j), the v-strip by (i, 1) and (i, 2),
     the corner by all four) is re-expanded once: |coefficients| of each member's G and of each neighbouring pair's
     difference (the same polynomial up to sign for both members of the pair).
  3. Inputs bound to case.txt by its digest and to the run's row, p, (N_t, N_s) and M; every output records the
     binding; Lambda is kept per (ab, beta), not only per order, since the certificate eq:appc-certificate is per
     (ab, alpha).

usage:
  s5ovl.py region RUNDIR k [--K 4] [--prec 256]   strip region k (s5layout.strip_regions order: 0..4 for (1, D_A))
  s5ovl.py agg    RUNDIR i j [--K 4]               Lambda on each strip of element (i, j) (1-based) from the region files
"""
import sys, os, json, time, math, argparse
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
NAPP1 = os.environ.get('NAPP1', os.path.join(HERE, 'reused', 'napp1B'))
os.environ['NAPP1'] = NAPP1
for p_ in (NAPP1, os.path.join(HERE, 'reused'), HERE):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
import flint
from flint import arb, arb_mat, fmpq, fmpz_mat
import cert
from regform import regular_components
import overlapK
from overlapK import MI, DM, dmexp, seed_bounds, series_p, coef_bounds, PHI, U, JD
import s5case, s5layout, s5guard, s5own

FN = ('R', 'm', 'n', 'W', 's')


def ekey(e):
    return '%d%d' % (e[0] + 1, e[1] + 1)


def pkey(e, f):
    a, b = sorted([e, f])
    return '%s-%s' % (ekey(a), ekey(b))


def regions():
    return list(s5layout.strip_regions().items())


def abs_up(e):
    return (np.abs(np.array([float(x.mid()) for x in e])) + np.array([float(x.rad()) for x in e])) * (1 + 2.0 ** -50)


def cmd_region(rundir, k, K=4, prec=256, verbose=True):
    s5guard.start()
    t0 = time.time()
    cfg, case = s5own.open_run(rundir)
    s5layout.check_against_bsolv()
    regs = regions()
    if not 0 <= k < len(regs):
        raise s5case.Refused('no strip region %d (there are %d)' % (k, len(regs)))
    (xr, vr, kind), members = regs[k]
    L = s5layout.layout()
    xc, xh, vc, vh = (xr[0] + xr[1]) / 2, (xr[1] - xr[0]) / 2, (vr[0] + vr[1]) / 2, (vr[1] - vr[0]) / 2
    sc = (1 / float(xh), 1 / float(vh), 1.0)
    miB = MI(K + 2)
    pairs = set()
    for e in members:
        for (xr2, vr2, kind2, nb) in s5layout.strips(*e):
            if (tuple(xr2), tuple(vr2), kind2) == (xr, vr, kind):
                for f in nb:
                    pairs.add(tuple(sorted([e, f])))
    pairs = sorted(pairs)
    flint.ctx.prec = prec
    BG = {F: {} for F in FN}; BD = {F: {} for F in FN}; shas = {}
    for F in FN:
        tf = time.time()
        bl = {}
        for e in members:
            b = case.read_block(e[0] + 1, e[1] + 1, F)
            bl[e] = dict(p=b['p'], shape=b['shape'], Z=fmpz_mat(b['shape'][0], b['shape'][1] * b['shape'][2], b['Z']))
            shas['%d %d %s' % (e[0] + 1, e[1] + 1, F)] = b['sha']
            del b
        n1, n2, n3 = bl[members[0]]['shape']
        if any(bl[e]['shape'] != (n1, n2, n3) for e in members):
            raise s5case.Refused('blocks of one region differ in shape')
        rows, Rs = {}, {}
        for e in members:
            mx, hx = L['xi'][e[0]]; mv, hv = L['v'][e[1]]
            A = cert.affine_matrix(n1, (xc - mx) / hx, xh / hx)
            rows[e] = [[s5own.qa(A[a][k1]) for a in range(n1)] for k1 in range(n1)]
            As = cert.affine_matrix(n2, (vc - mv) / hv, vh / hv)
            Rs[e] = s5own.arb_mat_fr([[As[b][k2] for b in range(n2)] for k2 in range(n2)]) * s5own.qa(Fr(1, 10 ** bl[e]['p']))
        absG = {e: np.zeros((n1, n2 * n3)) for e in members}; absD = {pq: np.zeros((n1, n2 * n3)) for pq in pairs}
        for k1 in range(n1):
            C = {}
            for e in members:
                v = arb_mat(1, n1, rows[e][k1]) * bl[e]['Z']
                C[e] = Rs[e] * arb_mat(n2, n3, v.entries())
                absG[e][k1] = abs_up(C[e].entries())
            for (e, f) in pairs:
                absD[(e, f)][k1] = abs_up((C[f] - C[e]).entries())
        for e in members:
            BG[F][ekey(e)] = coef_bounds(absG[e].reshape(n1, n2, n3), miB, sc).tolist()
        for (e, f) in pairs:
            BD[F][pkey(e, f)] = coef_bounds(absD[(e, f)].reshape(n1, n2, n3), miB, sc).tolist()
        del bl, absG, absD
        if verbose:
            print('  region %d (%s) field %s: %.0f s %s' % (k, kind, F, time.time() - tf, s5guard.usage()), flush=True)
    out = dict(kind='region', region=k, strip=[[str(q) for q in xr], [str(q) for q in vr]], strip_kind=kind,
               members=[ekey(e) for e in members], pairs=[pkey(e, f) for (e, f) in pairs], K=K, prec=prec,
               binding=dict(case.binding([]), blocks=shas),
               BG=BG, BD=BD, secs=time.time() - t0, resources=s5guard.usage(), code=s5own.code_md5s())
    out['code']['s5ovl.py'] = s5own.md5(os.path.abspath(__file__))
    fn = os.path.join(rundir, 'region_%d.json' % k)
    json.dump(out, open(fn + '.tmp', 'w')); os.replace(fn + '.tmp', fn)
    return out


def cmd_agg(rundir, i, j, K=4, nsub=(6, 3), verbose=True):
    s5guard.start()
    cfg, case = s5own.open_run(rundir)
    L = s5layout.layout()
    regs = regions()
    S = s5layout.strips(i, j)
    miB = MI(K + 2); mi = MI(K); DM.mi = mi
    dxi, dv = float(L['dxi']), float(L['dv'])
    res = []; shas = {}
    for (xr, vr, kind, nb) in S:
        t0 = time.time()
        kk = [n for n, (key, mem) in enumerate(regs) if key == (tuple(xr), tuple(vr), kind)]
        if len(kk) != 1:
            raise s5case.Refused('strip of element (%d,%d) is not one region' % (i + 1, j + 1))
        R = json.load(open(os.path.join(rundir, 'region_%d.json' % kk[0])))
        s5case.check_binding(R, case)
        if R['K'] != K or R['strip'] != [[str(q) for q in xr], [str(q) for q in vr]] or ekey((i, j)) not in R['members']:
            raise s5case.Refused('region file %d does not match strip %s of element (%d,%d)' % (kk[0], kind, i + 1, j + 1))
        shas.update(R['binding']['blocks'])
        BG = {F: np.array(R['BG'][F][ekey((i, j))]) for F in FN}
        BD = {F: [np.array(R['BD'][F][pkey((i, j), e)]) for e in nb] for F in FN}
        # ---- verbatim from overlapK.overlapK (b8b93c59), lines 279-367 ----
        emax = max(abs(float(vr[0]) - 0.5), abs(float(vr[1]) - 0.5))
        E4 = [24 / math.factorial(4 - k) * emax ** (4 - k) if k <= 4 else 0.0 for k in range(K + 3)]
        def wb(a, b):        # |d_xi^a d_v^b (chi psi)| for the strip kind
            cu = PHI[a] / (2 * dxi) ** a if kind in ('xi', 'corner') else (1.0 if a == 0 else 0.0)
            cv = PHI[b] / (2 * dv) ** b if kind in ('v', 'corner') else (1.0 if b == 0 else 0.0)
            return cu * cv
        def leib_e4(Bp, wfun):
            out = np.zeros(miB.n)
            for k, (b1, b2, b3) in enumerate(miB.L):
                s = 0.0
                for a1 in range(b1 + 1):
                    for c2 in range(b2 + 1):
                        for d2 in range(b2 - c2 + 1):
                            r2 = b2 - c2 - d2
                            m = math.comb(b1, a1) * math.factorial(b2) // (math.factorial(c2) * math.factorial(d2) * math.factorial(r2))
                            s += m * E4[c2] * wfun(a1, d2) * Bp[miB.ix[(b1 - a1, r2, b3)]]
                out[k] = s * U
            return out
        BQ = {F: leib_e4(BG[F], lambda a, b: 1.0 if a == 0 and b == 0 else 0.0) for F in FN}
        BdF = {F: sum(leib_e4(B, wb) for B in BD[F]) for F in FN}
        # seed bounds on a subdivision of the strip
        nsx, nsv = nsub
        sR = {}; sW = {}; sO = {}; Rmin = 1e300; Omin = 1e300; Omax = 0.0; p1b = None; p2b = None
        for q1 in range(nsx):
            x0 = float(xr[0]) + float(xr[1] - xr[0]) * q1 / nsx; x1 = float(xr[0]) + float(xr[1] - xr[0]) * (q1 + 1) / nsx
            xb = arb((x0 + x1) / 2, (x1 - x0) / 2 * U)
            pa, pb = series_p(xb, K + 3)
            p1b = pa if p1b is None else [max(a, b) for a, b in zip(p1b, pa)]; p2b = pb if p2b is None else [max(a, b) for a, b in zip(p2b, pb)]
            for q2 in range(nsv):
                v0 = float(vr[0]) + float(vr[1] - vr[0]) * q2 / nsv; v1 = float(vr[0]) + float(vr[1] - vr[0]) * (q2 + 1) / nsv
                vb = arb((v0 + v1) / 2, (v1 - v0) / 2 * U)
                bnd, rmin, omin, omax = seed_bounds(xb, vb, K + 3)
                for key, val in bnd['R'].items(): sR[key] = max(sR.get(key, 0.0), val)
                for key, val in bnd['W'].items(): sW[key] = max(sW.get(key, 0.0), val)
                for key, val in bnd['O'].items(): sO[key] = max(sO.get(key, 0.0), val)
                Rmin = min(Rmin, rmin); Omin = min(Omin, omin); Omax = max(Omax, omax)
        # field derivative bounds (orders <= K + 2) on the hull of F_e + theta dF
        BF = {}
        for F in FN:
            b = BQ[F] + BdF[F]
            if F in ('R', 'W'):
                sd = sR if F == 'R' else sW
                b = b + np.array([sd.get((bb[0], bb[1]), 0.0) if bb[2] == 0 else 0.0 for bb in miB.L])
            BF[F] = b * U
        # the 2-jet inputs as DMs with gradients
        qidx = {(F, d): n for n, (F, d) in enumerate((F, d) for F in FN for d in JD)}
        DM.NQ = len(qidx)
        def jet(F, d):
            dd = JD[d]
            arr = np.array([BF[F][miB.ix[tuple(a + b for a, b in zip(bb, dd))]] for bb in mi.L])
            g = np.zeros((DM.NQ, mi.n)); g[qidx[(F, d)], 0] = 1.0
            return DM(arr, 0.0, g)
        Jx = {F: {d: jet(F, d) for d in JD} for F in FN}
        Rlo = Rmin - BQ['R'][0] - BdF['R'][0]
        Jx['R'][''].lo = Rlo
        P1 = DM(np.array([p1b[bb[0]] if bb[1] == 0 and bb[2] == 0 else 0.0 for bb in mi.L]))
        P2 = DM(np.array([p2b[bb[0]] if bb[1] == 0 and bb[2] == 0 else 0.0 for bb in mi.L]))
        J = {}
        for F in FN:
            jx = Jx[F]
            J[F] = {'': jx[''], 'u': P1 * jx['u'], 'v': jx['v'], 'x': jx['x'], 'uu': P1 * P1 * jx['uu'] + P2 * jx['u'],
                    'uv': P1 * jx['uv'], 'vv': jx['vv'], 'ux': P1 * jx['ux'], 'vx': jx['vx'], 'xx': jx['xx']}
        X = DM(np.array([1.0 if bb == (0, 0, 0) else (1.0 if bb == (0, 0, 1) else 0.0) for bb in mi.L]))
        Sx = (DM.const(2) * J['m'][''] + DM.const(2) * J['n']['']) / 3
        ES = dmexp(Sx)
        Om = DM(np.array([sO.get((bb[0], bb[1]), 0.0) if bb[2] == 0 else 0.0 for bb in mi.L]), Omin)
        PW = DM(np.array([(BQ['W'] + BdF['W'])[miB.ix[bb]] for bb in mi.L]), 0.0, None)
        gW = np.zeros((DM.NQ, mi.n)); gW[qidx[('W', '')], 0] = 1.0; PW.g = gW
        OM2 = Om * dmexp(DM.const(2) * PW)
        OM2.lo = Omin * math.exp(-2 * PW.d[0]) / U
        f = regular_components(X, J, ES, OM2, one=DM.const(1))
        Rr = J['R']['']
        rho = (Rr * Rr) * (Rr * Rr) / math.sqrt(72)
        # Lambda_alpha = sum_q sum_{beta <= alpha} C(alpha, beta) g[q, beta] sup|d^(alpha - beta) dJ_q|
        dJ = np.zeros((DM.NQ, mi.n))
        for (F, d), q in qidx.items():
            dd = JD[d]
            dJ[q] = [BdF[F][miB.ix[tuple(a + b for a, b in zip(bb, dd))]] for bb in mi.L]
        lam = {}
        for ab, e in f.items():
            E = rho * e
            G = E.g if E.g is not None else np.zeros((DM.NQ, mi.n))
            tot = np.zeros(mi.n)
            for q in range(DM.NQ): tot += mi.conv(G[q], dJ[q])
            lam[ab] = tot
        mx_, hx_ = L['xi'][i]; mv_, hv_ = L['v'][j]
        conv = np.array([float(hx_) ** bb[0] * float(hv_) ** bb[1] for bb in mi.L])      # to (t, sigma, x)
        lam_tsx = {ab: (v * conv).tolist() for ab, v in lam.items()}
        byord = {k: max(max(lam_tsx[ab][mi.ix[bb]] for bb in mi.L if sum(bb) == k) for ab in lam_tsx) for k in range(K + 1)}
        # ---- end of the verbatim block ----
        res.append(dict(strip=[[str(q) for q in xr], [str(q) for q in vr]], kind=kind, neighbours=[ekey(e) for e in nb],
                        region=kk[0], Lambda=lam_tsx, beta=[''.join(map(str, bb)) for bb in mi.L], Lambda_by_order=byord,
                        Dmax=float(max(BdF[F][0] for F in FN)), Rlo=Rlo, secs=time.time() - t0))
        if verbose:
            print('element (%d,%d) strip %s xi [%.4f, %.4f] v [%.4f, %.4f]: max|dF| %.2e; Lambda by order (t, sigma, x): %s (R >= %.2f, %.0f s)' %
                  (i + 1, j + 1, kind, float(xr[0]), float(xr[1]), float(vr[0]), float(vr[1]), res[-1]['Dmax'],
                   ' '.join('%d: %.2e' % (k, v) for k, v in byord.items()), Rlo, res[-1]['secs']), flush=True)
    out = dict(kind='overlap', element=[i + 1, j + 1], K=K, nsub=list(nsub),
               binding=dict(case.binding([]), blocks=shas),
               strips=res, resources=s5guard.usage(), code=s5own.code_md5s())
    out['code']['s5ovl.py'] = s5own.md5(os.path.abspath(__file__))
    fn = os.path.join(rundir, 'ovl_%d%d.json' % (i + 1, j + 1))
    json.dump(out, open(fn + '.tmp', 'w'), indent=1); os.replace(fn + '.tmp', fn)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['region', 'agg'])
    ap.add_argument('rundir'); ap.add_argument('a', type=int); ap.add_argument('b', type=int, nargs='?')
    ap.add_argument('--K', type=int, default=4); ap.add_argument('--prec', type=int, default=256)
    a = ap.parse_args()
    try:
        if a.cmd == 'region':
            cmd_region(a.rundir, a.a, a.K, a.prec)
        else:
            cmd_agg(a.rundir, a.a - 1, a.b - 1, a.K)
    except s5case.Refused as ex:
        print('REFUSED:', ex, flush=True)
        sys.exit(2)
