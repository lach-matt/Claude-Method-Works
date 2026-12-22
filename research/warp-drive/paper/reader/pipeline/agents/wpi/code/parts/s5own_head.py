"""S5 (WP-I): the element's own part of the certificate, prop:appc-element-bound, on the box 𝔅 of sec:appc-box, built for
the production of case (1, D_A) (case.txt, layout B, M_e = 184, p = 52), with K = 4; the case row and p are run
parameters (RUNDIR/run.json: "row", "p"), so the same program serves another row or a candidate p.

What is computed (eq:appc-element-bound):  for each component ab of f~ (ll, ln, nn, lx, nx, xx, 11, 22; f~_lx, f~_nx
divided by sqrt(w), regform.py) and each alpha with |alpha| <= K,
    sup_𝔅 |d_t^a1 d_sigma^a2 d_x^a3 f~_ab(F_ij)| <= (sum |c^(ab,alpha)| + E_alpha)/(t_h^a1 sigma_h^a2),
with c the coefficients of the interpolant at the Chebyshev-Lobatto points (lem:appc-coefficients), E_alpha the tail
eq:appc-ealpha from the majorant M of lem:appc-majorant on the polyellipse E_rho, after the analytic checks (i)-(iii) of
lem:appc-analytic.

This is B-SOLV's cert3.py (solver/cert3.py, fe911320), with the same formulas, ball arithmetic and reused routines
(cert.seed_jets, cert.node_jets, cert.residual_at, cert.analytic_checks, cert.filled_boxes, cert.Ssum, cert.Tl1,
cert.lobatto, majorant.Maj, regform.regular_components, and cert3.majorant_from's body after its sums, copied verbatim
below).  Changes, each for memory (B-SOLV's run of cert3 on these tables needed > 11 GB), each the same number or an
enclosure of it, as sec:appc-box allows ("every number used is either exact or an interval that contains the exact
value"):
  1. The values of G^F and of its nine first and second (t, sigma, x)-derivatives at the nodes are formed directly as
     sum z_abk T_a^(d1)(t_l) T_b^(d2)(sigma_l) T_k^(d3)(x_l) 10^-p, with T^(d)(y) by the three-term recurrences in
     balls at the node's own (t, sigma, x), instead of re-expanding the integers on 𝔅 and differentiating them exactly
     (cert3.prepare).  Same polynomial, same point: same value.
  2. The node values of g_ab are transformed in (sigma, x) per t-node in balls (as cert3), then stored per entry as a
     float64 midpoint with, per (ab, t-node), the largest radius; the stored number m and the ball [c +/- r] satisfy
     |exact - m| <= r_max + 2^-52 |m|.  The transform in t is then a float64 product D1 . MID, bounded rigorously:
     |sum_l D1_kl x_l - fl(D1 . MID)_k| <= gamma (|D1| . |MID|)_k with gamma = 2 (N1 + 4) 2^-52 (the error of a dot
     product of N1 + 1 terms in any order, the rounding of D1 and of the stored midpoints), plus (|D1| . r_max)_k.
     Chunks of t-nodes go to disk, so a job can resume and needs no node values in memory.
  3. The weighted coefficient sums of Q^F = (v - 1/2)^4 G^F re-expanded on 𝔅 and of its derivatives (the majorant's
     inputs) are formed in balls one t-row at a time from the exact rational re-expansion matrices (cert.affine_matrix,
     lem:appc-reexpand), the exact derivative matrices (eq:tl5-cheb-derivative) and the exact multiplication by
     alpha + beta tau_2, instead of exact integer arrays; each |c| is taken as |mid| + rad (an upper bound).
  4. The layout is def:appc-layouts' for the run's row (layout B for (1, D_A); s5layout.py), and the inputs are bound
     to case.txt by its digest and to the run's row, p, (N_t, N_s) and M (s5case.py); every output records the binding.

usage:
  s5own.py scan  RUNDIR i j rho1,rho2,rho3 [rho ...]       M for each rho, N for the tail tolerance, node counts
  s5own.py run   RUNDIR i j --rho r1,r2,r3|best [--N n1,n2,n3] [--tol3 T] [--prec 192] [--K 4] [--chunk 2] [--lmax L]
  s5own.py reduce RUNDIR i j                                (run calls it when every chunk is present)
A scan writes RUNDIR/scan_ij.json; run then reuses its majorant sums for a scanned rho (M recomputed from them and
required to equal the scan's), and --rho best takes the scanned rho with the fewest nodes at the same tol3.  A run
killed at any point resumes when the same command is given again: finished chunks are kept, a chunk cut off mid-write
(part_*.npz) is removed, and a change of rho, N, box, precision, chunking or case is refused.
(i, j are 1-based; RUNDIR/run.json names case.txt, digests.txt, the expected digests, the case row ("1DA", "2DA", "2Ds"
or "1Ds") and p; optional "degrees": [N_t, N_s] and "M": [M_e, ...] replace the row's printed values, for a test case.
Every block header must carry that p and those degrees, or the run is refused.)
"""
import sys, os, json, time, math, glob, hashlib, argparse, itertools
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
NAPP1 = os.environ.get('NAPP1', os.path.join(HERE, 'reused', 'napp1B'))
for p_ in (NAPP1, HERE):
    if p_ not in sys.path:
        sys.path.insert(0, p_)
