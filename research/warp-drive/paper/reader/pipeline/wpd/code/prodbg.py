"""PHI-G: production's approximant g-hat (proofs/P-APPC2.md, md5 443c510e) as the background of the G^Phi code
(phic.py, md5 22124672, copied unchanged into code/ with its engine code/eng/).

What g-hat is (eq:appc-fields, eq:appc-seedform, def:appc-pou; NOTES.md, task 1):
    R = R_s + (v - 1/2)^4 sum_(i'j') chi_i' psi_j' G^R_i'j',  W = W_s + (v - 1/2)^4 sum chi psi G^W,
    F = (v - 1/2)^4 sum chi psi G^F  (F = m, n, s),
    G^F_i'j'(t', sigma', x) = sum z_abk 10^-p T_a(t') T_b(sigma') T_k(x)  in the chart of element (i', j'):
    t' = (xi - m_i')/h_i', sigma' = (v - m'_j')/h'_j', xi = arsinh((u + 1)/a), a = 1/500, all of m, h exact rationals.
On a cell of element (i, j) this module encloses, with sum chi psi = 1,
    P^F = G^F_ij + sum_((i',j') != (i,j)) chi_i' psi_j' (G^F_i'j' - G^F_ij)          (prop:appc-overlap's form)
and F = seed + (v - 1/2)^4 P^F, as jets in (u, v, x) whose coefficients are order-K Taylor models over the cell
(the engine's TMK), cells being boxes in the ELEMENT's chart (t, sigma, x) with endpoints on the 2^-24 grid.

Why an adapter (phic's interface cannot express g-hat): every field reaches phic through
cells3.cell_jets_tmk_shared(bg, cells, N), which reads ONE Chebyshev tensor per field in ONE global float chart
(cells.CHART) through bg.dcoef(k, a) and differentiates it with chebder_ball.  g-hat is not of that form: R_s, W_s are
transcendental, chi_i psi_j are not polynomials, the elements' charts are exact rationals (not binary64 constants), and
on the strips two element polynomials in two different charts are blended.  So this module supplies its own
cell_jets (rigorous, below) and installs a dispatcher in place of cells3.cell_jets_tmk_shared, in memory, in this
process only: for a ProdBackground it calls bg.cell_jets, for anything else the original.  phic.py and eng/ are not
modified.  Everything else phic does with a background goes through that function (gphi_cells, p_tables,
p_tables_x, _gram_check); the element chart enters phic only as the floats chart_h, chart_hv of n_sup, which are
passed rounded DOWN from the exact h_i, h'_j (1/h is what n_sup uses).  See CHANGES below for what phic itself would
need.

Rigour of each piece:
 - the integers: z exact; z 10^-p -> Ball(mid = z / 10**p, rad = 2^-52 |mid| (1 + 2^-50)) (CPython's int / int is
   correctly rounded; the radius covers a full ulp, so faithful rounding suffices);
 - rationals m, h, 1/h, c - d, 1/(2d), a: Ball(float(q), exact |q - float(q)| rounded up);
 - the polynomials: the engine's arb re-expansion of each Chebyshev mode to the cell (cells.remat, 300-bit arb, tails
   into the radius) and cells3's outward-rounded contractions; for a neighbour's polynomial the cell is mapped into
   that element's chart exactly (t' = alpha + beta t with rational alpha, beta) and re-expanded in arb from the exact
   rational centre and half-width (remat_q);
 - the chain rule: bjet.compose_chart with the jets of t(u) = (arsinh((u+1)/a) - m_i)/h_i and sigma(v), formed in jet
   arithmetic with Ball constants;
 - the seed: R_s by a Taylor-model Newton step with a mean-value enclosure (seed_tmk); its jet from the ODEs
   d_u R = -f(R)/g(u), d_v R = f(R)/2 order by order (each order-n coefficient from the order-(n-1) coefficients of
   the right-hand sides, which jet arithmetic forms exactly from the orders below n); W_s = (1/2) log(f(R)/(2 g(u)));
 - the partition: Phi(s) by the closed form 1/(1 + e^g), g = (1 - 2s)/(s(1 - s)), in TMK jet arithmetic where the
   cell's s-range lies in [1/100, 99/100]; elsewhere by constant Ball coefficients over the cell: Phi^(k)/k! enclosed
   by arb series on NPT = 9800 equal pieces of [1/100, 99/100], by the Cauchy bound of lem:appc-pou's proof on
   (0, 1/100] (and its mirror image), by 0 for s <= 0 and by monotonicity for Phi itself.

CHANGES phic itself would need (not made):
 C1. cells3.cell_jets_tmk_shared assumes one global tensor and chart: it needs a background hook (bg.cell_jets)
     or the dispatcher of this module.
 C2. gphi_element / element_cells / element_grid / xi_to_t / v_to_s / LAY / VUSE / HV build cells in the GLOBAL
     chart from decimal floats; the element's own chart needs exact rationals and cells in (t_el, sigma_el)
     (elem_cells here).
 C3. n_sup takes h, hv as floats and xi_derivs_ball's a is fl(1/500) bound at import; the exact h, a enter only
     through phic's (1 + 64U) factor, which phic does not argue.  The error is 0.1875 U relative for a (exact) and
     |h - fl(h)| <= U h/2 is covered by passing fl_down(h); phic's own float operations in n_sup (mu ** e, (1/hv) **
     k, the sums) are phic's item.
"""
import sys, os, math, time, hashlib, itertools, json
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, 'code')
for _p in (CODE, os.path.join(CODE, 'eng')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import phic as PH                     # noqa: E402  (phic inserts code/eng itself)
import tmk as TK                      # noqa: E402
import ball as BL                     # noqa: E402
from ball import Ball, U as UR, ETA   # noqa: E402
import bjet as BJ                     # noqa: E402
from bjet import BJet                 # noqa: E402
import cells as CL                    # noqa: E402
import cells3 as C3                   # noqa: E402
from flint import arb, arb_series, ctx   # noqa: E402

assert PH.C3 is C3 and PH.CL is CL
FIELDS = ('R', 'm', 'n', 'W', 's')
G24 = 2.0 ** -24
MUTANT = os.environ.get('PRODBG_MUTANT', '')       # negative controls only: 'noblend' drops delta-F
A_Q = Fr(1, 500)

# ----------------------------------------------------------------------------------------------- exact numbers
def qball(q):
    """a Ball containing the rational q: mid = float(q) (correctly rounded), rad >= |q - mid| exactly"""
    q = Fr(q)
    m = float(q)
    e = abs(Fr(m) - q)
    r = 0.0 if e == 0 else math.nextafter(float(e), math.inf)
    return Ball(np.array(m), np.array(r))


def fl_down(q):
    """the largest binary64 number <= q"""
    q = Fr(q); m = float(q)
    return m if Fr(m) <= q else math.nextafter(m, -math.inf)


def fl_up(q):
    q = Fr(q); m = float(q)
    return m if Fr(m) >= q else math.nextafter(m, math.inf)


def arb_q(q):
    q = Fr(q)
    return arb(q.numerator) / q.denominator


def arb_lo(x):
    """a float <= every point of the arb ball x (float() of an exact arb is within one ulp; two steps down)"""
    return math.nextafter(math.nextafter(float(x.lower()), -math.inf), -math.inf)


def arb_hi(x):
    return math.nextafter(math.nextafter(float(x.upper()), math.inf), math.inf)


def arb_frac_lo(x):
    """a Fraction <= every point of x (exact: the lower end point's mantissa and exponent)"""
    m, e = x.lower().man_exp()
    m, e = int(m), int(e)
    return Fr(m * 2 ** e) if e >= 0 else Fr(m, 2 ** (-e))


def arb_frac_hi(x):
    m, e = x.upper().man_exp()
    m, e = int(m), int(e)
    return Fr(m * 2 ** e) if e >= 0 else Fr(m, 2 ** (-e))


XI_SPECIAL = {'xi0': 4500, 'xiA': 500, 'xiS': 50}     # xi = -arsinh(N): u = -1 - N/500


def xi_arb(e):
    """an arb enclosure of a xi-end: a Fraction, or one of 'xi0', 'xiA', 'xiS'"""
    if isinstance(e, str):
        return -(arb(XI_SPECIAL[e]).asinh())
    return arb_q(e)


def u_of_xi_arb(e):
    if isinstance(e, str):
        return arb(-1) - arb(XI_SPECIAL[e]) / 500
    return arb(-1) + xi_arb(e).sinh() / 500


# ----------------------------------------------------------------------------------------------- layouts (def:appc-layouts)
VLAY = dict(c=[Fr(2)], d=Fr(3, 80), box=[(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))])
LAYOUTS = {
    '1A': dict(seed=1, c=[Fr(-801, 100)], d=Fr(11, 200), top='xiA',
               box=[(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))]),
    '2A': dict(seed=2, c=[Fr(-801, 100)], d=Fr(11, 200), top='xiA',
               box=[(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))]),
    '2S': dict(seed=2, c=[Fr(-343, 50)], d=Fr(14, 125), top='xiS',
               box=[(Fr(-1821, 200), Fr(-827, 125)), (Fr(-1421, 200), Fr(-4473, 1000))]),
    '1S': dict(seed=1, c=[Fr(-761, 100), Fr(-611, 100)], d=Fr(3, 40), top='xiS',
               box=[(Fr(-1821, 200), Fr(-7447, 1000)), (Fr(-7777, 1000), Fr(-5943, 1000)), (Fr(-6273, 1000), Fr(-4517, 1000))]),
}


