"""WP-PROV adapters: the store provider (storeprov.Store) behind each consumer's existing input interface.

  SlabStore   SLAB-G's provider interface (lib/provider.py: label, labels, names, cell, corners, scalar, rates), for
              E (WPE's RateTest) and for G's base under WPPProvider.  cell() returns IV of shape (n, m) over the
              store's level-0 x pieces (16 on p1A); the enclosure of each (cell, piece) is Store.enclose over the bounding
              box of the cell's polygon in D^kappa (Domain.polygon, exact) times the piece.
  chart_letters  F's and W-L2's four aleph letters (wpfrun.aleph_providers) per PORT-B chart cell, formed by wpf.py's
              own formulas (alpha_aleph_M, family_aleph, varpip) from the store's enclosures of M^aleph, the six
              off-diagonal A^Xi_(ij'), Lambda_1 and Lambda_2 over the chart cell (lower ends 0: all are norms).

Each takes `fallback`: None (pure: a refusal propagates, label PROVED) or the consumer's own FLOAT stub (hybrid: a
refused cell takes the stub's value, counted, and the label is FLOAT).  A value served by the store is passed through
unchanged (rounding: none; the store's binary64 end is the value returned)."""
import math, os
import numpy as np
from fractions import Fraction as Fr
import storeprov as SP

# ---------------------------------------------------------------------------------- name maps (consumer -> canonical)
def wpe_map(case):
    m = {}
    for k in range(4):
        for l in range(k, 4):
            m['B_%d_%d' % (k, l)] = 'cpl:B_%d_%d_%s' % (k, l, case)
    for k in (0, 2, 3):
        m['Eo_%d' % k] = 'cpl:Eo_%d_%s' % (k, case)
    for k in (1, 2, 3):
        m['Ei_%d' % k] = 'cpl:Ei_%d_%s' % (k, case)
    m['Eo_1'] = 'zero'; m['Ei_0'] = 'zero'       # E_o = diag(c Om^2, 0, ...), E_i = diag(0, Om^2, ...): exact zeros
    m['sqcO3'] = 'cpl:sqcO3'
    for mm in range(4):
        for k, suf in enumerate(('p', 'm', 'par')):        # WPE's M_m_k, k = 0, 1, 2 = M_(m,+), M_(m,-), M_(m,par)
            m['M_%d_%d' % (mm, k)] = 'cpl:M_%d_%s' % (mm, suf)
        for k, suf in enumerate(('p', 'm', 'par', '0')):   # WPE's F_m_k, k = 0..3 = F_(m,+), F_(m,-), F_(m,par), F_(m,0)
            m['F_%d_%d' % (mm, k)] = 'cpf:F_%d_%s' % (mm, suf)  # (the sidecar's F_m_0 is kappa = 0, WPE's k = 3)
        m['H_%d' % mm] = 'cpl:H_%d' % mm
    return m


def wpe_fb_alias(N=4, s2_up=None):
    """WPE's stub holds F_(m,+-) through FD_m (ratetest's non-per-k path: F_+ = F_- = FD 2^-1/2 rounded up, F_par = FD,
    F_0 = FY); the store adapter asks the per-k names, so a refused cell reads them this way from the stub"""
    s2 = s2_up if s2_up is not None else math.nextafter(math.sqrt(0.5), math.inf)
    a = {}
    for m in range(N):
        a['F_%d_0' % m] = ('FD_%d' % m, s2); a['F_%d_1' % m] = ('FD_%d' % m, s2)
        a['F_%d_2' % m] = ('FD_%d' % m, 1.0); a['F_%d_3' % m] = ('FY_%d' % m, 1.0)
    return a


def wpp_map():
    m = {'Lk%d' % k: 'let:L%d' % k for k in (1, 2, 3)}
    m['Lk4'] = 'l4:L4'
    for k in range(4):
        m['LR%d' % k] = 'let:LR%d' % k
    m['LR4'] = 'l4:LR4'
    for k in range(4):
        m['H%d' % k] = 'cpl:H_%d' % k                    # WPP's H0-H3 are the couplings H_m, not the letters H'_k
    return m


