"""WPF, the run with the proved letter-free parts: PORT-B's EntryPi3 (pb/portrun.py fd285353 over pb/entry_pi2.py c598e160,
both copied unaltered from S/portb) with the closing's letters in their aleph forms, delivered per chart cell by a FLOAT
stub, and the text's entry factor beside RIG-S3-A2's.

What is PORT-B's and unchanged (letter-free, PROVED for the stated choices): the cover, the face tables, C_S^(f,Omega) and
C_S^(h,Omega) (cs3's third way), d_gam, d_gam^1, k_dir and k_dir^Lambda, k_X, K_rec^r, |D d_gam|, k2', k2^j, R^-3, the
lookup table's z', r_sharp, z1^u, z2^u, the u1 rule and its s_u scans, u = u0(p), h = 2e-4, y0h, rule C, Z0.
What is WPF's (FLOAT, the stub): per chart cell, the max (upper) and min (lower) over the evaluator's grid block containing
the cell of the node values of
    alpha^(N-1,mu,aleph)  (wpf.alpha_aleph, 87:11891; couplings al, a_C^aleph = al[i][i]/7^1/2, a_0 = 0),
    a_A(B)  for |B| = 1   (wpf.family_aleph, eq:tl5-hfaleph-family 87:11912; r = 43),
    a_A(W)  for Gamma     (the same with r = 301; PORT-B's C_1^(u0,Pi)(Gamma) = K_rec^r C_1^Pi[n = 7] reading),
    varpi'                (wpf.varpip, 87:6523, Lambda_1, Lambda_2 = the evaluator's Lk1, Lk2),
and the numbers x^psi := x R22, x^psi_q := 1 - 1/fx (= x R22T3), s1 := the evaluator's s1 at the record leaf (k_s1;
the evaluator's letters use its HMAX >= s1, and PORT-B's tables need s1 <= h = 2e-4) (FLOAT).
In entry_pi2's ells these replace alpha_A (in k1^r - k1^(D,r)) and (43n/2)^1/2 alpha_A (the a_A bound of 87:6952).

Entry: 'entry_txt*' = (1 - x^psi_q)^-1 max(g1 C_S^(h,Omega), C_S^(f,Omega), C_1, k_rec)  (the text's factor, 87:9566-9568,
unchanged through Pi to aleph); 'entry_Pi1L*' = PORT-B's with (1 - x^Pi_q)^-1, x^Pi_q = x^psi_q + s1 (1 - x^psi_q)  (valid, larger).
W = sup mu^-2 e^(phi/2) entry over the query cells (PORT-B's query loop: QG^3 start grid of the chart, bisect the infinite
and the top 16 finite cells, at least 3 levels; every leaf an upper bound over its cell, the leaves cover D^kappa), with
phi from the EVALUATOR's rates (sgdump g_a_o, g_a_i), mode tau (the text's), as bnbw.py.

usage: wpfrun.py SEED DOM   (writes out/wpfrun_sSEED_DOM.json and _cells.npz)"""
import sys, os, time, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); PB = os.path.join(HERE, 'pb')
sys.path.insert(0, HERE); sys.path.insert(0, PB)
import numpy as np
import portrun as PR, entry_pi2 as EP2, cells as CL, face as FC, phi as PH, tmk as TK, progx as PXF
from ball import U as UR
import wpf as F
from wprov import NodeStub, dump_paths
sys.path.append(os.path.join(HERE, 'g0'))
import sources as S0

rup, rdn = EP2.rup, EP2.rdn
OUT = os.environ.get('WPF_OUT') or os.path.join(HERE, 'out')     # WP-PROV2: a pass's own directory (never overwrite)
YF = {(1, 'A'): 0.01, (2, 'A'): 0.03, (1, 'S'): 0.001, (2, 'S'): 0.003}        # PORT-B's (RIG-S3-A2's) y0h fractions