def use_xi(lay, i):
    """the xi-ends of U_ij (1-based i): Fractions, or 'xi0' / the region's top"""
    L = LAYOUTS[lay]; c = L['c']; d = L['d']; n = len(c) + 1
    lo = 'xi0' if i == 1 else c[i - 2] - d
    hi = L['top'] if i == n else c[i - 1] + d
    return lo, hi


def use_v(j):
    c = VLAY['c']; d = VLAY['d']; n = len(c) + 1
    lo = Fr(1, 2) if j == 1 else c[j - 2] - d
    hi = Fr(7, 2) if j == n else c[j - 1] + d
    return lo, hi


# ----------------------------------------------------------------------------------------------- config and case.txt
def parse_cfg(fn):
    """rule's configuration (read_cfg's keys); returns dict with the canonical parameter string and its sha256"""
    C = dict(seed=2, nc=0, nr=0, pxi=0, pv=0, NRay=40, p=56, segs=[], el=[], zero_data=0, xi_e=None, v_e=None)
    raw = {}
    for line in open(fn):
        line = line.split('#')[0].split()
        if not line:
            continue
        k, a = line[0], line[1:]
        if k == 'seed': C['seed'] = int(a[0])
        elif k in ('xi_e', 'v_e'): raw[k] = a[0]; C[k] = Fr(a[0])
        elif k == 'ncol': C['nc'] = int(a[0])
        elif k == 'nrow': C['nr'] = int(a[0])
        elif k == 'pxi': C['pxi'] = int(a[0])
        elif k == 'pv': C['pv'] = int(a[0])
        elif k == 'NRay': C['NRay'] = int(a[0])
        elif k == 'p': C['p'] = int(a[0])
        elif k == 'segment': C['segs'].append(tuple(int(x) for x in a[:5]))
        elif k == 'elem':
            C['el'].append(dict(i=int(a[0]), j=int(a[1]), raw=a[2:6], box=[Fr(x) for x in a[2:6]], Nt=int(a[6]), Ns=int(a[7])))
        elif k == 'zero_data': C['zero_data'] = int(a[0])
        elif k in ('run_cols', 'run_rows', 'threads', 'batch', 'ckpt_minutes', 'out'):
            pass
        else:
            raise ValueError('unknown key ' + k)
    C['el'].sort(key=lambda e: (e['i'], e['j']))
    rr = lambda s: s if '/' in s else s + '/1'
    o = 'rule P-APPC2 B 320\nseed %d\nxi_e %s\nv_e %s\nncol %d\nnrow %d\npxi %d\npv %d\nNRay %d\np %d\n' % (
        C['seed'], rr(raw['xi_e']), rr(raw['v_e']), C['nc'], C['nr'], C['pxi'], C['pv'], C['NRay'], C['p'])
    for s in C['segs']:
        o += 'segment %d %d %d %d %d\n' % s
    for e in C['el']:
        o += 'elem %d %d %s %d %d\n' % (e['i'], e['j'], ' '.join(rr(x) for x in e['raw']), e['Nt'], e['Ns'])
    if C['zero_data']:
        o += 'zero_data %d\n' % C['zero_data']
    C['canon'] = o; C['digest'] = hashlib.sha256(o.encode()).hexdigest()
    return C


def parse_digests(fn):
    D = dict(blocks={}, spot={}, handoff={})
    for line in open(fn):
        w = line.split()
        if not w:
            continue
        if w[0] == 'case':
            D['case'] = w[2]
        elif w[0] == 'handoff':
            D['handoff'][int(w[1])] = w[3]
        elif w[0] == 'block':
            kv = dict(zip(w[4::2], w[5::2]))
            D['blocks'][(int(w[1]), int(w[2]), w[3])] = kv
        elif w[0] == 'spot':
            D['spot'][' '.join(w[1:-1])] = int(w[-1])
    return D


