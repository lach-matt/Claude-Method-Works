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
    box = (arb(fmpq(mx.numerator, mx.denominator)), arb(fmpq(hx.numerator, hx.denominator)), arb(fmpq(mv.numerator, mv.denominator)), arb(fmpq(hv.numerator, hv.denominator)))
    a_ch = arb(fmpq(1, 500))
    Tb = cert.filled_boxes(rho[0], nbox)
    p1m = p2m = 0.0; umax = 0.0; umin = 1e300
    thA, tcA = arb(fmpq(th.numerator, th.denominator)), arb(fmpq(tc.numerator, tc.denominator))
    for tb in Tb:
        xi = box[0] + box[1] * (tcA + thA * tb); ch = xi.cosh()
        if not ch.real > 0: raise RuntimeError('cosh')
        p1 = 1 / (ch * box[1] * a_ch); p2 = -(p1 * p1) * (xi.sinh() / ch) * box[1]
        p1m = max(p1m, float(abs(p1).upper())); p2m = max(p2m, float(abs(p2).upper()))
        u = -1 + a_ch * xi.sinh(); umax = max(umax, float(abs(u).upper())); umin = min(umin, float(abs(u).lower()))
    rmin, nHb, Hrect = cert.analytic_checks((box[0] + box[1] * tcA, box[1] * thA, box[2] + box[3] * arb(fmpq(sc.numerator, sc.denominator)),
                                            box[3] * arb(fmpq(sh.numerator, sh.denominator))), rho, n=nbox, nH=nH)
    lo_r, hi_r, lo_i, hi_i = Hrect
    Hmod = max(abs(complex(lo_r, lo_i)), abs(complex(lo_r, hi_i)), abs(complex(hi_r, lo_i)), abs(complex(hi_r, hi_i)))
    Rmax = Hmod / 2 + 1.175
    QR = BQ['R']['']
    if not rmin - QR > 0: raise RuntimeError('Re R not bounded below: %g - %g' % (rmin, QR))
    Rlo = rmin - QR; Rup = Rmax + QR
    Maj = majorant.Maj
    Rs = Maj(Rmax, rmin); um = Maj(umax, umin)
    flo = 1 - 1 / rmin ** 2; fup = 1 + 1 / rmin ** 2; glo = 1 - 1 / umin ** 2; gup = 1 + 1 / umin ** 2
    f = Maj(fup, flo); g = Maj(gup, glo); fp = 2 / (Rs * Rs * Rs); fpp = 6 / (Rs * Rs * Rs * Rs)
    gp = 2 / (um * um * um); gpp = 6 / (um * um * um * um)
    Rv = f / 2; Ru = f / g; Rvv = fp * Rv / 2; Ruv = fp * Ru / 2; Ruu = fp * Ru / g + f * gp / (g * g)
    Wv = fp * Rv / (2 * f); Wu = (fp * Ru / f + gp / g) / 2
    Wvv = (fpp * Rv * Rv + fp * Rvv) / (2 * f) + (fp * Rv) * (fp * Rv) / (2 * f * f)
    Wuv = (fpp * Ru * Rv + fp * Ruv) / (2 * f) + (fp * Ru) * (fp * Rv) / (2 * f * f)
    Wuu = ((fpp * Ru * Ru + fp * Ruu) / f + (fp * Ru / f) * (fp * Ru / f) + (gpp / g + (gp / g) * (gp / g))) / 2
    O2s = f / (2 * g)
    seedR = {'': Maj(Rmax, rmin), 'u': Ru, 'v': Rv, 'uu': Ruu, 'uv': Ruv, 'vv': Rvv}
    seedW = {'u': Wu, 'v': Wv, 'uu': Wuu, 'uv': Wuv, 'vv': Wvv}
    it = 1 / float(th); iv = 1 / (float(hv) * float(sh))
    P1, P2 = p1m * it, p2m * it
    J = {}
    for F in FN:
        b = BQ[F]
        q = {'': Maj(b['']), 'u': Maj(P1 * b['t']), 'v': Maj(iv * b['s']), 'x': Maj(b['x']),
             'uu': Maj(P1 * P1 * b['tt'] + P2 * b['t']), 'uv': Maj(P1 * iv * b['ts']), 'vv': Maj(iv * iv * b['ss']),
             'ux': Maj(P1 * b['tx']), 'vx': Maj(iv * b['sx']), 'xx': Maj(b['xx'])}
        if F == 'R':
            for d in seedR: q[d] = q[d] + seedR[d] if d else Maj(Rup, Rlo)
        if F == 'W':
            for d in seedW: q[d] = q[d] + seedW[d]
        J[F] = q
    xm = 0.5 * (rho[2] + 1 / rho[2])
    Sb = ((1 + xm) * BQ['m'][''] + (1 + xm) * BQ['n']['']) / 3
    ES = Maj(math.exp(Sb), math.exp(-Sb))
    O2 = O2s * Maj(math.exp(2 * BQ['W']['']), math.exp(-2 * BQ['W']['']))
    fm = regular_components(Maj(xm), J, ES, O2, one=Maj(1.0, 1.0))
    M = max(fm[ab].up for ab in fm) * Rup ** 4 / math.sqrt(72) * (1 + 1e-12)
    # ---- end of the verbatim block ----
    return M, dict(ReRs_min=rmin, maxQR=QR, H_balls=nHb, Rmax=Rup, H_rect=[lo_r, hi_r, lo_i, hi_i], nH=nH,
                   nbox=nbox, t_cover=len(Tb), s_cover=len(cert.filled_boxes(rho[1], nbox)))


