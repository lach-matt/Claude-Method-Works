"""sufix.py (WP-F1): s_u, the scale of u1 for F, one fixed choice for every consumer of C_1^Pi.

The weight (PORT-B's rule, portrun.py fd285353 / 73617f07, the L2 reading used by W):
    u1(p) := s_u(p) ((k + mu k2'(p)) / (mu k2'(p)))^(1/2),    k = k_dir^Lambda (k_dir in entry_pi2's old tables).
Text: lem:tl5-hfpi-c1 (87:10882, "let u1 be a positive continuous function on Dbar"); lem:tl5-hfxi-choices
(87:10307-10318): u1 is used only through its values at single points and the continuity of the functions formed from it;
any function fixed before the constants are evaluated, continuous on Dbar and positive is admissible.  Both forms below
are such functions, and the rule's second factor is PORT-B's (continuous, positive, enclosed per cover cell by PORT-B).

Forms (a choice file, JSON; its sha256 is recorded by every run that reads it):
  {"form": "const", "value": c}
        s_u(p) = c.
  {"form": "seam", "s_seam": a, "s_off": b, "band": w, "scale": [st, ss, sx], "boxes": [[[t0,t1],[s0,s1],[x0,x1]], ...]}
        s_u(p) = a + (b - a) min(1, d(p)/w),   d(p) = min_j max_k |p_k - B_jk| / scale_k
        (the L-infinity distance, in units of the scale, from the chart point p = (t, sigma, x) to the union of the closed
        boxes B_j, the seam cells).  d is 1-Lipschitz, so s_u is continuous on Dbar; its values lie between a and b, so it
        is positive when a, b > 0.  On the seam boxes s_u = a; at distance >= w from them s_u = b; linear in d between.

Enclosure over a CLOSED chart cell C (the reader's check: max and min over the closed cell, outward-rounded):
  d_min(C) = min_j max_k gap_k(C, B_j)        exact minimum of d over C (gap_k = max(0, b0 - c1, c0 - b1)/scale_k);
  d_max(C) <= min_j max_k far_k(C, B_j)       an upper bound of d over C (far_k = max(0, b0 - c0, c1 - b1)/scale_k);
  s_u is monotone in d, so [f(d_min), f(d_max)] (or reversed when b < a) contains s_u(C); one outward step each end.

Hook points (install()):
  portrun.EntryPi3._scan(self, I, kd_u, e7) -> the choice's nominal value as a SuVal (a float carrying the spec):
        replaces PORT-B's float scan of the bracket maximum (k_dir^Lambda in the u1 rule: su2, the L2 forms).
  portrun.EntryPi3._u1(self, I, kd, su) -> (u1 upper, u1^-1 upper) per cover cell: when su is a SuVal of the seam form,
        s_u's per-cell range over I['_bx'] (the cover boxes, wpfrun.EntryAleph.face_terms) replaces the number; a plain
        float, or a SuVal of the const form, goes through PORT-B's own _u1 unchanged (bit-identical).
  entry_pi2.EntryPi.__init__(..., su=): the old tables (k_dir in the u1 rule; not read by W, k_rec^Pi or C_(1,rho)^Pi)
        are given su = nominal (const form: the same number; seam form: s_off, documented, those tables are diagnostics).
"""
import sys, os, hashlib, json, math
import numpy as np

UR = 2.0 ** -53


class SuVal(float):
    """a float (the nominal value, printed by PORT-B's log lines) that carries the spec"""
    def __new__(cls, v, spec):
        o = float.__new__(cls, v); o.spec = spec
        return o