def parse_case(fn, digests=None, keep_ints=False, log=None, store=None):
    """case.txt -> {(i, j, F): dict(p, Nt, Ns, Me, mid (Nt+1, Ns+1, Me+1) float64[, z object array])}, streaming.
    Each block's bytes are hashed as read and, with digests, checked against its sha256, nonzero count, S1, S2, S0 and
    the four z's; the whole file against the case sha256.  With store (a directory), each block's quotients are saved
    there as blk_i_j_F.npy as soon as the block is read and not kept in memory (rec['mid'] None, rec['path'] the file):
    one block is resident at a time, and Case.C loads a block only when it is used."""
    out = {}
    hcase = hashlib.sha256()
    cur = None

    def finish(cur):
        if cur is None:
            return
        key = cur['key']; hb = cur['h'].hexdigest()
        rec = dict(p=cur['p'], Nt=cur['Nt'], Ns=cur['Ns'], Me=cur['Me'], mid=cur['mid'], sha=hb, nnz=cur['nnz'],
                   S1=cur['S1'], S2=cur['S2'], S0=cur['S0'], z4=cur['z4'], shape=cur['mid'].shape)
        if store is not None:
            rec['path'] = os.path.join(store, 'blk_%d_%d_%s.npy' % key)
            np.save(rec['path'], cur['mid'])
            rec['mid'] = None
        if keep_ints:
            rec['z'] = cur['z']
        if digests is not None:
            d = digests['blocks'][key]
            chk = dict(sha256=hb, nonzero=str(cur['nnz']), S1=str(cur['S1']), S2=str(cur['S2']), S0=str(cur['S0']),
                       z000=str(cur['z4'][0]), z100=str(cur['z4'][1]), z010=str(cur['z4'][2]), z001=str(cur['z4'][3]))
            bad = [k for k in chk if d.get(k) != chk[k]]
            if bad:
                raise ValueError('block %s: digests disagree in %s' % (key, bad))
        out[key] = rec
        if log:
            print('  block %d %d %s: Nt %d Ns %d Me %d nonzero %d sha %s' % (key + (cur['Nt'], cur['Ns'], cur['Me'], cur['nnz'], hb[:16])),
                  file=log, flush=True)

    with open(fn, 'rb') as f:
        for bl in f:
            hcase.update(bl)
            w = bl.split()
            if w[0] == b'block':
                finish(cur)
                i, j, F, p, Nt, Ns, Me = int(w[1]), int(w[2]), w[3].decode(), int(w[4]), int(w[5]), int(w[6]), int(w[7])
                cur = dict(key=(i, j, F), p=p, Nt=Nt, Ns=Ns, Me=Me, mid=np.zeros((Nt + 1, Ns + 1, Me + 1)), h=hashlib.sha256(),
                           nnz=0, S1=0, S2=0, S0=0, z4=[0, 0, 0, 0], ten=10 ** p,
                           z=(np.zeros((Nt + 1, Ns + 1, Me + 1), dtype=object) if keep_ints else None))
                cur['h'].update(bl)
                continue
            cur['h'].update(bl)
            a, b = int(w[0]), int(w[1])
            zs = [int(x) for x in w[2:]]
            ten = cur['ten']
            cur['mid'][a, b, :len(zs)] = [z / ten for z in zs]
            if keep_ints:
                cur['z'][a, b, :len(zs)] = zs
            for k, z in enumerate(zs):
                if z:
                    cur['nnz'] += 1; cur['S1'] += z
                    cur['S2'] += -z if (a + b + k) % 2 else z
                    if a % 2 == 0 and b % 2 == 0 and k % 2 == 0:
                        cur['S0'] += -z if ((a + b + k) // 2) % 2 else z
            if b == 0 and a <= 1:
                if a == 0:
                    cur['z4'][0] = zs[0] if zs else 0
                    cur['z4'][3] = zs[1] if len(zs) > 1 else 0
                else:
                    cur['z4'][1] = zs[0] if zs else 0
            if a == 0 and b == 1:
                cur['z4'][2] = zs[0] if zs else 0
    finish(cur)
    hc = hcase.hexdigest()
    if digests is not None and digests.get('case') != hc:
        raise ValueError('case sha256 %s disagrees with digests %s' % (hc, digests.get('case')))
    return out, hc


def coef_ball(mid):
    """Ball of the coefficients z 10^-p from their correctly rounded quotients (radius: one ulp, faithful rounding)"""
    return Ball(mid, np.abs(mid) * (2.0 ** -52) * (1.0 + 2.0 ** -50))


# ----------------------------------------------------------------------------------------------- the case
class Case:
    """the integers of a case with its layout: case = Case(case_txt, cfg, layout[, digests])"""

    def __init__(self, case_txt, cfg, layout, digests=None, log=None, npz=None, keep_ints=False, store=None):
        self.cfg = parse_cfg(cfg) if isinstance(cfg, str) else cfg
        self.lay = layout; L = LAYOUTS[layout]
        assert self.cfg['seed'] == L['seed'], 'seed of the config differs from the layout'
        self.digests = parse_digests(digests) if isinstance(digests, str) else digests
        if npz and os.path.exists(npz) and not keep_ints:
            Z = np.load(npz, allow_pickle=True)
            assert str(Z['case_sha']) == (self.digests['case'] if self.digests else str(Z['case_sha']))
            self.blocks = Z['blocks'].item(); self.case_sha = str(Z['case_sha'])
            for b_ in self.blocks.values():
                assert b_['mid'] is not None or os.path.exists(b_['path']), 'block store missing: %s' % b_.get('path')
                if 'shape' not in b_:
                    b_['shape'] = b_['mid'].shape
        else:
            if store is not None:
                os.makedirs(store, exist_ok=True)
            self.blocks, self.case_sha = parse_case(case_txt, self.digests, keep_ints=keep_ints, log=log, store=store)
            if npz:
                np.savez(npz, blocks=np.array(self.blocks, dtype=object), case_sha=self.case_sha)
        self.nxi = len(L['c']) + 1; self.nv = len(VLAY['c']) + 1
        self.el = {}
        for e in self.cfg['el']:
            i, j = e['i'], e['j']
            xlo, xhi, vlo, vhi = e['box']
            assert (xlo, xhi) == L['box'][i - 1] and (vlo, vhi) == VLAY['box'][j - 1], 'element (%d,%d): box differs from the layout' % (i, j)
            self.el[(i, j)] = dict(m=(xlo + xhi) / 2, h=(xhi - xlo) / 2, mv=(vlo + vhi) / 2, hv=(vhi - vlo) / 2, Nt=e['Nt'], Ns=e['Ns'])
        assert sorted(self.el) == [(i, j) for i in range(1, self.nxi + 1) for j in range(1, self.nv + 1)], 'elements missing'
        for (i, j, F), b in self.blocks.items():
            E = self.el[(i, j)]
            assert b['Nt'] == E['Nt'] and b['Ns'] == E['Ns'] and b['p'] == self.cfg['p']
            E['Me'] = b['Me']
        self._C = {}

    def C(self, i, j, F):
        """the Ball Chebyshev tensor of G^F_ij (built from the stored quotients on each call, not cached: at the
        production's sizes a cached Ball tensor costs 43 MB per field and element; set case.cache_C = True to cache)"""
        key = (i, j, F)
        if not getattr(self, 'cache_C', False):
            return coef_ball(self.mid(i, j, F))
        if key not in self._C:
            self._C[key] = coef_ball(self.mid(i, j, F))
        return self._C[key]

    def mid(self, i, j, F):
        """the quotients z 10^-p of block (i, j, F) (from memory, or loaded from the block store)"""
        b = self.blocks[(i, j, F)]
        if b['mid'] is not None:
            return b['mid']
        m = np.load(b['path'])
        assert m.shape == tuple(b['shape']), (m.shape, b['shape'])
        return m

    def bg(self, i, j):
        return ProdBackground(self, i, j)


# ----------------------------------------------------------------------------------------------- arb re-expansion at exact rationals
_RQ = {}
_RQX = {}
def remat_q(cq, rq, n, M):
    """cells.remat for the interval with exact rational centre cq and half-width rq (arb, 300 bits): balls B[i, m] with
    T_i(cq + rq tau) = sum_(m < M) B_im T_m(tau) + tail_i, |tail_i| <= the radius added to B_i0 (|tau| <= 1).  As
    cells.remat_c, a lower degree is served as the leading rows of the highest degree computed (row i does not depend
    on the degree)."""
    key = (cq, rq, n, M)
    if key in _RQ:
        return _RQ[key]
    kx = (cq, rq, M)
    if _RQX.get(kx, -1) > n:
        B = _RQ[(cq, rq, _RQX[kx], M)]
        _RQ[key] = Ball(B.mid[:n + 1].copy(), B.rad[:n + 1].copy())
        return _RQ[key]
    ctx.prec = 300
    c = arb_q(cq); r = arb_q(rq)
    c2 = 2 * c; r2 = 2 * r
    L = n + 1; Z = arb(0)
    prev = [Z] * (L + 1); prev[0] = arb(1)
    cur = [Z] * (L + 1); cur[0] = c; cur[1] = r
    rows = [prev[:], cur[:]]
    for i in range(1, n):
        tb = [Z] * (L + 1)
        tb[1] += cur[0]
        for m in range(1, i + 1):
            if cur[m] == 0:
                continue
            h = cur[m] / 2
            tb[m + 1] += h; tb[m - 1] += h
        nxt = [c2 * cur[m] + r2 * tb[m] - prev[m] for m in range(i + 2)] + [Z] * (L - i - 1)
        rows.append(nxt); prev, cur = cur, nxt
    mid = np.zeros((L, M)); rad = np.zeros((L, M))
    for i in range(L):
        row = rows[i]
        for m in range(min(M, L, i + 1)):
            mid[i, m], rad[i, m] = CL.a2ball(row[m])
        tail = arb(0)
        for m in range(M, i + 1):
            tail += abs(row[m])
        rad[i, 0] += float(tail.upper()) * (1 + 4 * UR) if M <= L else 0.0
    _RQ[key] = Ball(mid, rad); _RQX[kx] = max(n, _RQX.get(kx, -1))
    return _RQ[key]


def enclose_list_B(Cd, Bt, Bs, Bx, M, batch=16):
    """cells3.enclose_tmk_list's enclosure with the re-expansion matrices given per cell (Bt (nc, nt, M0), ...)"""
    Kk = TK.K
    idx = C3.monomial_index(Kk)
    nc = Bt.shape[0]
    T0, T1, T2 = CL._cheb2mono(M[0], Kk), CL._cheb2mono(M[1], Kk), CL._cheb2mono(M[2], Kk)
    mi, ni, li = np.meshgrid(np.arange(M[0]), np.arange(M[1]), np.arange(M[2]), indexing='ij')
    mask = (mi + ni + li) <= Kk
    c = np.zeros((len(idx), nc)); rad = np.zeros(nc)
    cnt = M[0] * M[1] * M[2]
    for b0 in range(0, nc, batch):
        sl = slice(b0, min(nc, b0 + batch))
        D = BL.einsum('ijk,cim->cmjk', Cd, Bt[sl])
        D = BL.einsum('cmjk,cjn->cmnk', D, Bs[sl])
        D = BL.einsum('cmnk,ckl->cmnl', D, Bx[sl])
        Dm, Dr = D.mid, D.rad
        DL = Dm * mask
        C3_ = np.einsum('cmnl,mi,nj,lk->cijk', DL, T0, T1, T2, optimize=True)
        A3 = np.einsum('cmnl,mi,nj,lk->c', np.abs(DL), np.abs(T0), np.abs(T1), np.abs(T2), optimize=True)
        for q, al in enumerate(idx):
            c[q, sl] = C3_[(slice(None),) + tuple(al)]
        hi = (np.abs(Dm) * (~mask)).sum(axis=(1, 2, 3)) + Dr.sum(axis=(1, 2, 3))
        tot = (np.abs(Dm) + Dr).sum(axis=(1, 2, 3))
        rad[sl] = hi * (1 + (cnt + 8) * UR) + (cnt + 8) * UR * (A3 + tot) + ETA
    return TK.TMK(c, rad)


# ----------------------------------------------------------------------------------------------- the partition of unity
PHIK = [1.0, 2.0, 9.853, 111.3, 2345.0, 8.527e4, 7.565e6]      # lem:appc-pou (a): sup |Phi^(k)| <= phi_k


def _phi_arb(s):
    """Phi at an arb s with 0 < s < 1"""
    g = (1 - 2 * s) / (s * (1 - s))
    return 1 / (1 + g.exp())


def _cauchy(k, s):
    """an upper float for sup |Phi^(k)|/k! on (0, s]: lem:appc-pou's Cauchy estimate on the disc |z - s'| <= s'/2,
    with s' in (0, s]: Re(1/z) >= 2/(3s'), Re(1/(1 - z)) <= 1/(1 - 3s'/2), so |Phi| <= e^(-2/(3s'))/(e^(-1/(1 - 3s'/2))
    - e^(-2/(3s'))) on the disc and |Phi^(k)(s')|/k! <= (2/s')^k times that; the bound increases in s' while
    k < 2/(3s') (the numerator) and the denominator decreases, so its value at s' = s bounds the whole of (0, s].
    s: a float or Fraction, taken exactly."""
    S = arb_q(Fr(s))
    assert 3 * Fr(s) * k < 2 and Fr(s) < Fr(1, 10)
    num = (2 / S) ** k * (-(arb(2) / (3 * S))).exp()
    den = (-(1 / (1 - 3 * S / 2))).exp() - (-(arb(2) / (3 * S))).exp()
    assert den > 0
    return arb_hi(num / den)


_PT = {}
NPT = 9800
def phi_table(N):
    """for the NPT closed pieces [1/100 + i w, 1/100 + (i + 1) w], w = (98/100)/NPT: lower and upper floats of the
    Taylor coefficients Phi^(k)/k!, k <= N, over each piece, by arb series of order N (Phi = e^(-g)/(1 + e^(-g)) for
    s <= 1/2 and 1/(1 + e^g) above, g = (1 - 2s)/(s(1 - s)), so that no exponential of a large argument enters)"""
    if N in _PT:
        return _PT[N]
    for M_ in sorted(_PT):
        if M_ > N:
            TL, TH, w = _PT[M_]
            return TL[:, :N + 1], TH[:, :N + 1], w
    ctx.prec = 300
    w = Fr(98, 100) / NPT
    TL = np.zeros((NPT, N + 1)); TH = np.zeros((NPT, N + 1))
    for i in range(NPT):
        l_, h_ = Fr(1, 100) + i * w, Fr(1, 100) + (i + 1) * w
        sb = arb_q((l_ + h_) / 2) + arb(0, fl_up((h_ - l_) / 2))
        ser = arb_series([sb, 1], prec=N + 1)
        g = (1 - 2 * ser) / (ser * (1 - ser))
        if h_ <= Fr(1, 2):
            e = (-g).exp(); P = e / (1 + e)
        else:
            P = 1 / (1 + g.exp())
        co = P.coeffs()
        for k in range(N + 1):
            v = co[k] if k < len(co) else arb(0)
            TL[i, k], TH[i, k] = arb_lo(v), arb_hi(v)
    _PT[N] = (TL, TH, w)
    return _PT[N]


_PB = {}
def phi_coef_bounds(lo, hi, N):
    """intervals (l_k, u_k), k = 0..N, containing Phi^(k)(s)/k! for every s in [lo, hi] (floats).
    k = 0: [Phi(lo), Phi(hi)] (Phi is nondecreasing; 0 and 1 used below 1/100 and above 99/100).
    k >= 1: on [max(lo, 0.01), min(hi, 0.99)] (floats) the hull of phi_table's pieces that cover it; on (0, min(hi, 0.01)] and, by Phi(s) = 1 - Phi(1 - s), on [max(lo, 0.99), 1) the Cauchy bound
    (_cauchy) as +-b (as [0, b] for k = 1: Phi' >= 0); s <= 0 and s >= 1 contribute 0 (Phi is constant there)."""
    key = (lo, hi, N)
    if key in _PB:
        return _PB[key]
    ctx.prec = 300
    p_lo = 0.0 if lo <= 0.01 else arb_lo(_phi_arb(arb_q(Fr(lo))))
    p_hi = 1.0 if hi >= 0.99 else arb_hi(_phi_arb(arb_q(Fr(hi))))
    if hi <= 0:
        p_hi = 0.0
    if lo >= 1:
        p_lo = 1.0
    L = [0.0] * (N + 1); H = [0.0] * (N + 1)
    regions = []
    if lo < 0.01 and hi > 0:
        regions.append(min(hi, 0.01))
    if hi > 0.99 and lo < 1:
        regions.append(Fr(1) - Fr(max(lo, 0.99)))
    for e in regions:
        for k in range(1, N + 1):
            bk = _cauchy(k, e)
            H[k] = max(H[k], bk); L[k] = min(L[k], 0.0 if k == 1 else -bk)
    a, b = max(lo, 0.01), min(hi, 0.99)
    if a < b:
        TL, TH, w = phi_table(N)
        i0 = max(0, math.floor((Fr(a) - Fr(1, 100)) / w)); i1 = min(len(TL), math.ceil((Fr(b) - Fr(1, 100)) / w))
        for k in range(1, N + 1):
            l_, h_ = float(TL[i0:i1, k].min()), float(TH[i0:i1, k].max())
            if regions:
                L[k], H[k] = min(L[k], l_), max(H[k], h_)
            else:
                L[k], H[k] = l_, h_
    out = [(max(p_lo, 0.0), min(p_hi, 1.0))] + [(L[k], H[k]) for k in range(1, N + 1)]
    _PB[key] = out
    return out


def _closed_ok(lo, hi):
    """cells on which Phi's closed form 1/(1 + e^g), g = (1 - 2s)/(s(1 - s)), is formed in Taylor-model arithmetic:
    s within [1/100', 99/100'] and the spread of g over the cell (half-width times sup|g'| <= 2/m + 1/m^2, m the least
    s(1 - s) on the cell) at most 1/2.  A choice for precision only: the other cells are enclosed by phi_coef_bounds."""
    m = np.minimum(lo * (1 - lo), hi * (1 - hi))
    with np.errstate(divide='ignore', invalid='ignore'):
        spr = 0.5 * (hi - lo) * (2 / m + 1 / m ** 2)
    return (lo >= 0.01) & (hi <= 0.99) & (spr <= 0.5)


def phi_jet(sT, sj, N):
    """the jet of Phi(s) (Phi of def:appc-pou), s given as a TMK over the cells (sT) and as a jet in (u, v, x) (sj);
    the jet's constant coefficient is taken from sT (both enclose the same s(delta); sT is the direct one)"""
    rho, lo, hi = sT._hull3()
    nc = len(lo)
    zero = hi <= 0; one = lo >= 1
    inner = _closed_ok(lo, hi) & ~zero & ~one
    out = BJet(TK.zeros((len(BJ.basis(N)[0]), nc)), N)
    if one.any():
        c0 = out.c.c[0, 0].copy(); c0[one] = 1.0
        out.c.c[0, 0] = c0
    edge = ~(zero | one | inner)
    if inner.any():
        sel = np.nonzero(inner)[0]
        s = BJet(sj.c[:, sel], N); s.c[0] = sT[sel]
        try:
            g = (s * (-2.0) + 1.0) * (s * (s * (-1.0) + 1.0)).recip()
            P = (g.exp() + 1.0).recip()
            fin = np.isfinite(P.c.c).all(axis=(0, 1)) & np.isfinite(P.c.rad).all(axis=0)
        except AssertionError:
            P = None; fin = np.zeros(len(sel), bool)
        if fin.any():
            good = sel[fin]
            out.c[:, good] = P.c[:, np.nonzero(fin)[0]]
        edge[sel[~fin]] = True
    if edge.any():
        sel = np.nonzero(edge)[0]
        s = BJet(sj.c[:, sel], N)
        cm = np.zeros((N + 1, len(sel))); cr = np.zeros((N + 1, len(sel)))
        for q, ic in enumerate(sel):
            for k, (a, b) in enumerate(phi_coef_bounds(float(lo[ic]), float(hi[ic]), N)):
                B = BL.from_interval(a, b)
                cm[k, q], cr[k, q] = float(B.mid), float(B.rad)
        co = [TK.TMK.const(cm[k], cr[k]) for k in range(N + 1)]
        P = s._series(co)
        out.c[:, sel] = P.c
    return out


def nz_cells(J):
    """cells on which the jet J is not identically zero"""
    c = J.c
    return np.nonzero(c.c.any(axis=(0, 1)) | (np.asarray(c.rad) != 0).any(axis=0))[0]


# ----------------------------------------------------------------------------------------------- the seed
def _Gfun(R):
    """G(R) = 2R + log((R - 1)/(R + 1)) for TMK or BJet R"""
    return R * 2.0 + ((R + (-1.0)) * (R + 1.0).recip()).log()


def seed_tmk(Ut, Vt, newton=None):
    """R_s over the cells as a TMK: R~ (a polynomial, Newton in TMK arithmetic with the radii dropped), the residual
    r = G(R~) - H enclosed, and R_s = R~ - r f(eta)/2 with f(eta)/2 = 1/G'(eta) enclosed over the hull of R~ widened
    by sup|r|/2 (G' >= 2 on R > 1, f increasing)"""
    K = TK.K
    H = Vt - Ut * 2.0 + ((Ut + 1.0) * (Ut + (-1.0)).recip()).log()
    h0 = H.c[0]
    # float start at the centres: 2R + log((R-1)/(R+1)) = h0, R > 1
    R0 = np.maximum(h0 / 2, 1.5)
    for _ in range(60):
        g = 2 * R0 + np.log((R0 - 1) / (R0 + 1)) - h0
        R0 = np.maximum(R0 - g * (1 - R0 ** -2) / 2, 1 + 1e-12)
    R = TK.TMK.const(R0)
    for _ in range(newton if newton is not None else K + 3):
        f = (R * R).recip() * (-1.0) + 1.0
        R = R - (_Gfun(R) - H) * f * 0.5
        R = TK.TMK(R.c.copy())
    r = _Gfun(R) - H
    rho = r.absup() * 0.5 * (1 + 8 * UR) + ETA
    _, lo, hi = R._hull3()
    Xlo = (lo - rho) * (1 - 4 * UR) - ETA; Xhi = (hi + rho) * (1 + 4 * UR) + ETA
    assert np.all(Xlo > 1), 'seed: R not above 1'
    flo = ((Ball(Xlo) * Ball(Xlo)).recip() * (-1.0) + 1.0) * 0.5
    fhi = ((Ball(Xhi) * Ball(Xhi)).recip() * (-1.0) + 1.0) * 0.5
    q = BL.from_interval(flo.lower(), fhi.upper())
    return R - r * q, dict(res=float(np.max(r.absup())), width=float(np.max(q.rad)))


def seed_jets(Ut, Vt, uj, N):
    """jets in (u, v, x) of R_s and W_s (TMK coefficients)"""
    Rs, info = seed_tmk(Ut, Vt)
    idx, pos, _, _ = BJ.basis(N)
    R = BJet.const(Rs, N)
    g = (uj * uj).recip() * (-1.0) + 1.0
    ig = g.recip()
    for n in range(1, N + 1):
        f = (R * R).recip() * (-1.0) + 1.0
        Fu = f * ig * (-1.0)
        Fv = f * 0.5
        for a in idx:
            if sum(a) != n or a[2] != 0:
                continue
            if a[0] >= 1:
                src = Fu.c[pos[(a[0] - 1, a[1], 0)]] * (1.0 / a[0]) if a[0] in (1, 2, 4) else Fu.c[pos[(a[0] - 1, a[1], 0)]] / float(a[0])
            else:
                src = Fv.c[pos[(0, a[1] - 1, 0)]] * (1.0 / a[1]) if a[1] in (1, 2, 4) else Fv.c[pos[(0, a[1] - 1, 0)]] / float(a[1])
            R.c[pos[a]] = src
    f = (R * R).recip() * (-1.0) + 1.0
    W = (f * ig * 0.5).log() * 0.5
    return R, W, info


# ----------------------------------------------------------------------------------------------- the background
class _ShapeProxy:
    def __init__(self, shapes):
        self.shapes = shapes

    def dcoef(self, k, a):
        class _S:
            pass
        o = _S(); o.shape = self.shapes[(k, tuple(a))]
        return o


def _dshape(sh, a):
    return tuple(max(1, n - q) if q else n for n, q in zip(sh, a))


class _OneField:
    def __init__(self, D):
        self.D = D

    def dcoef(self, k, a):
        return self.D[tuple(a)]


def deriv_tensors(C, N):
    """all d^a C, |a| <= N, Ball Chebyshev tensors (chebder_ball), in the order of basis(N)"""
    idx = BJ.basis(N)[0]
    D = {}
    for a in idx:
        if sum(a) == 0:
            D[a] = C
        else:
            ax = next(q for q in range(3) if a[q] > 0)
            b = list(a); b[ax] -= 1
            D[a] = CL.chebder_ball(D[tuple(b)], ax)
    return D


def deriv_iter(C, N):
    """the same tensors as deriv_tensors (the same chebder_ball chain: d^a C from d^(a - e_ax) C, ax the first nonzero
    axis of a), yielded as (a, d^a C) depth first, so that only the tensors on the current path (at most N + 1) are
    alive at once"""
    def first(a):
        return next((q for q in range(3) if a[q] > 0), 2)

    def dfs(b, Db):
        yield b, Db
        if sum(b) == N:
            return
        for ax in range(first(b) + 1):
            c = list(b); c[ax] += 1; c = tuple(c)
            Dc = CL.chebder_ball(Db, ax)
            yield from dfs(c, Dc)
            del Dc
    yield from dfs((0, 0, 0), C)


class ProdBackground:
    """production's g-hat on cells of element (i, j), in that element's chart; bg.cell_jets(cells, N) returns what
    cells3.cell_jets_tmk_shared returns (jets in (u, v, x) of R, m, n, W, s with TMK coefficients, and (U, V, X))"""

    def __init__(self, case, i, j):
        self.case = case; self.i = i; self.j = j
        self.E = case.el[(i, j)]
        self.h_down = fl_down(self.E['h']); self.hv_down = fl_down(self.E['hv'])
        self.diag = {}

    # charts
    def chart_jets(self, i, j, xij, vj, sel=None):
        E = self.case.el[(i, j)]
        xi_ = xij if sel is None else BJet(xij.c[:, sel], xij.N)
        v_ = vj if sel is None else BJet(vj.c[:, sel], vj.N)
        tj = (xi_ - qball(E['m'])) * qball(1 / E['h'])
        sj = (v_ - qball(E['mv'])) * qball(1 / E['hv'])
        return tj, sj

    def poly_own(self, cells, N, M, tj, sj, xj):
        E = self.E; i, j = self.i, self.j
        idx = BJ.basis(N)[0]
        shapes = {}
        for k in FIELDS:
            sh = tuple(self.case.blocks[(i, j, k)]['shape'])
            for a in idx:
                shapes[(k, a)] = _dshape(sh, a)
        pre = C3.share_plan(cells, _ShapeProxy(shapes), M, N)
        G = {}
        for k in FIELDS:
            enc = {}
            for a, Da in deriv_iter(self.case.C(i, j, k), N):
                assert Da.shape == shapes[(k, a)], (Da.shape, shapes[(k, a)])
                enc[a] = C3.enclose_tmk_shared(_OneField({a: Da}), k, a, cells, pre, M)
            assert sorted(enc) == sorted(idx)
            G[k] = BJ.compose_chart(enc, tj, sj, xj, N)
            del enc
        return G

    def poly_other(self, i2, j2, cells, N, M, tj, sj, xj):
        """G_(i2 j2) on the given cells of element (i, j): each cell mapped exactly into (i2, j2)'s chart"""
        E, E2 = self.E, self.case.el[(i2, j2)]
        al = (E['m'] - E2['m']) / E2['h']; be = E['h'] / E2['h']
        alv = (E['mv'] - E2['mv']) / E2['hv']; bev = E['hv'] / E2['hv']
        idx = BJ.basis(N)[0]
        G = {}
        for k in FIELDS:
            enc = {}
            for a, Cd in deriv_iter(self.case.C(i2, j2, k), N):
                nt, ns, nx = Cd.shape
                Bt, Bs, Bx = [], [], []
                for c in cells:
                    ct, rt = (Fr(c[0][0]) + Fr(c[0][1])) / 2, (Fr(c[0][1]) - Fr(c[0][0])) / 2
                    cs, rs = (Fr(c[1][0]) + Fr(c[1][1])) / 2, (Fr(c[1][1]) - Fr(c[1][0])) / 2
                    Bt.append(remat_q(al + be * ct, be * rt, nt - 1, M[0]))
                    Bs.append(remat_q(alv + bev * cs, bev * rs, ns - 1, M[1]))
                    Bx.append(CL.remat_c(c[2][0], c[2][1], nx - 1, M[2]))
                enc[a] = enclose_list_B(Cd, BL.stack(Bt), BL.stack(Bs), BL.stack(Bx), M)
            assert sorted(enc) == sorted(idx)
            G[k] = BJ.compose_chart(enc, tj, sj, xj, N)
        return G

    def cell_jets(self, cells, N, M=(8, 8, 7)):
        t0 = time.process_time()
        cells = np.asarray(cells, float)
        nc = len(cells)
        L = LAYOUTS[self.case.lay]; E = self.E
        t, s, x = C3.cell_vars(cells)
        XI = qball(E['m'])
        XI = t * qball(E['h']) + qball(E['m'])
        Ut = XI.sinh() * qball(A_Q) + (-1.0)
        Vt = s * qball(E['hv']) + qball(E['mv'])
        uj = BJet.var(0, Ut, N); vj = BJet.var(1, Vt, N); xj = BJet.var(2, x, N)
        w = (uj + 1.0) * (-500.0)
        xij = -((w + (w * w + 1.0).sqrt()).log())
        tj, sj = self.chart_jets(self.i, self.j, xij, vj)
        P = self.poly_own(cells, N, M, tj, sj, xj)
        G0 = {k: BJet(P[k].c.copy(), N) for k in FIELDS}             # G_ij on the cells, kept apart from the sum P
        t1 = time.process_time()
        # the partition: Phi_l in xi (l = 1..nxi-1) and in v
        Phx = [None]
        for l in range(1, len(L['c']) + 1):
            cl, d = L['c'][l - 1], L['d']
            sT = (XI + qball(-(cl - d))) * qball(1 / (2 * d))
            sJ = (xij + qball(-(cl - d))) * qball(1 / (2 * d))
            Phx.append(phi_jet(sT, sJ, N))
        Phv = [None]
        for l in range(1, len(VLAY['c']) + 1):
            cl, d = VLAY['c'][l - 1], VLAY['d']
            sT = (Vt + qball(-(cl - d))) * qball(1 / (2 * d))
            sJ = (vj + qball(-(cl - d))) * qball(1 / (2 * d))
            Phv.append(phi_jet(sT, sJ, N))
        nxi, nv = len(L['c']) + 1, len(VLAY['c']) + 1

        def chi(Ph, l, n):
            a = None if l - 1 == 0 else Ph[l - 1]
            b = None if l == n else Ph[l]
            if a is None and b is None:
                return 'one'
            if a is None:
                return b * (-1.0) + 1.0
            if b is None:
                return a
            return a - b
        nstrip = 0
        for i2 in range(1, nxi + 1):
            for j2 in range(1, nv + 1):
                if (i2, j2) == (self.i, self.j) or MUTANT == 'noblend':
                    continue
                cx, cv = chi(Phx, i2, nxi), chi(Phv, j2, nv)
                wgt = cv if isinstance(cx, str) else (cx if isinstance(cv, str) else cx * cv)
                sel = nz_cells(wgt)
                if len(sel) == 0:
                    continue
                nstrip += len(sel)
                t2j, s2j = self.chart_jets(i2, j2, xij, vj, sel)
                xjs = BJet(xj.c[:, sel], N)
                G2 = self.poly_other(i2, j2, cells[sel], N, M, t2j, s2j, xjs)
                ws = BJet(wgt.c[:, sel], N)
                for k in FIELDS:
                    own = BJet(G0[k].c[:, sel], N)                 # G_ij itself, not P (which holds earlier terms)
                    cur = BJet(P[k].c[:, sel], N)
                    P[k].c[:, sel] = (cur + ws * (G2[k] - own)).c
        t2 = time.process_time()
        Rs, Ws, info = seed_jets(Ut, Vt, uj, N)
        e = vj + (-0.5); e2 = e * e; e4 = e2 * e2
        F = {'R': Rs + e4 * P['R'], 'W': Ws + e4 * P['W'], 'm': e4 * P['m'], 'n': e4 * P['n'], 's': e4 * P['s']}
        self.diag = dict(ncells=nc, strip_cells=nstrip, t_poly=t1 - t0, t_blend=t2 - t1, t_seed=time.process_time() - t2, seed=info)
        return F, (Ut, Vt, x)

    # the element's use box in its chart, and covers of it
    def use_box_chart(self):
        """[t_lo, t_hi] x [s_lo, s_hi] (floats, outward, on the 2^-24 grid) containing U_ij in the element's chart"""
        E = self.E
        lo, hi = use_xi(self.case.lay, self.i)
        tl = (xi_arb(lo) - arb_q(E['m'])) / arb_q(E['h']); th = (xi_arb(hi) - arb_q(E['m'])) / arb_q(E['h'])
        vlo, vhi = use_v(self.j)
        sl = (vlo - E['mv']) / E['hv']; sh = (vhi - E['mv']) / E['hv']
        g = Fr(1, 2 ** 24)
        ta = math.floor(arb_frac_lo(tl) / g); tb = math.ceil(arb_frac_hi(th) / g)
        sa = math.floor(sl / g); sb = math.ceil(sh / g)
        return (ta * G24, tb * G24), (sa * G24, sb * G24)


def elem_grid(bg, ht=2.0 ** -5, hs=2.0 ** -4, hx=2.0 ** -4, chart='element'):
    """(nt, ns, nxh): cells of half-width at most (ht, hs, hx) (up to the 2^-24 grid) covering U_ij; chart 'element'
    measures the widths in (t_el, sigma_el), chart 'global' in phic's global chart (cells.CHART: the same xi- and
    v-widths as PHI-C's cells)"""
    (ta, tb), (sa, sb) = bg.use_box_chart()
    if chart == 'global':
        E = bg.E
        ht = ht * CL.CHART.h / float(E['h']); hs = hs * (CL.CHART.vb - CL.CHART.va) / 2 / float(E['hv'])
    return math.ceil((tb - ta) / (2 * ht)), math.ceil((sb - sa) / (2 * hs)), math.ceil(1.0 / (2 * hx))


def elem_cells(bg, nt, ns, nxh):
    (ta, tb), (sa, sb) = bg.use_box_chart()
    tg = np.round(np.linspace(ta, tb, nt + 1) / G24) * G24; sg = np.round(np.linspace(sa, sb, ns + 1) / G24) * G24
    tg[0], tg[-1], sg[0], sg[-1] = ta, tb, sa, sb
    xg = np.linspace(-1, 1, 2 * nxh + 1)
    return np.array([[[tg[a], tg[a + 1]], [sg[b], sg[b + 1]], [xg[c], xg[c + 1]]]
                     for a in range(nt) for b in range(ns) for c in range(2 * nxh)], float)


# ----------------------------------------------------------------------------------------------- the dispatcher
_ORIG = C3.cell_jets_tmk_shared


def _dispatch(bg, cells, N, M=(8, 8, 7)):
    if isinstance(bg, ProdBackground):
        return bg.cell_jets(cells, N, M)
    return _ORIG(bg, cells, N, M)


def install():
    """route cells3.cell_jets_tmk_shared through _dispatch (this process only; idempotent)"""
    C3.cell_jets_tmk_shared = _dispatch


install()


def gphi_element_prod(case, i, j, mu, kmax, cells=None, grid=None, nb=4, batch=12, K=3, method='tm', log=None, ckpt=None,
                      max_batches=None):
    """gphi_element for production's g-hat: the max over a cover of U_ij x [-1, 1] by element-chart cells of phic's
    per-cell bounds of G^Phi_J (|J| <= kmax) at mu; chart_h, chart_hv = h_i, h'_j rounded down.  With ckpt (a path),
    the per-batch results are kept and a rerun resumes.  max_batches (a pilot) stops after that many batches: the
    result then covers only those cells (res['complete'] is False) and is NOT the element's number."""
    bg = case.bg(i, j)
    if cells is None:
        cells = elem_cells(bg, *(grid if grid is not None else elem_grid(bg)))
    sides = PH.side_of(cells)
    batches = [ids[b0:b0 + batch] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), batch)]
    # a checkpoint is resumed only by the run that wrote it: same case, element, cells, batch size and parameters
    # (batch numbers name cells only through the batch size and the cover)
    meta = dict(n=len(cells), batch=batch, mu=mu, kmax=kmax, K=K, nb=nb, method=method, case=case.case_sha, el=[i, j],
                cells_md5=hashlib.md5(np.ascontiguousarray(cells, dtype=float).tobytes()).hexdigest())
    st = json.load(open(ckpt)) if ckpt and os.path.exists(ckpt) else dict(done={}, **meta)
    for k_, v_ in meta.items():
        if st.get(k_) != v_:
            raise ValueError('checkpoint %s was written with %s = %r, this run has %r: use another --out or remove it'
                             % (ckpt, k_, st.get(k_), v_))
    t0 = time.time()
    for nbat, sel in enumerate(batches):
        if max_batches is not None and nbat >= max_batches:
            break
        if str(nbat) in st['done']:
            continue
        tb = time.process_time()
        out, tm = PH.gphi_cells(bg, cells[sel], bg.h_down, bg.hv_down, mu, kmax, 0, K=K, method=method, nb=nb)
        rec = {str(k): dict(GJ=out[k]['GJ'].max(axis=1).tolist(), Gw=float(out[k]['Gw'].max()),
                            Gmax_cells=out[k]['Gmax'].tolist()) for k in out}
        rec['cells'] = [int(c) for c in sel]; rec['cpu'] = time.process_time() - tb
        st['done'][str(nbat)] = rec
        if ckpt:
            json.dump(st, open(ckpt + '.tmp', 'w')); os.replace(ckpt + '.tmp', ckpt)
        if log:
            print('  element (%d,%d) mu %g: batch %d/%d (%d cells) %.0f CPU-s; %.0f s' % (i, j, mu, nbat + 1, len(batches), len(sel),
                  rec['cpu'], time.time() - t0), file=log, flush=True)
    if not st['done']:
        raise ValueError('element (%d,%d): no finished batch to report (checkpoint %s)' % (i, j, ckpt))
    res = {}

    def up(x):          # R-PHI-G: a NaN is no bound; take it as +inf so that no max can drop it
        x = np.asarray(x, float)
        return np.where(np.isnan(x), np.inf, x)
    for k in range(kmax + 1):
        GJ = np.max([up(r[str(k)]['GJ']) for r in st['done'].values()], axis=0)
        res[k] = dict(GJ=GJ, Gmax=float(GJ.max()), Garg=int(GJ.argmax()),
                      Gw=float(np.max([up(r[str(k)]['Gw']) for r in st['done'].values()])))
    res['Grho'] = float(np.max([res[k]['Gmax'] for k in range(kmax + 1)]))
    res['finite'] = bool(np.isfinite(res['Grho']))
    res['ncells'] = len(cells); res['cpu'] = sum(r['cpu'] for r in st['done'].values())
    covered = set(c for r in st['done'].values() for c in r['cells'])
    res['ncells_done'] = len(covered)
    res['complete'] = covered == set(range(len(cells)))       # every cell of the cover, not merely every batch number
    return res