# ------------------------------------------------------------------ the stub's letters at the nodes and per chart cell
def node_letters(st):
    """(hi, lo) node arrays of the four cell letters, from wpf.py's formulas on the stub's arrays"""
    mu, N = st.mu, st.N
    A = [[F.I(a) for a in row] for row in st.A()]
    aC = st.aC(); M = st.M()
    al = F.alpha_aleph(N - 1, mu, aC, A)
    a1 = F.family_aleph(mu, M, N - 1, 12 + (N - 3), 43.0, A, alpha_jmu_aleph=al)
    a7 = F.family_aleph(mu, M, N - 1, 12 + 7, 301.0, A, alpha_jmu_aleph=al)
    vp = F.varpip(mu, st.iv('w_Lk1'), st.iv('w_Lk2'))
    n = st.n
    bc = lambda a: np.broadcast_to(np.asarray(a, float), (n,)).copy()
    return {k: (bc(v.hi), bc(v.lo)) for k, v in dict(alphaA=al, aA1=a1, aA7=a7, varpi=vp).items()}


class ChartStub:
    """per chart cell (t, sigma, x boxes): max / min of a node array over the evaluator's grid block containing the cell
    (the multilinear interpolant's range on the cell lies in it; outside the grid the block is clamped: FLOAT)"""
    def __init__(self, st):
        self.uu = np.asarray(st.sg['g_uu'], float); self.vv = np.asarray(st.sg['g_vv'], float)
        self.nu, self.nv = len(self.uu), len(self.vv)
        self.nx = st.n // (self.nu * self.nv)
        self.xg = PXF.egrid()[2]
        assert len(self.xg) == self.nx, (len(self.xg), self.nx)
        self.ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
        self._cache = {}

    def _rng(self, grid, a, b):
        tol = 1e-9 * (1 + np.abs(grid).max())
        i0 = np.clip(np.searchsorted(grid, a + tol, side='right') - 1, 0, len(grid) - 1)
        i1 = np.clip(np.searchsorted(grid, b - tol, side='left'), 0, len(grid) - 1)
        return i0, np.maximum(i1, i0)

    def blocks(self, bx):
        key = bx.tobytes()
        if key not in self._cache:
            u0, u1 = self.ch.u_of_t(bx[:, 0, 0]), self.ch.u_of_t(bx[:, 0, 1])
            v0, v1 = self.ch.v_of_s(bx[:, 1, 0]), self.ch.v_of_s(bx[:, 1, 1])
            self._cache = {key: (self._rng(self.uu, u0, u1), self._rng(self.vv, v0, v1), self._rng(self.xg, bx[:, 2, 0], bx[:, 2, 1]))}
        return self._cache[key]

    def reader(self, hi, lo):
        H = hi.reshape(self.nu, self.nv, self.nx); L = lo.reshape(self.nu, self.nv, self.nx)
        def f(bx):
            (i0, i1), (j0, j1), (k0, k1) = self.blocks(np.asarray(bx, float))
            up = np.empty(len(bx)); dn = np.empty(len(bx))
            for m in range(len(bx)):
                up[m] = H[i0[m]:i1[m] + 1, j0[m]:j1[m] + 1, k0[m]:k1[m] + 1].max()
                dn[m] = L[i0[m]:i1[m] + 1, j0[m]:j1[m] + 1, k0[m]:k1[m] + 1].min()
            return up, dn
        return f

    def node_max_in(self, arr, bx):
        """max of a node array over the nodes INSIDE each cell (nan where none): for comparisons only"""
        A = arr.reshape(self.nu, self.nv, self.nx)
        u0, u1 = self.ch.u_of_t(bx[:, 0, 0]), self.ch.u_of_t(bx[:, 0, 1])
        v0, v1 = self.ch.v_of_s(bx[:, 1, 0]), self.ch.v_of_s(bx[:, 1, 1])
        out = np.full(len(bx), np.nan); idx = [None] * len(bx)
        for m in range(len(bx)):
            I = np.nonzero((self.uu >= u0[m]) & (self.uu <= u1[m]))[0]; J = np.nonzero((self.vv >= v0[m]) & (self.vv <= v1[m]))[0]
            K = np.nonzero((self.xg >= bx[m, 2, 0]) & (self.xg <= bx[m, 2, 1]))[0]
            if len(I) and len(J) and len(K):
                out[m] = A[np.ix_(I, J, K)].max()
        return out