import flint
from flint import arb, arb_mat, fmpq, fmpz_mat
import cert, majorant
from regform import regular_components
import s5case, s5layout, s5guard

FN = ('R', 'm', 'n', 'W', 's')
COMPS = ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22')
DER = cert.DER
PAIRS = sorted(set((a[0], a[1]) for a in DER.values()))
U = 1 + 2.0 ** -50


def qa(f):
    f = Fr(f)
    return arb(fmpq(f.numerator, f.denominator))


def md5(path):
    return hashlib.md5(open(path, 'rb').read()).hexdigest()


def code_md5s():
    names = ['s5own.py', 's5case.py', 's5layout.py', 's5guard.py']
    out = {n: md5(os.path.join(HERE, n)) for n in names if os.path.exists(os.path.join(HERE, n))}
    for n in ('cert.py', 'majorant.py', 'regform.py', 'rep.py', 'overlap.py'):
        out['napp1B/' + n] = md5(os.path.join(NAPP1, n))
    return out


def fdown(f):
    """a float <= the Fraction f"""
    x = float(f)
    return x if Fr(x) <= Fr(f) else math.nextafter(x, -math.inf)


# ----------------------------------------------------------------------------------------------- run directory, case
def open_run(rundir):
    """the run's case, bound to its digests and to the run parameters: the case row (layout, u*, mu) and p, with the
    row's printed (N_t, N_s) and M unless run.json replaces them"""
    cfg = json.load(open(os.path.join(rundir, 'run.json')))
    if cfg.get('row') not in s5layout.ROWS or not isinstance(cfg.get('p'), int):
        raise s5case.Refused('run.json must name a case row (one of %s) and an integer p: both are run parameters' % sorted(s5layout.ROWS))
    R = s5layout.use_row(cfg['row'])
    case = s5case.Case(cfg['case'], cfg['digests'], expect_case=cfg['expect_case'], expect_digests=cfg['expect_digests'])
    case.set_run(cfg['row'], cfg['p'], cfg.get('degrees', R['NtNs']), cfg.get('M', R['M']),
                 [(i + 1, j + 1) for (i, j) in s5layout.elements()])
    return cfg, case


def load_element(case, i, j):
    """the five blocks of element (i, j) (0-based) as FLINT integer matrices (rows a, columns b (M_e + 1) + k)"""
    bl = {}
    for F in FN:
        b = case.read_block(i + 1, j + 1, F)
        n1, n2, n3 = b['shape']
        bl[F] = dict(p=b['p'], shape=b['shape'], Z=fmpz_mat(n1, n2 * n3, b['Z']), sha=b['sha'])
        del b
        check_matrix(case, (i + 1, j + 1, F), bl[F])
    shp = set(bl[F]['shape'] for F in FN); ps = set(bl[F]['p'] for F in FN)
    if len(shp) != 1 or len(ps) != 1:
        raise s5case.Refused('blocks of element (%d,%d) differ in shape or p' % (i + 1, j + 1))
    return bl