def up6(x, d=6):
    """x rounded UP to d significant digits, as a string (R-PHI-G: a printed upper bound must stay an upper bound)"""
    if not math.isfinite(x):
        return 'inf'
    from decimal import Decimal, ROUND_CEILING
    q = Decimal(x)                                    # exact
    if q == 0:
        return '0'
    return str(q.quantize(Decimal(1).scaleb(q.adjusted() - (d - 1)), rounding=ROUND_CEILING))


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cmd', choices=['check', 'grho'])
    ap.add_argument('--dir', required=True, help='the rule out= directory with case.txt and digests.txt')
    ap.add_argument('--cfg', required=True)
    ap.add_argument('--layout', required=True, choices=sorted(LAYOUTS))
    ap.add_argument('--elements', default='', help='e.g. "1,1 2,1"; default: those that need targets (elements.py)')
    ap.add_argument('--out', default=None)
    ap.add_argument('--batch', type=int, default=12)
    ap.add_argument('--batches', type=int, default=None, help='a pilot: at most this many batches per element (partial)')
    ap.add_argument('--chart', default='global', choices=['global', 'element'],
                    help="cell widths (2^-5, 2^-4, 2^-4) measured in phic's global chart (PHI-C's validated widths; default) "
                         "or in the element's own chart (finer in xi by CHART.h/h_i)")
    a = ap.parse_args()
    cfg = parse_cfg(a.cfg)
    # the element files and hand-offs in --dir must carry the configuration's parameter digest (header lines only),
    # and (R-PHI-G) digests.txt's hand-off digests must be those hand-offs' own: rule assemble wrote them from hand-offs
    # it had checked against the configuration (rule.cpp read_handoff), so this binds case.txt to the configuration
    import glob as _glob
    fns = sorted(_glob.glob(os.path.join(a.dir, 'elem_*.bin')) + _glob.glob(os.path.join(a.dir, 'handoff_*.bin')))
    if not fns:
        sys.exit('%s holds no element file or hand-off: nothing binds case.txt to %s' % (a.dir, a.cfg))
    hod = {}
    for fn in fns:
        with open(fn, 'rb') as f_:
            f_.readline(); hd = f_.readline().split()
        if not (hd[0] == b'case' and hd[1].decode() == cfg['digest']):
            sys.exit('%s: header digest %s is not the configuration digest %s' % (fn, hd[1].decode(), cfg['digest']))
        if os.path.basename(fn).startswith('handoff_'):
            hod[int(hd[3])] = hd[-1].decode()
        print('%s: header digest = configuration digest %s' % (os.path.basename(fn), cfg['digest'][:16]))
    dg_ = parse_digests(os.path.join(a.dir, 'digests.txt'))
    if not dg_['handoff'] or dg_['handoff'] != hod:
        sys.exit('digests.txt names hand-offs %s, --dir holds %s: case.txt is not bound to the configuration'
                 % (dg_['handoff'], hod))
    print('digests.txt: the %d hand-off digests are those of the hand-offs in --dir' % len(hod))
    if a.out:
        os.makedirs(a.out, exist_ok=True)
    case = Case(os.path.join(a.dir, 'case.txt'), cfg, a.layout, digests=os.path.join(a.dir, 'digests.txt'), log=sys.stdout,
                npz=(os.path.join(a.out, 'case_cache.npz') if a.out else None),
                store=(os.path.join(a.out, 'blocks') if a.out else None))
    print('case %s: %d blocks, digests agree; parameter digest %s' % (case.case_sha, len(case.blocks), cfg['digest']))
    if a.cmd == 'grho':
        os.makedirs(a.out, exist_ok=True)
        if a.elements:
            els = [tuple(int(q) for q in e.split(',')) for e in a.elements.split()]
        else:
            import elements as ELS
            els = ELS.need_targets(a.layout)
        for (i, j) in els:
            bg_ = case.bg(i, j)
            grid = elem_grid(bg_, chart=a.chart)
            r = gphi_element_prod(case, i, j, 1.0, 3, grid=grid, batch=a.batch, log=sys.stdout,
                                  ckpt=os.path.join(a.out, 'el_%d_%d_%s.json' % (i, j, a.chart)), max_batches=a.batches)
            tag = (' NO BOUND (a cell gave NaN or inf)' if not r['finite'] else '' if r['complete'] else ' PILOT, PARTIAL')
            val = ('<= %s (rounded up; float %r)' % (up6(r['Grho']), r['Grho']) if r['complete'] else '>= %r' % r['Grho'])
            print('element (%d,%d)%s: G^rho %s over %d of %d cells (grid %s, %s chart), %.0f CPU-s; per k (Gmax, Gw): %s' % (
                i, j, tag, val, r['ncells_done'], r['ncells'], grid, a.chart, r['cpu'], [(k, r[k]['Gmax'], r[k]['Gw']) for k in range(4)]),
                flush=True)