class SuSpec:
    def __init__(self, d, sha256=None, path=None):
        self.d = dict(d); self.form = d['form']; self.sha256 = sha256; self.path = path
        if self.form == 'const':
            self.value = float(d['value']); assert self.value > 0
            self.nominal = self.value
        elif self.form == 'seam':
            self.a, self.b, self.w = float(d['s_seam']), float(d['s_off']), float(d['band'])
            assert self.a > 0 and self.b > 0 and self.w > 0
            self.sc = np.asarray(d['scale'], float); assert self.sc.shape == (3,) and np.all(self.sc > 0)
            self.B = np.asarray(d['boxes'], float).reshape(-1, 3, 2)
            assert len(self.B) > 0 and np.all(self.B[:, :, 0] <= self.B[:, :, 1])
            self.nominal = self.b
        else:
            raise ValueError('unknown form %r' % self.form)

    # ---- the function at points (float) and its enclosure over closed cells (outward-rounded)
    def f_of_d(self, d):
        return self.a + (self.b - self.a) * np.minimum(1.0, np.asarray(d, float) / self.w)

    def d_at(self, pts):
        """d(p) for points (n, 3), float"""
        p = np.asarray(pts, float)[:, None, :]
        lo, hi = self.B[None, :, :, 0], self.B[None, :, :, 1]
        g = np.maximum(0.0, np.maximum(lo - p, p - hi)) / self.sc[None, None, :]
        return g.max(axis=2).min(axis=1)

    def at(self, pts):
        if self.form == 'const':
            return np.full(len(pts), self.value)
        return self.f_of_d(self.d_at(pts))

    def cell_range(self, bx, chunk=2048):
        """(lo, hi) per closed chart box bx (n, 3, 2): lo <= s_u(p) <= hi for every p in the box"""
        bx = np.asarray(bx, float); n = len(bx)
        if self.form == 'const':
            return np.full(n, self.value), np.full(n, self.value)
        dmin = np.empty(n); dmax = np.empty(n)
        lo_, hi_ = self.B[None, :, :, 0], self.B[None, :, :, 1]
        for a in range(0, n, chunk):
            c = bx[a:a + chunk]; c0, c1 = c[:, None, :, 0], c[:, None, :, 1]
            gap = np.maximum(0.0, np.maximum(lo_ - c1, c0 - hi_)) / self.sc[None, None, :]
            far = np.maximum(0.0, np.maximum(lo_ - c0, c1 - hi_)) / self.sc[None, None, :]
            dmin[a:a + chunk] = gap.max(axis=2).min(axis=1)
            dmax[a:a + chunk] = far.max(axis=2).min(axis=1)
        # outward: d_min down, d_max up (relative steps), then f, then an absolute step of 16 u max(a, b) each way
        # (R-WP-F1: a relative step does not cover a + (b - a) m when b < a, where the sum cancels; every operation's
        # error is at most u times a quantity <= max(a, b), four operations)
        dmin = np.maximum(dmin * (1 - 4 * UR), 0.0); dmax = dmax * (1 + 4 * UR)
        f1, f2 = self.f_of_d(dmin), self.f_of_d(dmax)
        e = 16 * UR * max(self.a, self.b)
        lo = np.minimum(f1, f2) - e; hi = np.maximum(f1, f2) + e
        assert np.all(lo > 0), 's_u enclosure not positive'
        return lo, hi

    def info(self):
        o = dict(form=self.form, sha256=self.sha256, path=self.path, nominal=self.nominal)
        if self.form == 'seam':
            o.update(s_seam=self.a, s_off=self.b, band=self.w, scale=self.sc.tolist(), n_boxes=int(len(self.B)))
        else:
            o.update(value=self.value)
        return o


def write(d, path):
    """write a choice file canonically and return its sha256 (the file's own bytes).  R-WP-F1: refuses an existing
    target or .sha256 (no pass overwrites another) and any path that is not a new regular file in an existing directory
    (a test call of choose with /dev/null once wrote /dev/null.sha256); writes through a temporary name and a rename."""
    path = os.path.abspath(path)
    for f in (path, path + '.sha256'):
        if os.path.lexists(f):
            raise ValueError('REFUSED: %s exists' % f)
    if not os.path.isdir(os.path.dirname(path)):
        raise ValueError('REFUSED: no directory for %s' % path)
    s = json.dumps(d, sort_keys=True, indent=0, default=float).encode()
    h = hashlib.sha256(s).hexdigest()
    for f, b in ((path, s), (path + '.sha256', ('%s  %s\n' % (h, os.path.basename(path))).encode())):
        t = f + '.tmp%d' % os.getpid()
        with open(t, 'xb') as fo:
            fo.write(b)
        os.rename(t, f)
    return h