# ----------------------------------------------------------------------------------------------- N from the tail
def tails(M, rho, N, K, th, sh):
    """E_alpha/(t_h^a1 sigma_h^a2) for |alpha| <= K (eq:appc-ealpha, cert3's formula)"""
    S_all = [[cert.Ssum(rho[d], l, 0) for l in range(K + 1)] for d in range(3)]
    S_gt = [[cert.Ssum(rho[d], l, N[d] + 1) for l in range(K + 1)] for d in range(3)]
    out = {}
    for al in [(a1, a2, a3) for a1 in range(K + 1) for a2 in range(K + 1) for a3 in range(K + 1) if a1 + a2 + a3 <= K]:
        Ea = 16 * M * sum(S_gt[d][al[d]] * np.prod([S_all[e][al[e]] for e in range(3) if e != d]) for d in range(3))
        out[al] = Ea / (th ** al[0] * sh ** al[1]) * (1 + 1e-12)
    return out


def choose_N(M, rho, tol3, th, sh, K=3, nmax=1600):
    """B-SOLV's nchoose2: the least N_d per direction with the other two at 2000 such that every tail of order <= K is
    below tol/3, then checked jointly (and raised by 2 in the worst direction until it holds)"""
    def worst(N):
        return max(tails(M, rho, N, K, th, sh).values())
    def mind(d):
        for n in range(10, nmax, 2):
            NN = [2000, 2000, 2000]; NN[d] = n
            if worst(NN) < tol3 / 3:
                return n
        raise RuntimeError('no N below %d in direction %d' % (nmax, d))
    N = [mind(d) for d in range(3)]
    while worst(N) > tol3:
        d = max(range(3), key=lambda d: worst([N[e] + (2 if e == d else 0) for e in range(3)]) * -1)
        N[d] += 2
    return N, worst(N)


# ----------------------------------------------------------------------------------------------- the node pass
CHUNK_GLOB = 'c_[0-9][0-9][0-9][0-9]_[0-9][0-9][0-9][0-9].npz'   # a finished chunk; a job killed mid-write leaves part_*.npz