WPF_INPUTS = ['ax:Maleph'] + ['ax:A_%d_%d' % (i, j) for i in (1, 2, 3) for j in range(i)] + ['let:L1', 'let:L2']


def _weak(a, b):
    order = ['PROVED', 'MIXED', 'FLOAT']
    return order[max(order.index(a), order.index(b))]


# ---------------------------------------------------------------------------------- SLAB-G interface
class SlabStore:
    """SLAB-G's provider interface over the store for the names in `nmap`; every other name, and every refused cell,
    from `fallback` (a GridFloatProvider, re-read on the store's x pieces) or a refusal if fallback is None."""
    def __init__(self, store, nmap, fallback=None, xg=None, scalars=None, rates=None, IV=None, fb_alias=None):
        self.fb_alias = dict(fb_alias or {})      # consumer name -> (fallback name, factor): a name the stub holds otherwise
        self.S = store; self.nmap = dict(nmap); self.fb = fallback; self.xg = None if xg is None else np.asarray(xg, float)
        self.IV = IV
        self.pieces = store.xpieces
        self.m = len(self.pieces)
        self._enc = {}            # (id(C), cell) -> ({canonical: (m,)} , acct) or Refusal
        self.served = {}; self.fell = {}; self.refusals = {}
        self._scal = scalars or {}; self._rates = rates
        self.pure = False         # True: a refusal on a store name raises even with a fallback (kept for other names)
        self.compare = False; self.ratios = {}   # resolution: log10(store / stub) at served (cell, piece), per name
        self.trace = []; self.ntrace = 0   # pass-through record: served (name, cell, piece, value)
        self.label = 'PROVED' if fallback is None else 'FLOAT'
        base = list(fallback.labels) if fallback is not None else []
        self.labels = {k: (fallback.labels[k] if fallback is not None else 'FLOAT') for k in base}
        for k in self.nmap:
            self.labels[k] = 'PROVED' if fallback is None else 'FLOAT'

    def names(self):
        s = set(self.nmap)
        if self.fb is not None:
            s |= set(self.fb.names())
        return sorted(s)

    def _cell_enc(self, C, i):
        """({canonical: (m,) values}, {canonical: [None | Refusal per piece]}) for cell i, or a Refusal for the whole cell"""
        key = (id(C), int(i))
        if key in self._enc:
            return self._enc[key]
        u0, u1, v0, v1 = C.u0[i], C.u1[i], C.v0[i], C.v1[i]
        P = C.dom.polygon(u0, u1, v0, v1)
        try:
            if not P:
                raise SP.Refusal('empty', 'cell outside D^kappa')
            us = [p[0] for p in P]; vs = [p[1] for p in P]
            Q = self.S.from_uv(min(us), max(us), min(vs), max(vs), -1, 1)
            if Q is None:
                raise SP.Refusal('empty', 'cell outside D-bar')
            names = sorted({c for c in self.nmap.values() if c != 'zero'})
            vals, refs, acct = self.S.enclose_parts(names, Q, self.pieces)
            r = (vals, refs)
            for n in names:
                for x in refs[n]:
                    if x is not None:
                        self.refusals[x.kind] = self.refusals.get(x.kind, 0) + 1
        except SP.Refusal as e:
            e.__traceback__ = None
            r = e
            self.refusals[e.kind] = self.refusals.get(e.kind, 0) + len(self.nmap) * self.m
        self._enc[key] = r
        if len(self._enc) > 400000:
            self._enc.clear()
        return r

    def _fb_pieces(self, name, C, ids):
        """the fallback's per-x-node corner values re-read on the store's x pieces (the stub's piecewise-linear
        interpolant in x, constant beyond its end nodes): (n, m) lower and upper"""
        nm, fac = self.fb_alias.get(name, (name, 1.0))
        f = self.fb.corners(nm, C, ids)                   # (n, 4, nx)
        if fac != 1.0:
            f = f * fac
        n, _, nx = f.shape
        lo = np.empty((n, self.m)); hi = np.empty((n, self.m))
        if nx == 1:
            lo[:] = f.min(axis=(1, 2))[:, None]; hi[:] = f.max(axis=(1, 2))[:, None]
            return lo, hi
        xg = self.xg
        for ip, (a, b) in enumerate(self.pieces):
            a, b = float(a), float(b)
            pts = [a, b] + [x for x in xg if a < x < b]
            cols = []
            for p in pts:
                j = np.searchsorted(xg, p)
                if j <= 0: cols.append(f[:, :, 0])
                elif j >= nx: cols.append(f[:, :, -1])
                else:
                    w = (p - xg[j - 1]) / (xg[j] - xg[j - 1])
                    cols.append((1 - w) * f[:, :, j - 1] + w * f[:, :, j])
            V = np.stack(cols, -1)                        # (n, 4, len(pts))
            lo[:, ip] = V.min(axis=(1, 2)); hi[:, ip] = V.max(axis=(1, 2))
        return lo, hi

    def cell(self, name, C, ids):
        IV = self.IV
        ids = list(ids); n = len(ids)
        lo = np.empty((n, self.m)); hi = np.empty((n, self.m))
        if name not in self.nmap:
            if self.fb is None:
                raise SP.Refusal('quantity', '%s is not a store quantity and there is no fallback' % name)
            l_, h_ = self._fb_pieces(name, C, ids)
            self.fell[name] = self.fell.get(name, 0) + n
            return IV(np.nextafter(np.nextafter(l_, -np.inf), -np.inf), np.nextafter(np.nextafter(h_, np.inf), np.inf))
        can = self.nmap[name]
        if can == 'zero':
            return IV(np.zeros((n, self.m)), np.zeros((n, self.m)))
        end = SP.qspec(can)[2]
        miss = np.zeros((n, self.m), bool); newtr = False; t0 = len(self.trace)
        for r_, i in enumerate(ids):
            e = self._cell_enc(C, i)
            if isinstance(e, SP.Refusal):
                if self.fb is None or self.pure:
                    raise e
                miss[r_] = True; continue
            vals, refs = e
            for ip in range(self.m):
                if refs[can][ip] is not None:
                    if self.fb is None or self.pure:
                        raise refs[can][ip]
                    miss[r_, ip] = True; continue
                v = vals[can][ip]
                if end == 'up':
                    hi[r_, ip] = v; lo[r_, ip] = 0.0      # lower end 0: every store quantity read as upper is a norm (>= 0)
                else:
                    lo[r_, ip] = v; hi[r_, ip] = np.inf
                if len(self.trace) < self.ntrace:
                    self.trace.append(dict(name=name, canonical=can, cell=int(i), piece=ip, end=end, value=float(v),
                                           box=[float(C.u0[i]), float(C.u1[i]), float(C.v0[i]), float(C.v1[i])], _row=r_))
                    newtr = True
        ns = int(n * self.m - miss.sum())
        self.served[name] = self.served.get(name, 0) + ns
        if self.compare and self.fb is not None and ns:
            rows_s = np.nonzero((~miss).any(axis=1))[0]
            fl, fh = self._fb_pieces(name, C, [ids[k] for k in rows_s])
            sv = ~miss[rows_s]
            st_ = (hi if end == 'up' else lo)[rows_s][sv]; fb_ = (fh if end == 'up' else fl)[sv]
            with np.errstate(divide='ignore', invalid='ignore'):
                r = np.log10(st_ / fb_)
            lst = self.ratios.setdefault(name, [])
            if sum(len(a) for a in lst) < 400000:
                lst.append(r.astype(np.float32))
        rows = np.nonzero(miss.any(axis=1))[0]
        if len(rows):
            l_, h_ = self._fb_pieces(name, C, [ids[k] for k in rows])
            l_ = np.nextafter(np.nextafter(l_, -np.inf), -np.inf); h_ = np.nextafter(np.nextafter(h_, np.inf), np.inf)
            for j, r_ in enumerate(rows):
                mm = miss[r_]
                lo[r_, mm] = l_[j, mm]; hi[r_, mm] = h_[j, mm]
            self.fell[name] = self.fell.get(name, 0) + int(miss.sum())
        out = IV(lo, hi)
        if newtr:                                       # the value as it stands in the IV handed to the consumer
            for tr in self.trace[t0:]:
                r_ = tr.pop('_row')
                tr['in_iv'] = float((out.hi if tr['end'] == 'up' else out.lo)[r_, tr['piece']])
        return out

    def corners(self, name, C, ids):
        """refinement only (never a bound): the fallback's corners where there is one, else the cell's upper ends"""
        if self.fb is not None:
            return self.fb.corners(name, C, ids)
        iv = self.cell(name, C, ids)
        return np.repeat(iv.hi[:, None, :], 4, axis=1)

    def scalar(self, name):
        if self.fb is not None:
            return self.fb.scalar(name)
        v = self._scal[name]
        return v, 'FLOAT'

    def rates(self):
        if self.fb is not None:
            return self.fb.rates()
        return self._rates[0], self._rates[1], 'FLOAT'

    def account(self):
        d = dict(served_cell_pieces=dict(self.served), fell_back_cell_pieces=dict(self.fell), refusals=dict(self.refusals),
                 cells_asked=len(self._enc), pieces=self.m)
        if self.ratios:
            rs = {}
            for k, lst in self.ratios.items():
                a = np.concatenate(lst); a = a[np.isfinite(a)]
                if len(a):
                    rs[k] = dict(n=int(len(a)), min=float(a.min()), q10=float(np.quantile(a, 0.1)), med=float(np.median(a)),
                                 q90=float(np.quantile(a, 0.9)), max=float(a.max()))
            d['log10_store_over_stub'] = rs
        return d