S1INFO = {}
CASE = None                                                         # (seed, dom), set by the runner before aleph_providers


def s1_of_run(st, name):
    """WP-PROV2 step 2c: the run's one s1.  From the file named by WPPROV_S1 (prov/s1file.py: its .sha256, id, the value's
    four forms and its H run checked), else the dump's k_s1 (refused in a pure store run).  The value is printed exactly
    and recorded in S1INFO; an s1 above the dump's HMAX (whose letters then do not cover it) is refused (exit 3)."""
    sys.path.insert(0, os.environ.get('WPPROV_PATH', os.path.join(HERE, '..', '..', 'prov')))
    import s1file
    pure = bool(os.environ.get('WPPROV_STORE')) and os.environ.get('WPPROV_PURE', '0') == '1'
    try:
        s1, info = s1file.for_consumer(name, CASE, st.scal('k_s1'), hmax=st.scal('w_HMAX'), pure=pure)
    except s1file.S1Refused as e:
        print('REFUSED %s' % e, flush=True); sys.exit(3)
    S1INFO.clear(); S1INFO.update(info)
    return s1


def aleph_providers(st, cs):
    L = node_letters(st)
    xr = st.x * st.scal('w_R22'); xq = 1.0 - 1.0 / st.scal('x_fx'); s1 = s1_of_run(st, 'F')
    P = lambda nm, src: EP2.Provider(nm, 'FLOAT', src, cells=cs.reader(*L[nm]))
    prov = dict(
        s1=EP2.Provider('s1', 'FLOAT', "s1 %s from %s (the evaluator's letters use HMAX >= s1)" % (S1INFO['s1'], S1INFO['path'] or 'the dump (k_s1)'), scalar=(s1, s1)),
        xpsi=EP2.Provider('xpsi', 'FLOAT', "x R22 at the case's x", scalar=(xr, xr)),
        xpsiq=EP2.Provider('xpsiq', 'FLOAT', '1 - 1/fx = x R22T3', scalar=(xq, xq)),
        alphaA=P('alphaA', 'alpha^(N-1,mu,aleph) (wpf.alpha_aleph on the stub couplings), chart-cell block max/min'),
        varpi=P('varpi', "varpi' (wpf.varpip on Lk1, Lk2), chart-cell block max/min"),
        aA1=P('aA1', 'a_A(B), |B| = 1 (wpf.family_aleph, r = 43), chart-cell block max/min'),
        aA7=P('aA7', 'a_A(W) for Gamma (wpf.family_aleph, r = 301), chart-cell block max/min'))
    if os.environ.get('WPPROV_STORE'):                                   # WP-PROV: the store provider (switch)
        prov = wpprov_hook(st, cs, prov, L)
    return prov, L


WPPROV = {}