def node_pass(bl, L, i, j, box, N, prec, odir, chunk=2, lmax=None, verbose=True):
    """values of g_ab at the Lobatto nodes of 𝔅, transformed in (sigma, x) per t-node, stored in chunk files"""
    flint.ctx.prec = prec
    t0 = time.time()
    mx, hx = L['xi'][i]; mv, hv = L['v'][j]
    tc, th, sc, sh = box
    mx_a, hx_a, mv_a, hv_a = (qa(q) for q in (mx, hx, mv, hv))
    tc_a, th_a, sc_a, sh_a = (qa(q) for q in box)
    a_ch = arb(fmpq(1, 500)); one = arb(1)
    n1, n2, n3 = bl['R']['shape']; p = bl['R']['p']
    N1, N2, N3 = N[0] + 1, N[1] + 1, N[2] + 1
    P1, P2, P3 = cert.lobatto(N[0]), cert.lobatto(N[1]), cert.lobatto(N[2])
    tn = [tc_a + th_a * q for q in P1]; sn = [sc_a + sh_a * q for q in P2]
    Ct = cheb_rows(tn, n1); Cs = cheb_rows(sn, n2); Cx = cheb_rows(P3, n3)
    B2 = [arb_mat(Cs[d]) for d in range(3)]                                  # N2 x n2
    sc10 = arb(10) ** (-p)
    B3t = [arb_mat(Cx[d]).transpose() * sc10 for d in range(3)]              # n3 x N3, with the quantum
    del Cs, Cx
    D2, D3t = dct_mat(N[1]), dct_mat(N[2]).transpose()
    os.makedirs(odir, exist_ok=True)
    for f in glob.glob(os.path.join(odir, 'part_*.npz')):                    # left by a job killed mid-write
        os.remove(f)
    done = 0
    for l1a in range(0, N1, chunk):
        l1b = min(N1, l1a + chunk)
        fn = os.path.join(odir, 'c_%04d_%04d.npz' % (l1a, l1b))
        if os.path.exists(fn):
            continue
        if lmax is not None and done >= lmax:
            break
        tq = time.time()
        Vt = arb_mat([Ct[d][l] for l in range(l1a, l1b) for d in range(3)])  # (3c) x n1: T_a, T_a', T_a'' at t_l
        T1 = {F: (Vt * bl[F]['Z']).entries() for F in FN}
        mids = np.empty((len(COMPS), l1b - l1a, N2 * N3)); rads = np.zeros((len(COMPS), l1b - l1a))
        for q, l1 in enumerate(range(l1a, l1b)):
            vals = {}
            for F in FN:
                Sd = [arb_mat(n2, n3, T1[F][(3 * q + d) * n2 * n3:(3 * q + d + 1) * n2 * n3]) for d in range(3)]
                SS = {pr: B2[pr[1]] * Sd[pr[0]] for pr in PAIRS}
                vals[F] = {nm: (SS[(a[0], a[1])] * B3t[a[2]]).entries() for nm, a in DER.items()}
                del Sd, SS
            xi = mx_a + hx_a * tn[l1]; u = -1 + a_ch * xi.sinh(); ch = xi.cosh()
            p1 = 1 / (ch * hx_a * a_ch); p2 = -(p1 * p1) * (xi.sinh() / ch) * hx_a
            g = {ab: [None] * (N2 * N3) for ab in COMPS}
            for l2 in range(N2):
                v = mv_a + hv_a * sn[l2]
                seedJ = cert.seed_jets(u, v)
                vq = v - one / 2
                for l3 in range(N3):
                    idx = l2 * N3 + l3
                    Gd = {F: {nm: vals[F][nm][idx] for nm in DER} for F in FN}
                    J = cert.node_jets(Gd, (p1, p2, 1 / hv_a), seedJ, vq, P3[l3], 1)
                    f = cert.residual_at(J, P3[l3], one)
                    for ab in COMPS:
                        g[ab][idx] = f[ab]
            del vals
            for k, ab in enumerate(COMPS):
                e = (D2 * arb_mat(N2, N3, g[ab]) * D3t).entries()
                m = np.array([float(x.mid()) for x in e])
                r = max(float(x.rad()) for x in e)
                mids[k, q] = m; rads[k, q] = math.nextafter(r, math.inf)
            del g
        del T1
        tmp = os.path.join(odir, 'part_%04d_%04d.npz' % (l1a, l1b))     # not matched by CHUNK_GLOB
        np.savez(tmp, mid=mids, rad=rads, l1=np.array([l1a, l1b]))
        os.replace(tmp, fn)
        done += l1b - l1a
        if verbose:
            print('  t-nodes %d..%d of %d: %.0f s (%s)' % (l1a, l1b - 1, N1, time.time() - tq, s5guard.usage()), flush=True)
    present = sorted(glob.glob(os.path.join(odir, CHUNK_GLOB)))
    covered = sum(int(os.path.basename(f)[7:11]) - int(os.path.basename(f)[2:6]) for f in present)
    return covered == N1, time.time() - t0