# ---------------------------------------------------------------------------------- F and W-L2 (PORT-B chart cells)
class ChartLetters:
    """per chart box (t, sigma, x): the store's enclosures of WPF_INPUTS over the box, and the four aleph letters
    from them by wpf.py's formulas; `stub_reader(name)` (wpfrun.ChartStub.reader over the node letters) for refused
    boxes in hybrid mode, or None (pure)"""
    def __init__(self, store, chart, F, mu, N, stub_readers=None, IV=None):
        self.S = store; self.ch = chart; self.F = F; self.mu = mu; self.N = N; self.stub = stub_readers; self.IV = IV
        self._cache = {}
        self.served = {}; self.fell = {}; self.refusals = {}
        self.trace = []; self.ntrace = 0

    GROUPS = {'varpi': ['let:L1', 'let:L2'], 'aleph': ['ax:Maleph'] + ['ax:A_%d_%d' % (i, j) for i in (1, 2, 3) for j in range(i)]}

    def inputs(self, b):
        """the store's enclosures of WPF_INPUTS over the chart box b, and the refusal (or None) of each letter group"""
        Q = self.S.from_chart(self.ch, b[0, 0], b[0, 1], b[1, 0], b[1, 1], b[2, 0], b[2, 1])
        if Q is None:
            raise SP.Refusal('empty', 'chart cell outside D-bar')
        vals, refs, acct = self.S.enclose_parts(WPF_INPUTS, Q)
        inp = {k: float(v[0]) for k, v in vals.items()}
        grp = {}
        for g, ks in self.GROUPS.items():
            bad = [refs[k][0] for k in ks if refs[k][0] is not None]
            grp[g] = bad[0] if bad else None
        return inp, grp

    def letters_from(self, inp, grp=None):
        F, IV, N, mu = self.F, self.IV, self.N, self.mu
        grp = grp or {'varpi': None, 'aleph': None}
        z = lambda x: IV(np.array([0.0]), np.array([x]))
        out = {}
        if grp['aleph'] is None:
            A = [[IV(np.array([0.0]), np.array([0.0]))] * (i + 1) for i in range(N)]
            for i in range(1, N):
                A[i] = [z(inp['ax:A_%d_%d' % (i, j)]) if i <= 3 else z(np.inf) for j in range(i)] + [IV(np.array([0.0]), np.array([0.0]))]
            M = z(inp['ax:Maleph'])
            al = F.alpha_aleph_M(N - 1, mu, M, A)
            a1 = F.family_aleph(mu, M, N - 1, 12 + (N - 3), 43.0, A, alpha_jmu_aleph=al)
            a7 = F.family_aleph(mu, M, N - 1, 12 + 7, 301.0, A, alpha_jmu_aleph=al)
            out.update(alphaA=al, aA1=a1, aA7=a7)
        if grp['varpi'] is None:
            # WPPROV_VARPI_POINT=1 (a measurement, not the default): Lambda_1, Lambda_2 taken as the constants U themselves,
            # so varpi' is varpip at the point (U1, U2) and its lower end is that value's, not 0 (see the report, 5.4)
            zp = (lambda x: IV(np.array([x]), np.array([x]))) if os.environ.get('WPPROV_VARPI_POINT') == '1' else z
            out['varpi'] = F.varpip(mu, zp(inp['let:L1']), zp(inp['let:L2']))
        return {k: (float(np.ravel(v.hi)[0]), float(np.ravel(v.lo)[0])) for k, v in out.items()}

    def block(self, bx):
        key = bx.tobytes()
        if key in self._cache:
            return self._cache[key]
        out = {k: (np.empty(len(bx)), np.empty(len(bx))) for k in ('alphaA', 'aA1', 'aA7', 'varpi')}
        miss = {k: [] for k in out}
        for m, b in enumerate(bx):
            try:
                inp, grp = self.inputs(b)
            except SP.Refusal as e:
                e.__traceback__ = None
                inp, grp = None, {'varpi': e, 'aleph': e}
            for g, r in grp.items():
                if r is not None:
                    self.refusals[r.kind] = self.refusals.get(r.kind, 0) + 1
                    if self.stub is None:
                        raise r
            L = self.letters_from(inp, grp) if inp is not None else {}
            for k in out:
                if k in L:
                    out[k][0][m], out[k][1][m] = L[k]
                    self.served[k] = self.served.get(k, 0) + 1
                    if len(self.trace) < self.ntrace:
                        self.trace.append(dict(letter=k, box=b.tolist(), inputs=inp, value=L[k]))
                else:
                    miss[k].append(m)
        for k, mm in miss.items():
            if mm:
                u, l = self.stub[k](bx[mm])
                out[k][0][mm] = u; out[k][1][mm] = l
                self.fell[k] = self.fell.get(k, 0) + len(mm)
        self._cache = {key: out}
        return out

    def reader(self, name):
        def f(bx):
            o = self.block(np.asarray(bx, float))
            return o[name]
        return f