def wpprov_hook(st, cs, prov, L):
    """WP-PROV: the four aleph letters per chart cell from the store (storeprov.Store over WPPROV_STORE, case from
    WPPROV_CASE, expected digests WPPROV_EXPECT = '' (the production case) or a pilot name), by wpf.py's formulas on the
    store's enclosures of M^aleph, A^Xi_(ij'), Lambda_1, Lambda_2; WPPROV_PURE=1 refuses where the store refuses, else
    the stub's chart-cell value is used there (hybrid, FLOAT).  Unset WPPROV_STORE: this function is never called."""
    import atexit
    sys.path.insert(0, os.environ.get('WPPROV_PATH', os.path.join(HERE, '..', '..', 'prov')))
    import storeprov as SP, adapters as AD
    from slabg import IV
    ex = os.environ.get('WPPROV_EXPECT', '')
    S = SP.Store(os.environ['WPPROV_STORE'], os.environ.get('WPPROV_CASE', '1A'), expect=(SP.PILOT_EXPECT[ex] if ex else None))
    pure = os.environ.get('WPPROV_PURE', '0') == '1'
    stub = None if pure else {nm: cs.reader(*L[nm]) for nm in ('alphaA', 'aA1', 'aA7', 'varpi')}
    CLt = AD.ChartLetters(S, cs.ch, F, st.mu, st.N, stub_readers=stub, IV=IV)
    CLt.ntrace = int(os.environ.get('WPPROV_TRACE', '40'))
    lab = 'PROVED' if pure else 'FLOAT'
    src = 'store %s (%s), %s' % (S.run, S.about, 'pure' if pure else 'hybrid: stub where the store refuses')
    for nm in ('alphaA', 'aA1', 'aA7', 'varpi'):
        prov[nm] = EP2.Provider(nm, lab, src, cells=CLt.reader(nm))
    WPPROV['letters'] = CLt
    acct = os.environ.get('WPPROV_ACCT')
    if acct:
        atexit.register(lambda: json.dump(dict(served=CLt.served, fell_back=CLt.fell, refusals=CLt.refusals, store=S.run,
                                               levels=S.levels, leaves=S.n_leaves, label=lab, trace=CLt.trace),
                                          open(acct, 'w'), indent=1, default=str))
    return prov


# ------------------------------------------------------------------ the subclass
_FAM = {}
_ells0 = EP2.ells


def _ells_patched(K, zp, rs, aA, kX, dgam, dg1, xp, s1, alpha, mu, rho):
    """entry_pi2.ells with a_A replaced by the aleph family on the cover (used only inside EntryPi.__init__, which forms
    a_A as (43n/2)^1/2 alpha_A inline)"""
    if _FAM and np.size(aA) == _FAM['n']:
        aA = _FAM[1] if rho == 1.0 else _FAM[7]
    return _ells0(K, zp, rs, aA, kX, dgam, dg1, xp, s1, alpha, mu, rho)