# ----------------------------------------------------------------------------------------------- the transform in t
def reduce_own(N, odir, K=4):
    """|c^(ab)| upper bounds and sum |c^(ab, alpha)| <= sum |c| T^(a1)(1) T^(a2)(1) T^(a3)(1) (lem:tl5-rounding)"""
    N1, N2, N3 = N[0] + 1, N[1] + 1, N[2] + 1
    files = sorted(glob.glob(os.path.join(odir, CHUNK_GLOB)))
    spans = []
    for f in files:
        b = os.path.basename(f); spans.append((int(b[2:6]), int(b[7:11]), f))
    cover = np.zeros(N1, dtype=int)
    for a, b, _ in spans:
        cover[a:b] += 1
    if not (cover == 1).all():
        raise s5case.Refused('t-nodes not covered exactly once: missing %s, repeated %s' % (
            list(np.where(cover == 0)[0][:10]), list(np.where(cover > 1)[0][:10])))
    flint.ctx.prec = 192
    D1a = dct_mat(N[0])
    D1 = np.array([[float(D1a[k, l].mid()) for l in range(N1)] for k in range(N1)])
    D1abs = np.abs(D1) * (1 + 2.0 ** -50)
    gam = 2 * (N1 + 4) * 2.0 ** -52
    W = [[np.array([float(cert.Tl1(n, l)) for n in range(N[d] + 1)]) for l in range(K + 1)] for d in range(3)]
    Wm = [np.array(W[d]) for d in range(3)]                                   # (K+1) x N_d
    main = {}; radp = {}
    for k, ab in enumerate(COMPS):
        MID = np.empty((N1, N2 * N3)); R = np.empty(N1)
        for a, b, f in spans:
            z = np.load(f)
            MID[a:b] = z['mid'][k]; R[a:b] = z['rad'][k]
        C = D1 @ MID
        E = gam * (D1abs @ np.abs(MID)) + (D1abs @ R)[:, None]
        del MID
        Cup = ((np.abs(C) + E) * (1 + 2.0 ** -50)).reshape(N1, N2, N3)
        E = E.reshape(N1, N2, N3)
        del C
        out = []
        for X in (Cup, E):
            X3 = np.tensordot(X, Wm[2], axes=([2], [1]))                  # N1 x N2 x (K+1)   [k1, k2, a3]
            X2 = np.tensordot(X3, Wm[1], axes=([1], [1]))                 # N1 x (K+1) x (K+1) [k1, a3, a2]
            X1 = np.tensordot(X2, Wm[0], axes=([0], [1]))                 # (K+1)^3            [a3, a2, a1]
            out.append(X1 * (1 + 1e-12))
        main[ab] = out[0]; radp[ab] = out[1]
        del Cup, E
    return main, radp


# ----------------------------------------------------------------------------------------------- jobs
def element_setup(rundir, i, j):
    cfg, case = open_run(rundir)
    L = s5layout.layout(); s5layout.check_against_bsolv()
    if (i, j) not in s5layout.elements():
        raise s5case.Refused('element (%d,%d) is not an element of the layout of row %s' % (i + 1, j + 1, s5layout.ROW))
    box = s5layout.box_B(i, j)
    return cfg, case, L, box