def check_matrix(case, key, blk):
    """the integers in the FLINT matrix actually used: their count of nonzeros and S1 against digests.txt (a coefficient
    altered after the block was read is refused here)"""
    ent = blk['Z'].entries()
    nz = sum(1 for z in ent if z != 0); S1 = sum(int(z) for z in ent)
    dg = case.D['blocks'][key]
    if nz != dg['nonzero'] or S1 != dg['S1'] or int(ent[0]) != dg['z000']:
        raise s5case.Refused('block %s: the matrix in memory differs from digests.txt (nonzero %d, S1 %d)' % (key, nz, S1))


# ----------------------------------------------------------------------------------------------- exact small matrices
def deriv_matrix(n):
    """(D c)_i = (2/(1 + delta_i0)) sum_{i' > i, i' - i odd} i' c_i'  (eq:tl5-cheb-derivative), integers"""
    D = [[0] * n for _ in range(n)]
    for i in range(n):
        for ip in range(i + 1, n, 2):
            D[i][ip] = (2 if i > 0 else 1) * ip
    return D


def mul_lin(Mrows, alpha, beta):
    """rows of (alpha + beta tau) * (sum_k c_k T_k): T_k -> alpha T_k + beta/2 (T_{k+1} + T_{|k-1|}); exact"""
    n = len(Mrows); m = len(Mrows[0])
    out = [[Fr(0)] * m for _ in range(n + 1)]
    for k in range(n):
        for c in range(m):
            v = Mrows[k][c]
            if v == 0:
                continue
            out[k][c] += alpha * v
            out[k + 1][c] += beta / 2 * v
            out[abs(k - 1)][c] += beta / 2 * v
    return out


def arb_mat_fr(rows):
    return arb_mat([[qa(x) for x in r] for r in rows])


def cheb_rows(pts, n, dmax=2):
    """rows[d][l] = [T_k^(d)(pts[l]) for k < n], by the three-term recurrences in balls"""
    out = [[None] * len(pts) for _ in range(dmax + 1)]
    for l, x in enumerate(pts):
        T = [arb(1), x]; T1 = [arb(0), arb(1)]; T2 = [arb(0), arb(0)]
        for k in range(2, n):
            T.append(2 * x * T[k - 1] - T[k - 2])
            T1.append(2 * T[k - 1] + 2 * x * T1[k - 1] - T1[k - 2])
            T2.append(4 * T1[k - 1] + 2 * x * T2[k - 1] - T2[k - 2])
        rows = (T[:n], T1[:n], T2[:n])
        for d in range(dmax + 1):
            out[d][l] = rows[d]
    return out


def dct_mat(Nd):
    """cert3.dct_mat (unchanged)"""
    rows = []
    for kk in range(Nd + 1):
        r = []
        for l in range(Nd + 1):
            w = arb(1) if 0 < l < Nd else arb(1) / 2
            c = w * arb(fmpq(kk * l, Nd)).cos_pi() * 2 / Nd
            if kk == 0 or kk == Nd: c = c / 2
            r.append(c)
        rows.append(r)
    return arb_mat(rows)