class EntryAleph(PR.EntryPi3):
    def __init__(self, *a, **kw):
        prov = a[6]
        EP2.ells = _ells_patched
        self._prov_tmp = prov
        try:
            PR.EntryPi3.__init__(self, *a, **kw)
        finally:
            EP2.ells = _ells0; _FAM.clear()

    def face_terms(self, bx, batch=512):
        R = PR.EntryPi3.face_terms(self, bx, batch)
        R['_bx'] = bx
        if EP2.ells is _ells_patched:          # inside EntryPi.__init__: the cover
            p = self._prov_tmp
            _FAM.update({'n': len(bx), 1: rup(p['aA1'].up(bx), 2), 7: rup(p['aA7'].up(bx), 2)})
        return R

    def _ells(self, I, lower=False):
        prov, mu, bx = self.prov, self.mu_up, I['_bx']
        r7u, r7l = math.sqrt(7.0) * (1 + 2 * UR), math.sqrt(7.0) * (1 - 2 * UR)
        if not lower:
            xp, s1 = prov['xpsi'].up(), prov['s1'].up(); al = prov['alphaA'].up(bx)
            a1, a7 = rup(prov['aA1'].up(bx), 2), rup(prov['aA7'].up(bx), 2)
            e1 = _ells0(I['K'], I['zp'], I['rs'], a1, I['kX'], I['dgam'], I['dg1'], xp, s1, al, mu, 1.0)
            e7 = _ells0(I['K'], I['zp'], I['rs'], a7, I['kX'], I['dgam'], I['dg1'], xp, s1, al, mu, r7u)
            return e1, e7
        xp, s1 = prov['xpsi'].lo(), prov['s1'].lo(); al = prov['alphaA'].lo(bx)
        a1, a7 = rdn(prov['aA1'].lo(bx), 2), rdn(prov['aA7'].lo(bx), 2)
        n = len(I['K']); z0 = np.zeros(n)
        e1 = _ells0(I['K_lo'], z0, z0, a1, I['kX_lo'], I['dgam_lo'], I['dg1_lo'], xp, s1, al, self.mu * (1 - 2 * UR), 1.0)
        e7 = _ells0(I['K_lo'], z0, z0, a7, I['kX_lo'], I['dgam_lo'], I['dg1_lo'], xp, s1, al, self.mu * (1 - 2 * UR), r7l)
        return tuple(rdn(v, 64) for v in e1), tuple(rdn(v, 64) for v in e7)

    def _bo_lo(self, I, el):
        """PORT-B's lower b_o (for Sigma^Pi membership) with varpi' per cover cell (PORT-B read a scalar stand-in).
        R-WP-PROV2 (R-WP-F1 m1, the coordinator's decision): varpi' = 6 rho_1'^2 + 36 rho_2'^2 >= 0 (wpf.varpip,
        87:6523), so its lower end is clamped at 0.  On store-served cells the store's 0 arrives rounded outward as
        -1.5e-323 and sqrt(2 varpi'_lo) was NaN, so Sigma^Pi failed closed there.  np.maximum keeps a NaN (fails closed)
        and is the identity wherever the lower end is >= 0, as it is on every stub cell."""
        lD, lJ, _, _ = el
        vp = np.maximum(self.prov['varpi'].lo(I['_bx']), 0.0)
        k2j = np.maximum(I['k0_lo'], I['k2p'][1])
        return rdn(I['dgam_lo'] ** 2 * (lD * np.sqrt(I['k2p'][1]) + (lJ + np.sqrt(2 * vp)) * np.sqrt(k2j)) ** 2, 16)

    def terms2(self, bx):
        o, tr = PR.EntryPi3.terms2(self, bx)
        xq = self.prov['xpsiq'].up(); s1 = self.prov['s1'].up()
        i1q = 1.0 / rdn(1.0 - xq, 1)
        for v, (f, h, c1) in dict(Pi1L=('CSf3', 'CSh3', 'C1L'), Pi1L2=('CSf3', 'CSh3', 'C1L2'), old=('CSf', 'CSh', 'C1')).items():
            o['entry_txt' + v] = rup(np.maximum.reduce([rup(self.g1 * o[h], 1), o[f], o[c1], o['krec_' + v]]) * i1q, 2)
        o['CP0_txt'] = o['CP0_Pi1']
        return o, tr


def vmhwm_mb():
    """peak resident set (VmHWM) of this process, MB"""
    try:
        for ln in open('/proc/self/status'):
            if ln.startswith('VmHWM:'):
                return int(ln.split()[1]) / 1024.0
    except OSError:
        pass
    return float('nan')


NODE_KEYS = (('CSf3', 'x_CSfm'), ('CSh3', 'x_CShm'), ('CP0_txt', 'x_CP0v'), ('C1L2', 'x_C1'), ('krec_Pi1L2', 'x_krec'),
             ('entry_txtPi1L2', 'x_CP'), ('entry_Pi1L2', 'x_CP'))