def load(path, expect_sha256=None):
    b = open(path, 'rb').read(); h = hashlib.sha256(b).hexdigest()
    if expect_sha256 is not None and h != expect_sha256:
        raise ValueError('s_u choice file %s has sha256 %s, expected %s' % (path, h, expect_sha256))
    return SuSpec(json.loads(b.decode()), sha256=h, path=path)


def from_dict(d):
    return SuSpec(d, sha256=hashlib.sha256(json.dumps(d, sort_keys=True, indent=0, default=float).encode()).hexdigest())


_ORIG = {}      # id(PR) -> PORT-B's two methods as found at the first install on that module


def install(spec, PR):
    """patch portrun.EntryPi3 (module PR) at the two hook points; returns the SuVal the scan will return.
    The patch is on the class: every EntryPi3 (and subclass: EntryAleph, W-L2's EntryW) in this process takes it until
    uninstall(PR).  R-WP-F1: the originals are kept per module; a method that is neither PORT-B's nor one of ours (another
    tool's patch) is refused rather than captured; use `installed` (a context manager) to restore on exceptions."""
    o = _ORIG.get(id(PR))
    # a subclass loaded in this process that defines its own _u1 or _scan would bypass the class patch silently
    def subs(c):
        for k in c.__subclasses__():
            yield k; yield from subs(k)
    for k in subs(PR.EntryPi3):
        for nm in ('_u1', '_scan'):
            if nm in k.__dict__:
                raise RuntimeError('sufix: %s.%s overrides the hook point; refusing (it would bypass the choice)' % (k.__qualname__, nm))
    if o is None:
        for nm in ('_u1', '_scan'):
            f = getattr(PR.EntryPi3, nm)
            if getattr(f, '_sufix', False):
                raise RuntimeError('sufix: %s is patched but its original was not kept' % nm)
            if getattr(f, '__module__', None) != PR.__name__:
                raise RuntimeError('sufix: EntryPi3.%s is not PORT-B own code (module %r); refusing to capture it'
                                   % (nm, getattr(f, '__module__', None)))
        o = _ORIG[id(PR)] = dict(u1=PR.EntryPi3._u1, scan=PR.EntryPi3._scan)
    else:
        for nm, k in (('_u1', 'u1'), ('_scan', 'scan')):
            cur = getattr(PR.EntryPi3, nm)
            if cur is not o[k] and not getattr(cur, '_sufix', False):
                raise RuntimeError('sufix: EntryPi3.%s was patched by another tool; refusing to install over it' % nm)
    u1_0 = o['u1']
    sv = SuVal(spec.nominal, spec)

    def _u1(self, I, kd, su):
        sp = getattr(su, 'spec', None)
        if sp is None or sp.form == 'const':
            return u1_0(self, I, kd, float(su))
        lo, hi = sp.cell_range(I['_bx'])
        mu = self.mu_up
        rat_up = rup((kd[0] + mu * I['k2p'][0]) / rdn(mu * I['k2p'][1]), 4)
        rat_lo = rdn((kd[1] + mu * (1 - 2 * UR) * I['k2p'][1]) / rup(mu * I['k2p'][0]), 4)
        return rup(hi * np.sqrt(rat_up), 2), rup(1.0 / (lo * np.sqrt(rat_lo)), 2)

    def _scan(self, I, kd_u, e7):
        return sv

    _u1._sufix = _scan._sufix = True
    PR.EntryPi3._u1 = _u1; PR.EntryPi3._scan = _scan
    return sv


def uninstall(PR):
    o = _ORIG.get(id(PR))
    if o is not None:
        PR.EntryPi3._u1 = o['u1']; PR.EntryPi3._scan = o['scan']


class installed:
    """with installed(spec, PR): ...   (install, and uninstall on leaving, also on an exception)"""
    def __init__(self, spec, PR): self.spec, self.PR = spec, PR
    def __enter__(self): return install(self.spec, self.PR)
    def __exit__(self, *e): uninstall(self.PR); return False


def rup(x, k=4): return np.asarray(x, float) * (1 + k * UR) + 1e-300            # as entry_pi2.rup
def rdn(x, k=4): return np.maximum(np.asarray(x, float) * (1 - k * UR) - 1e-300, 0.0)


