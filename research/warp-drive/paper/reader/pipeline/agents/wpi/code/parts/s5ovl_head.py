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