def cmd_scan(rundir, i, j, rhos, tol3, prec=192):
    s5guard.start()
    cfg, case, L, box = element_setup(rundir, i, j)
    bl = load_element(case, i, j)
    t0 = time.time()
    cache = os.path.join(rundir, 'scan_%d%d.partial.json' % (i + 1, j + 1))
    BQ, RQ = majorant_sums(bl, L, i, j, box, rhos, prec=prec, cache=cache)
    t1 = time.time()
    th, sh = fdown(box[1]), fdown(box[3])
    res = []
    for r in rhos:
        try:
            M, info = majorant_from_BQ(BQ[r], L, i, j, box, r)
            N, w = choose_N(M, r, tol3, th, sh)
            nodes = (N[0] + 1) * (N[1] + 1) * (N[2] + 1)
            res.append(dict(rho=list(r), M=M, info=info, N=N, worst_tail3=w, nodes=nodes,
                            BQ=BQ[r], radius_share={F: max(RQ[r][F][nm] / max(BQ[r][F][nm], 1e-300) for nm in DER) for F in FN}))
            print('rho %s: M = %.3e, r_s = %.3f, q_R = %.3e; N = %s (%.2fM nodes), worst tail_3 %.2e' % (
                r, M, info['ReRs_min'], info['maxQR'], N, nodes / 1e6, w), flush=True)
        except Exception as ex:
            res.append(dict(rho=list(r), failed='%s: %s' % (type(ex).__name__, ex), BQ=BQ[r],
                            radius_share={F: max(RQ[r][F][nm] / max(BQ[r][F][nm], 1e-300) for nm in DER) for F in FN}))
            print('rho %s failed: %s (q_R %.3e, s_S %.3e, q_W %.3e)' % (r, res[-1]['failed'], BQ[r]['R'][''], BQ[r]['s'][''],
                                                                     BQ[r]['W']['']), flush=True)
    keys = [(i + 1, j + 1, F) for F in FN]
    out = dict(kind='scan', element=[i + 1, j + 1], binding=case.binding(keys), box=[str(q) for q in box], tol3=tol3,
               prec=prec, results=res, secs=dict(sums=t1 - t0, total=time.time() - t0), resources=s5guard.usage(),
               code=code_md5s())
    fn = os.path.join(rundir, 'scan_%d%d.json' % (i + 1, j + 1))
    json.dump(out, open(fn + '.tmp', 'w'), indent=1); os.replace(fn + '.tmp', fn)
    if os.path.exists(cache):
        os.remove(cache)
    return out


def from_scan(rundir, case, i, j, box, rho, prec, tol3):
    """the majorant sums of this element's scan (s5own.py scan) when RUNDIR holds one bound to this case: rho 'best' is
    the scanned rho with the fewest nodes at this tol3; the sums are reused and M is recomputed from them"""
    sfile = os.path.join(rundir, 'scan_%d%d.json' % (i + 1, j + 1))
    if not os.path.exists(sfile):
        if rho == 'best':
            raise s5case.Refused('rho "best" needs scan_%d%d.json (s5own.py scan) in the run directory' % (i + 1, j + 1))
        return tuple(rho), None, None
    sc = json.load(open(sfile))
    s5case.check_binding(sc, case)
    if sc.get('kind') != 'scan' or sc['element'] != [i + 1, j + 1] or sc['box'] != [str(q) for q in box] or sc['prec'] != prec:
        raise s5case.Refused('scan_%d%d.json was formed for another element, box or precision' % (i + 1, j + 1))
    good = [r for r in sc['results'] if 'failed' not in r]
    if rho == 'best':
        if sc['tol3'] != tol3 or not good:
            raise s5case.Refused('rho "best": the scan was at tol3 %g (not %g) or found no rho' % (sc['tol3'], tol3))
        r = min(good, key=lambda r: r['nodes'])
        return tuple(r['rho']), r, md5(sfile)
    for r in good:
        if tuple(r['rho']) == tuple(rho):
            return tuple(rho), r, md5(sfile)
    return tuple(rho), None, None