# ------------------------------------------------------------------ selftest (no provider needed)
def selftest(seed=7, n=20000):
    rng = np.random.default_rng(seed); out = {}
    B = [[[-0.56, -0.54], [-0.0625, 0.125], [-0.25, 0.25]], [[0.10, 0.12], [0.5, 0.5625], [0.0, 0.25]]]
    sp = from_dict(dict(form='seam', s_seam=0.125, s_off=2.0, band=2.0, scale=[0.0153, 0.0625, 0.25], boxes=B))
    # random closed cells of varied size near and away from the seam
    c = rng.uniform([-1, -1, -1], [1, 1, 1], (n, 3)); w = rng.uniform(0, 1, (n, 3)) * np.array([0.05, 0.2, 0.5])
    c[: n // 2] = rng.uniform([-0.6, -0.2, -0.5], [-0.5, 0.3, 0.5], (n // 2, 3))
    bx = np.stack([c, c + w], axis=2)
    lo, hi = sp.cell_range(bx)
    # sample points in each cell: every sample inside [lo, hi]
    m = 16; t = rng.uniform(0, 1, (n, m, 3)); pts = bx[:, None, :, 0] + t * (bx[:, None, :, 1] - bx[:, None, :, 0])
    corners = np.array([[(i >> k) & 1 for k in range(3)] for i in range(8)], float)
    pc = bx[:, None, :, 0] + corners[None] * (bx[:, None, :, 1] - bx[:, None, :, 0])
    allp = np.concatenate([pts, pc], axis=1).reshape(-1, 3)
    v = sp.at(allp).reshape(n, m + 8)
    out['enclosure_ok'] = bool(np.all((v >= lo[:, None]) & (v <= hi[:, None])))
    out['positive'] = bool(np.all(lo > 0))
    # values: on the seam a, far away b; continuity: |s(p) - s(q)| <= |b - a|/w * d_inf(p, q)/scale
    out['on_seam'] = float(sp.at(np.array([[-0.55, 0.0, 0.0]]))[0]); out['far'] = float(sp.at(np.array([[0.9, -0.9, -0.9]]))[0])
    p = rng.uniform(-1, 1, (n, 3)); q = p + rng.normal(0, 1e-3, (n, 3))
    lip = np.abs(sp.at(p) - sp.at(q)) / (np.max(np.abs(p - q) / sp.sc, axis=1) + 1e-300)
    out['lipschitz_max'] = float(lip.max()); out['lipschitz_bound'] = abs(sp.b - sp.a) / sp.w
    out['continuity_ok'] = bool(lip.max() <= out['lipschitz_bound'] * (1 + 1e-9))
    # negative control: the enclosure read at the cell centre only (no max/min over the cell) must be caught
    ctr = 0.5 * (bx[:, :, 0] + bx[:, :, 1]); vc = sp.at(ctr)
    out['control_centre_caught'] = bool(np.any((v < vc[:, None]) | (v > vc[:, None])))
    # R-WP-F1: the outward rounding, against exact rationals: f at the exact d_min and d_max of each cell (the true
    # range of s_u over the cell lies between them) must lie in [lo, hi]; both directions b > a and b < a.  Without the
    # outward steps some cells fail (floating f(d) and the exact one differ by an ulp either way).
    from fractions import Fraction as Fr
    def exact_ok(sp_, cells):
        lo_, hi_ = sp_.cell_range(cells); bad = 0
        A, Bv, W = Fr(sp_.a), Fr(sp_.b), Fr(sp_.w)
        for i, c in enumerate(cells):
            gmin, gmax = [], []
            for B_ in sp_.B:
                gm = [max(Fr(0), Fr(float(B_[k, 0])) - Fr(float(c[k, 1])), Fr(float(c[k, 0])) - Fr(float(B_[k, 1]))) / Fr(float(sp_.sc[k])) for k in range(3)]
                gx = [max(Fr(0), Fr(float(B_[k, 0])) - Fr(float(c[k, 0])), Fr(float(c[k, 1])) - Fr(float(B_[k, 1]))) / Fr(float(sp_.sc[k])) for k in range(3)]
                gmin.append(max(gm)); gmax.append(max(gx))
            vals = [A + (Bv - A) * min(Fr(1), d / W) for d in (min(gmin), min(gmax))]
            if not (Fr(float(lo_[i])) <= min(vals) and max(vals) <= Fr(float(hi_[i]))): bad += 1
        return bad
    sub = bx[rng.choice(n, 3000, replace=False)]
    spr = from_dict(dict(form='seam', s_seam=2.0, s_off=0.125, band=2.0, scale=[0.0153, 0.0625, 0.25], boxes=B))
    out['rounding_exact_bad'] = [exact_ok(sp, sub), exact_ok(spr, sub)]
    out['rounding_ok'] = out['rounding_exact_bad'] == [0, 0]
    # const form: exact
    spc = from_dict(dict(form='const', value=2.0)); l2, h2 = spc.cell_range(bx[:5])
    out['const_ok'] = bool(np.all(l2 == 2.0) and np.all(h2 == 2.0))
    out['pass'] = bool(out['enclosure_ok'] and out['positive'] and out['continuity_ok'] and out['control_centre_caught']
                       and out['const_ok'] and out['on_seam'] == 0.125 and out['far'] == 2.0 and out['rounding_ok'])
    return out


def choose(scan_jsonl, out, note='', allow_hybrid=False):
    """the first form: the constant 2^k with the least W in a wscan.py result file (every candidate's W is a valid bound
    for its own fixed u1, so the least of them is one); writes the choice file with its provenance, returns its sha256.
    Refuses if the lines disagree on the store digest, s1 or the provider md5s."""
    rows = [json.loads(l) for l in open(scan_jsonl) if l.strip()]
    keys = lambda r: (json.dumps(r.get('store_digest'), sort_keys=True), r.get('s1'), json.dumps(r.get('provider_md5'), sort_keys=True))
    if len(set(keys(r) for r in rows)) != 1:
        raise ValueError('scan lines disagree on store digest, s1 or provider md5s')
    cs = [r for r in rows if r['cand'] not in ('auto', 'seam', 'choice')]
    # R-WP-F1: a production choice needs the whole set 2^-6..2^12, a complete store (digest, nothing incomplete) and the
    # store's letters with no stub fallback (every aleph letter PROVED: WPPROV_PURE=1); --allow-hybrid for measurements
    want = sorted(2.0 ** k for k in range(-6, 13))
    if sorted(float(r['su2']) for r in cs) != want:
        raise ValueError('REFUSED: the constants scanned are not exactly 2^-6..2^12')
    sd = rows[0].get('store_digest') or {}
    if not sd.get('digest') or sd.get('incomplete', 1) != 0:
        raise ValueError('REFUSED: no store digest, or incomplete files in it: %r' % (sd,))
    if not allow_hybrid:
        st_ = [r.get('prov_status') or {} for r in rows]
        if not all(all(s_.get(k) == 'PROVED' for k in ('alphaA', 'aA1', 'aA7', 'varpi')) for s_ in st_):
            raise ValueError('REFUSED: the scan read stub letters (not WPPROV_PURE=1) or does not record its letters status')
    b = min(cs, key=lambda r: r['W'])
    d = dict(form='const', value=float(b['su2']), chosen_by='sufix.choose: least W over %d constants of %s' % (len(cs), scan_jsonl),
             W=b['W'], log10W=b['log10W'], store=b.get('store'), store_digest=(b.get('store_digest') or {}).get('digest'),
             provider_code_md5=(b.get('provider_md5') or {}).get('code.md5'), s1=b.get('s1'), note=note,
             scan_code_md5={k: (b.get('provider_md5') or {}).get(k) for k in ('wscan.py', 'sufix.py', 'storeprov.py')})
    return write(d, out)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'choose':
        ah = '--allow-hybrid' in sys.argv
        print(choose(sys.argv[2], sys.argv[3], ' '.join(x for x in sys.argv[4:] if x != '--allow-hybrid'), allow_hybrid=ah))
    else:
        r_ = selftest(); print(json.dumps(r_, indent=1)); sys.exit(0 if r_['pass'] else 1)     # R-WP-F1: exit 1 on failure