def node_stage(E, st, cs, dom, nnodes, log, seed=11, batch=200):
    """the proved-parts quantities at evaluator nodes inside D^kappa against the evaluator's own node arrays.
    Each node is a degenerate chart box (t, sigma, x) = the node's, so the stub letters read the node's own values
    (the map check) and only the letter-free parts, the leaf s1 and the choice of upsilon differ from the evaluator.
    Returns log10(proved / evaluator) per quantity: min, median, max, and the share of nodes above 1."""
    NU, NV, NX = cs.nu, cs.nv, cs.nx
    iu, jv, kx = np.indices((NU, NV, NX)).reshape(3, -1)
    ch = cs.ch
    tt = (np.arcsinh((cs.uu[iu] + 1) / ch.a) - ch.xa) / ch.h - 1
    ss = (2 * cs.vv[jv] - (ch.va + ch.vb)) / (ch.vb - ch.va)
    pts = np.stack([np.stack([tt, tt], 1), np.stack([ss, ss], 1), np.stack([cs.xg[kx], cs.xg[kx]], 1)], 1)
    _, sure = dom.flags(pts)
    sel = np.nonzero(sure & (np.abs(ss) <= 1))[0]
    rng = np.random.default_rng(seed)
    pick = np.sort(rng.choice(sel, min(nnodes, len(sel)), replace=False))
    log('node stage: %d of %d nodes provably inside D^kappa, %d sampled (seed %d)' % (len(sel), st.n, len(pick), seed))
    c0 = time.process_time()
    vals = {k: [] for k, _ in NODE_KEYS}
    for b0 in range(0, len(pick), batch):
        o, _ = E.terms2(pts[pick[b0:b0 + batch]])
        for k, _ in NODE_KEYS:
            vals[k].append(np.asarray(o[k], float))
        log('  node batch %d-%d done, cpu %.0fs, VmHWM %.0f MB' % (b0, b0 + len(o[NODE_KEYS[0][0]]), time.process_time() - c0, vmhwm_mb()))
    out = dict(nodes_inside=int(len(sel)), nodes=int(len(pick)), cpu_s=time.process_time() - c0)
    for k, nk in NODE_KEYS:
        a = np.concatenate(vals[k]); b = np.asarray(st.raw(nk), float)[pick]
        ok = np.isfinite(a) & np.isfinite(b) & (b > 0)
        r = np.log10(a[ok] / b[ok])
        out[k + '/' + nk] = dict(n=int(ok.sum()), infinite=int((~np.isfinite(a)).sum()), l10_min=float(r.min()),
                                 l10_med=float(np.median(r)), l10_max=float(r.max()), above_1=float(np.mean(r > 0)))
    # the evaluator's own C_P^0 against max(g1 C_S^h, C_S^f) from its arrays (are x_CSfm, x_CShm the factors of x_CP0v?)
    g = st.scal('w_T_CP0S') * np.maximum(st.scal('w_G1X') * np.asarray(st.raw('x_CShm'), float), np.asarray(st.raw('x_CSfm'), float))[pick]
    r = np.log10(g / np.asarray(st.raw('x_CP0v'), float)[pick])
    out['evaluator_CP0_vs_T_CP0S*max(G1X*CShm,CSfm)'] = dict(l10_min=float(r.min()), l10_max=float(r.max()),
                                                           T_CP0S=st.scal('w_T_CP0S'), G1X=st.scal('w_G1X'), g1_text=float(E.g1))
    # at the node of the evaluator's largest weighted entry among the sampled ones
    return out, pick