def cmd_run(rundir, i, j, rho, N=None, tol3=1e-28, prec=192, K=4, chunk=2, lmax=None):
    s5guard.start()
    tstart = time.time()
    cfg, case, L, box = element_setup(rundir, i, j)
    keys = [(i + 1, j + 1, F) for F in FN]
    edir = os.path.join(rundir, 'own_%d%d' % (i + 1, j + 1))
    os.makedirs(edir, exist_ok=True)
    rho, sr, smd5 = from_scan(rundir, case, i, j, box, rho, prec, tol3)
    bl = load_element(case, i, j)
    th, sh = fdown(box[1]), fdown(box[3])
    mfile = os.path.join(edir, 'majorant.json')
    if os.path.exists(mfile):
        mj = json.load(open(mfile))
        s5case.check_binding(mj, case)
        if mj['rho'] != list(rho) or mj['box'] != [str(q) for q in box]:
            raise s5case.Refused('majorant.json was formed for another rho or box; remove it to recompute')
        M, minfo = mj['M'], mj['info']
    elif sr is not None:
        tq = time.time()
        M, minfo = majorant_from_BQ(sr['BQ'], L, i, j, box, tuple(rho))
        if abs(M / sr['M'] - 1) > 1e-12:
            raise s5case.Refused('the scan\'s M (%.6e) is not reproduced from its sums (%.6e)' % (sr['M'], M))
        mj = dict(binding=case.binding(keys), rho=list(rho), box=[str(q) for q in box], M=M, info=minfo,
                  BQ=sr['BQ'], radius_share=sr['radius_share'], from_scan=smd5, secs=time.time() - tq)
        json.dump(mj, open(mfile + '.tmp', 'w'), indent=1); os.replace(mfile + '.tmp', mfile)
    else:
        tq = time.time()
        cache = os.path.join(edir, 'majorant.partial.json')
        BQ, RQ = majorant_sums(bl, L, i, j, box, [tuple(rho)], prec=prec, cache=cache)
        M, minfo = majorant_from_BQ(BQ[tuple(rho)], L, i, j, box, tuple(rho))
        mj = dict(binding=case.binding(keys), rho=list(rho), box=[str(q) for q in box], M=M, info=minfo,
                  BQ=BQ[tuple(rho)], RQ=RQ[tuple(rho)], secs=time.time() - tq)
        json.dump(mj, open(mfile + '.tmp', 'w'), indent=1); os.replace(mfile + '.tmp', mfile)
        os.remove(cache)
    print('element (%d,%d): M = %.3e at rho = %s (r_s = %.3f, q_R = %.3e)' % (i + 1, j + 1, M, rho, minfo['ReRs_min'], minfo['maxQR']), flush=True)
    if N is None:
        N, w = choose_N(M, tuple(rho), tol3, th, sh)
    N = list(N)
    conf = dict(binding=case.binding(keys), element=[i + 1, j + 1], box=[str(q) for q in box], rho=list(rho), N=N,
                prec=prec, K=K, chunk=chunk, M=M, tol3=tol3)
    cfile = os.path.join(edir, 'config.json')
    if os.path.exists(cfile):
        old = json.load(open(cfile))
        for kk in ('binding', 'element', 'box', 'rho', 'N', 'prec', 'chunk'):
            if old[kk] != conf[kk]:
                raise s5case.Refused('resume refused: %s differs from the interrupted run (%s vs %s)' % (kk, old[kk], conf[kk]))
    else:
        json.dump(conf, open(cfile, 'w'), indent=1)
    complete, secs = node_pass(bl, L, i, j, box, N, prec, os.path.join(edir, 'chunks'), chunk=chunk, lmax=lmax)
    del bl
    if not complete:
        print('element (%d,%d): stopped with t-nodes still to do (resume with the same command)' % (i + 1, j + 1), flush=True)
        return None
    return finish(rundir, i, j, case=case, tstart=tstart)