# ----------------------------------------------------------------------------------------------- majorant inputs
def majorant_sums(bl, L, i, j, box, rhos, prec=192, verbose=True, cache=None, fields=FN):
    """for each rho: BQ[F][name] >= sum_{k1 k2 k3} |c^(name)_k| rho1^k1 rho2^k2 rho3^k3, c the Chebyshev coefficients in
    tau of the name-derivative (in tau) of Q^F = (v - 1/2)^4 G^F re-expanded on the box (cert3.prepare's Q, and
    cert3.majorant_from's csum of deriv_int(Q)); also the radius share of each sum"""
    old = flint.ctx.prec; flint.ctx.prec = prec
    t0 = time.time()
    mx, hx = L['xi'][i]; mv, hv = L['v'][j]
    tc, th, sc, sh = box
    alpha = Fr(mv) + Fr(hv) * sc - Fr(1, 2); beta = Fr(hv) * sh
    BQ = {r: {F: {nm: 0.0 for nm in DER} for F in FN} for r in rhos}
    RQ = {r: {F: {nm: 0.0 for nm in DER} for F in FN} for r in rhos}
    # cache: the sums of each finished field, so that a job killed part way loses at most one field.  Used only when
    # it was formed for the same blocks (digests), box, rho list and precision.
    ckey = dict(blocks={F: bl[F]['sha'] for F in FN}, box=[str(q) for q in box], rhos=[list(r) for r in rhos], prec=prec)
    done = {}
    if cache and os.path.exists(cache):
        cj = json.load(open(cache))
        if cj.get('key') == ckey:
            done = cj['fields']
    for F in fields:
        if F in done:
            for n_, r in enumerate(rhos):
                BQ[r][F] = done[F]['BQ'][n_]; RQ[r][F] = done[F]['RQ'][n_]
            if verbose:
                print('  majorant sums %s: from the cache' % F, flush=True)
            continue
        n1, n2, n3 = bl[F]['shape']; Zm = bl[F]['Z']; p = bl[F]['p']
        A = cert.affine_matrix(n1, tc, th)
        R0 = arb_mat_fr([[A[a][k] for a in range(n1)] for k in range(n1)])
        Dt = arb_mat(deriv_matrix(n1))
        Rt = [R0, Dt * R0, Dt * (Dt * R0)]
        rows = [[[Rt[o][k, a] for a in range(n1)] for k in range(n1)] for o in range(3)]
        As = cert.affine_matrix(n2, sc, sh)
        Ms = [[As[b][k] for b in range(n2)] for k in range(n2)]
        for _ in range(4):
            Ms = mul_lin(Ms, alpha, beta)
        Msa = arb_mat_fr(Ms) * qa(Fr(1, 10 ** p))                  # (n2 + 4) x n2, with the quantum
        Dsa = arb_mat(deriv_matrix(n2 + 4)); Dxt = arb_mat(deriv_matrix(n3)).transpose()
        W2 = {r: r[1] ** np.arange(n2 + 4) for r in rhos}; W3 = {r: r[2] ** np.arange(n3) for r in rhos}
        for k1 in range(n1):
            S = [arb_mat(n2, n3, (arb_mat(1, n1, rows[o][k1]) * Zm).entries()) for o in range(3)]
            Q0 = Msa * S[0]; Qs = Dsa * Q0; Qx = Q0 * Dxt
            Q1 = Msa * S[1]
            mats = {'': Q0, 's': Qs, 'ss': Dsa * Qs, 'x': Qx, 'sx': Qs * Dxt, 'xx': Qx * Dxt,
                    't': Q1, 'ts': Dsa * Q1, 'tx': Q1 * Dxt, 'tt': Msa * S[2]}
            for nm, Mq in mats.items():
                e = Mq.entries()
                mid = np.abs(np.array([float(x.mid()) for x in e])).reshape(n2 + 4, n3)
                rad = np.array([float(x.rad()) for x in e]).reshape(n2 + 4, n3)
                up = (mid + rad) * U
                for r in rhos:
                    w1 = r[0] ** k1
                    BQ[r][F][nm] += w1 * float(W2[r] @ up @ W3[r])
                    RQ[r][F][nm] += w1 * float(W2[r] @ rad @ W3[r])
        if verbose:
            print('  majorant sums %s: %.0f s' % (F, time.time() - t0), flush=True)
        if cache:
            done[F] = dict(BQ=[BQ[r][F] for r in rhos], RQ=[RQ[r][F] for r in rhos])
            json.dump(dict(key=ckey, fields=done), open(cache + '.tmp', 'w')); os.replace(cache + '.tmp', cache)
    for r in rhos:
        for F in FN:
            for nm in DER:
                BQ[r][F][nm] *= (1 + 1e-10)
    flint.ctx.prec = old
    return BQ, RQ


def majorant_from_BQ(BQ, L, i, j, sub, rho, nbox=24, nH=0.08):
    """cert3.majorant_from with its sums BQ given (lines 86-136 of solver/cert3.py, copied verbatim below)"""
    flint.ctx.prec = 128
    mx, hx = L['xi'][i]; mv, hv = L['v'][j]
    tc, th, sc, sh = (Fr(q) for q in sub)
    # ---- verbatim from cert3.majorant_from (fe911320), lines 86-136 ----