def main():
    global CASE
    SEED, DOM = int(sys.argv[1]), sys.argv[2]
    CASE = (SEED, DOM)
    T0 = time.time(); C0 = time.process_time()
    st = NodeStub(dump_paths(SEED, DOM)[0])
    MUD = {(1, 'A'): '1e-05', (2, 'A'): '3e-05', (1, 'S'): '1e-06', (2, 'S'): '3e-06'}[(SEED, DOM)]
    assert abs(float(MUD) / st.mu - 1) < 1e-12
    os.makedirs(OUT, exist_ok=True)
    lg = open(os.path.join(OUT, 'wpfrun_s%d_%s.log' % (SEED, DOM)), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(PB)                                                    # PORT-B's relative paths (tables, caches)
    TK.set_order(3)
    bg = CL.Background(SEED); dom = FC.Domain(DOM)
    cs = ChartStub(st)
    prov, L = aleph_providers(st, cs)
    s1 = prov['s1'].up(); HM = st.scal('w_HMAX')
    log('case (%d, %s) mu %s: s1 (leaf) %.6g (evaluator HMAX %.6g, PORT-B stand-in %.6g), x^psi %.6g, x^psi_q %.6g; h = 2e-4 %s s1' %
        (SEED, DOM, MUD, s1, HM, EP2._S1CAP[(SEED, DOM)], prov['xpsi'].up(), prov['xpsiq'].up(), '>=' if 2e-4 >= s1 else '< (NOT VALID)'))
    assert 2e-4 >= s1, 'the lookup table (h = 2e-4) does not cover this s1'
    # the weight: the evaluator's rates (sgdump), mode tau
    ro = PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = PH.Weight(ro, ri, dom.ustar if DOM == 'A' else -1.1, 3.5)
    if DOM == 'S': wt.us = PH._fr(dom.US_HI)
    # the stub's chart-cell reading at node boxes reproduces the node values (selftest of the mapping)
    tg, sg_, xg = PXF.egrid()
    rng = np.random.default_rng(5); pick = rng.integers(0, st.n, 200)
    iu, jv, kx = np.unravel_index(pick, (cs.nu, cs.nv, cs.nx))
    ch = cs.ch
    tt = (np.arcsinh((cs.uu[iu] + 1) / ch.a) - ch.xa) / ch.h - 1
    ss = (2 * cs.vv[jv] - (ch.va + ch.vb)) / (ch.vb - ch.va)
    pb = np.stack([np.stack([tt, tt], 1), np.stack([ss, ss], 1), np.stack([cs.xg[kx], cs.xg[kx]], 1)], 1)
    up_, lo_ = prov['alphaA'].cells(pb)
    map_ok = bool(np.all(up_ == L['alphaA'][0][pick]) and np.all(lo_ == L['alphaA'][1][pick]))
    log('chart-cell stub at 200 node boxes reproduces the node values: %s' % map_ok)
    E = EntryAleph(bg, dom, (64, 32, 8), SEED, MUD, 3e-4, prov, 'sup_s%d_S_o2.npz' % SEED, h='2e-4', rule='C', Z0=6.7,
                   y0h_frac=YF[(SEED, DOM)], phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=12, rtol=0.02, max_cells=60000, log=log)
    log('EntryAleph built: %d cover cells, %.0fs wall' % (len(E.cover), time.time() - T0))
    E.port(log)
    res = dict(case=[SEED, DOM], mu=MUD, cover_cells=len(E.cover), su=E.su, su2=E.su2, s1=s1, HMAX=HM, xpsi=prov['xpsi'].up(),
               xpsiq=prov['xpsiq'].up(), stub_map_ok=map_ok, s1_exact=S1INFO['s1'], s1_hex=S1INFO['s1_hex'], s1_used=dict(S1INFO), status='FLOAT (aleph letters through the stub; letter-free parts PROVED as PORT-B)')
    pref = 1.0 / (st.mu * st.mu) * (1 + 6 * PR.U53)
    t0, t1 = dom.t_range()
    QG = 8
    QMIN = int(os.environ.get('WPF_QMIN', '3'))   # least number of query levels (PORT-B: 3); WPF_QMIN=6 for D*, where level 3 still moved 0.11 decades
    boxes = FC.grid_boxes(t0, t1, QG, QG, QG)
    may, _ = dom.flags(boxes); boxes = boxes[may]
    def W(o_, tr_, key):
        ph = wt.sup_arr(tr_[1], tr_[3])
        return pref * np.exp(0.5 * ph) * (1 + 4 * PR.U53) * o_[key] * (1 + 4 * PR.U53)
    KEYS = ('entry_txtPi1L2', 'entry_txtPi1L', 'entry_Pi1L2', 'entry_Pi1L', 'entry_txtold', 'entry_old')
    o, tr = E.terms2(boxes)
    hist = []
    for lev in range(9):
        wm = W(o, tr, 'entry_txtPi1L2'); fin = np.isfinite(wm)
        hist.append(dict(level=lev, cells=len(boxes), infinite=int((~fin).sum()),
                         **{k: (float(np.max(W(o, tr, k))) if fin.all() else float('inf')) for k in KEYS}))
        log('query level %d: %s' % (lev, json.dumps(hist[-1])))
        if (lev >= QMIN and fin.all()) or lev == 8: break
        hot = ~fin
        fi = np.nonzero(fin)[0]
        hot[fi[np.argsort(-wm[fi])[:16]]] = True
        top = np.nonzero(hot)[0][:1024]
        hb = boxes[top]; m = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
        kids = []
        for bits in range(8):
            c_ = hb.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c_[:, ax, 0] = m[:, ax]
                else: c_[:, ax, 1] = m[:, ax]
            kids.append(c_)
        kids = np.concatenate(kids); mk, _ = dom.flags(kids); kids = kids[mk]
        ok_, tk_ = E.terms2(kids)
        keep = np.ones(len(boxes), bool); keep[top] = False
        boxes = np.concatenate([boxes[keep], kids])
        o = {k: np.concatenate([o[k][keep], ok_[k]]) for k in o}
        tr = tuple(np.concatenate([a[keep], b]) for a, b in zip(tr, tk_))
    res['query_levels'] = hist
    res['W_sup'] = {k: float(W(o, tr, k).max()) for k in KEYS}
    res['log10W'] = {k: math.log10(v) for k, v in res['W_sup'].items()}
    res['query_sup'] = {k: float(np.max(o[k])) for k in o if np.all(np.isfinite(o[k]))}
    # where W is attained and what leads there
    wq = W(o, tr, 'entry_txtPi1L2'); i_ = int(np.argmax(wq))
    res['at_W'] = {k: float(o[k][i_]) for k in ('CSf3', 'CSh3_g1', 'C1L2', 'C1G_Pi1L2', 'krec_Pi1L2', 'entry_txtPi1L2')}
    res['at_W_box'] = boxes[i_].tolist()
    lead = np.argmax(np.stack([o['CSh3_g1'], o['CSf3'], o['C1L2'], o['krec_Pi1L2']]), axis=0)
    res['lead_frac'] = dict(zip(('g1CSh', 'CSf', 'C1', 'krec'), [float(np.mean(lead == k)) for k in range(4)]))
    # against the evaluator at its nodes inside each query cell (cell upper bound over the nodes' max: >= 1 expected)
    ev = {}
    for key, nk in (('krec_Pi1L2', 'x_krec'), ('C1L2', 'x_C1'), ('CP0_txt', 'x_CP0v'), ('entry_txtPi1L2', 'x_CP')):
        nm = cs.node_max_in(np.asarray(st.raw(nk), float), boxes)
        ok = np.isfinite(nm) & np.isfinite(o[key])
        r = o[key][ok] / nm[ok]
        ev[key + '/' + nk] = dict(cells=int(ok.sum()), min=float(r.min()), med=float(np.median(r)), max=float(r.max()),
                                  below_1=int(np.sum(r < 1)))
    res['cell_over_evaluator_nodes'] = ev
    log('cell over evaluator nodes: %s' % json.dumps(ev))
    log('W sup: %s' % json.dumps(res['log10W']))
    NN = int(os.environ.get('WPF_NODES', '0'))
    if NN > 0:
        res['nodes'], _ = node_stage(E, st, cs, dom, NN, log)
        log('node stage: %s' % json.dumps(res['nodes']))
    res['wall_s'] = time.time() - T0; res['cpu_s'] = time.process_time() - C0; res['VmHWM_MB'] = vmhwm_mb()
    np.savez_compressed(os.path.join(OUT, 'wpfrun_s%d_%s_cells.npz' % (SEED, DOM)), boxes=boxes, **o)
    json.dump(res, open(os.path.join(OUT, 'wpfrun_s%d_%s.json' % (SEED, DOM)), 'w'), indent=1, default=float)
    log('DONE (%d, %s) cpu %.0fs wall %.0fs VmHWM %.0f MB' % (SEED, DOM, res['cpu_s'], res['wall_s'], res['VmHWM_MB']))


if __name__ == '__main__':
    main()