def finish(rundir, i, j, case=None, tstart=None):
    if case is None:
        cfg, case = open_run(rundir)
    edir = os.path.join(rundir, 'own_%d%d' % (i + 1, j + 1))
    conf = json.load(open(os.path.join(edir, 'config.json')))
    mj = json.load(open(os.path.join(edir, 'majorant.json')))
    s5case.check_binding(conf, case); s5case.check_binding(mj, case)
    N, rho, K, M = conf['N'], tuple(conf['rho']), conf['K'], conf['M']
    box = tuple(Fr(q) for q in conf['box'])
    if box != s5layout.box_B(i, j) or conf['element'] != [i + 1, j + 1]:
        raise s5case.Refused('config of element (%d,%d) names another element or box' % (i + 1, j + 1))
    t0 = time.time()
    main, radp = reduce_own(N, os.path.join(edir, 'chunks'), K)
    th, sh = fdown(box[1]), fdown(box[3])
    tl = tails(M, rho, N, K, th, sh)
    bounds = {}
    for ab in COMPS:
        bounds[ab] = {}
        for al, tv in tl.items():
            s = (th ** al[0] * sh ** al[1])
            bounds[ab][''.join(map(str, al))] = dict(main=float(main[ab][al[2], al[1], al[0]]) / s * (1 + 1e-12), tail=tv,
                                                    radius_part=float(radp[ab][al[2], al[1], al[0]]) / s * (1 + 1e-12))
    by_order = {}
    for k in range(K + 1):
        by_order[k] = dict(bound=max(v['main'] + v['tail'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k),
                           main=max(v['main'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k),
                           tail=max(v['tail'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k),
                           radius_part=max(v['radius_part'] for ab in COMPS for kk, v in bounds[ab].items() if sum(map(int, kk)) == k))
    L = s5layout.layout()
    out = dict(kind='own', element=[i + 1, j + 1], binding=conf['binding'],
               box=dict(tc=str(box[0]), th=str(box[1]), sc=str(box[2]), sh=str(box[3]),
                        t=[str(box[0] - box[1]), str(box[0] + box[1])], sigma=[str(box[2] - box[3]), str(box[2] + box[3])]),
               element_box=dict(xi=[str(L['xi'][i][0] - L['xi'][i][1]), str(L['xi'][i][0] + L['xi'][i][1])],
                                v=[str(L['v'][j][0] - L['v'][j][1]), str(L['v'][j][0] + L['v'][j][1])]),
               rho=list(rho), N=N, nodes=(N[0] + 1) * (N[1] + 1) * (N[2] + 1), prec=conf['prec'], K=K, M=M,
               analytic=dict(r_s=mj['info']['ReRs_min'], q_R=mj['info']['maxQR'], H_rect=mj['info']['H_rect'],
                             H_balls=mj['info']['H_balls'], nH=mj['info']['nH'], nbox=mj['info']['nbox'],
                             t_cover=mj['info']['t_cover'], s_cover=mj['info']['s_cover'], Rmax=mj['info']['Rmax']),
               bounds=bounds, by_order=by_order, reduce_secs=time.time() - t0,
               total_secs=(time.time() - tstart) if tstart else None, resources=s5guard.usage(), code=code_md5s())
    fn = os.path.join(rundir, 'own_%d%d.json' % (i + 1, j + 1))
    json.dump(out, open(fn + '.tmp', 'w'), indent=1); os.replace(fn + '.tmp', fn)
    for k in range(K + 1):
        b = by_order[k]
        print('  |alpha| = %d: own bound %.3e (interpolant %.3e, tail %.3e, radius share %.1e)' % (k, b['bound'], b['main'], b['tail'], b['radius_part']), flush=True)
    return out


def parse_rho(s):
    return tuple(float(q) for q in s.split(','))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['scan', 'run', 'reduce'])
    ap.add_argument('rundir'); ap.add_argument('i', type=int); ap.add_argument('j', type=int)
    ap.add_argument('rhos', nargs='*')
    ap.add_argument('--rho'); ap.add_argument('--N'); ap.add_argument('--tol3', type=float, default=1e-28)
    ap.add_argument('--prec', type=int, default=192); ap.add_argument('--K', type=int, default=4)
    ap.add_argument('--chunk', type=int, default=2); ap.add_argument('--lmax', type=int)
    a = ap.parse_args()
    i, j = a.i - 1, a.j - 1
    try:
        if a.cmd == 'scan':
            cmd_scan(a.rundir, i, j, [parse_rho(r) for r in a.rhos], a.tol3, a.prec)
        elif a.cmd == 'run':
            cmd_run(a.rundir, i, j, 'best' if a.rho == 'best' else parse_rho(a.rho), N=[int(q) for q in a.N.split(',')] if a.N else None, tol3=a.tol3,
                    prec=a.prec, K=a.K, chunk=a.chunk, lmax=a.lmax)
        else:
            finish(a.rundir, i, j)
    except s5case.Refused as ex:
        print('REFUSED:', ex, flush=True)
        sys.exit(2)