# ---------------------------------------------------------------------------------- the pass-through check
def passthrough(St2, trace, dom):
    """each traced value as it stood in the IV handed to the consumer, against (i) a fresh Store.enclose (a second Store
    object over the same directory) over the cell's polygon box and piece, and (ii) the max (upper) / min (lower) of the
    meeting leaves' records read from the .npz files with numpy directly.  Returns the list and whether all agree."""
    import os
    out = []
    for tr in trace:
        u0, u1, v0, v1 = tr['box']
        P = dom.polygon(u0, u1, v0, v1)
        Qc = St2.from_uv(min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P), -1, 1)
        pc = St2.xpieces[tr['piece']]
        o, ac = St2.enclose([tr['canonical']], Qc, [pc])
        fresh = float(o[tr['canonical']][0])
        _, kept = St2._kept(Qc)
        req = [k for k in kept if St2.c_ex[k][2][0] <= pc[1] and pc[0] <= St2.c_ex[k][2][1]]
        role, key, end = SP.qspec(tr['canonical'])
        raw = []
        for k in req:
            lev, idx = int(St2.c_lev[k]), int(St2.c_idx[k]); c = int(St2.plans[lev]['chunk'][idx])
            base = os.path.join(St2.run, 'store', 'L%02d' % lev, 'c%05d' % c)
            fn = base + '.npz' if role == 'chunk' else base + '.%s.npz' % (St2.side[role] if role != 'l4' else 'l4')
            Zr = np.load(fn); pos = int(np.nonzero(Zr['id'] == idx)[0][0]); raw.append(float(Zr[key][pos]))
        rawv = max(raw) if end == 'up' else min(raw)
        out.append(dict(name=tr['name'], canonical=tr['canonical'], box=tr['box'], piece=tr['piece'], in_iv=tr['in_iv'],
                        fresh=fresh, raw=rawv, leaves=len(req), same=bool(tr['in_iv'] == fresh == rawv)))
    return out, (all(c['same'] for c in out) if out else None)
