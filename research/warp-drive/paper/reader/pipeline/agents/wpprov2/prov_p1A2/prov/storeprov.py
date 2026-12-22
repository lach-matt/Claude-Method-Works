"""WP-PROV: the provider between the jets-pass store (wpd.py's run directory) and the consumers E, F, G, H.

Given a store directory (complete or partial) and a consumer's cell (a box in the consumer's own coordinates), it returns
the enclosure of each input over that box: the largest upper end (smallest lower end) over the store LEAVES whose closed
box meets the box, after the box is mapped outward into the store's coordinates. It refuses (raises Refusal) when that
cannot be done soundly: a meeting leaf whose chunk or sidecar is missing or damaged, a part of the box that no leaf
covers, a record flagged interior at a leaf, a module md5 outside the accepted set, a checksum that does not match, a
sidecar not bound to its chunk, a store config not of the expected case, a quantity missing or infinite at a leaf.

Coordinates. Everything is compared in one exact space per store, (xi, v, x), with
    u = A sinh(xi) - 1,  xi = m_e + h_e t,  v = mv_e + hv_e s     (element e; production: A = 1/500 exactly and
                                                                 m, h, mv, hv the element box's exact centre and
                                                                 half-widths, prodbg.Case; provisional: one element,
                                                                 the global chart cells.CHART with its binary64 a, xa, h)
The store's cells are (t, s, x) boxes on the 2^-24 grid, so a leaf's (xi, v, x) box is exact (Fractions). A consumer box
is mapped OUTWARD: u -> xi = asinh((u + 1)/A) in arb (python-flint) at 200 bits, the lower end taken from the lower end
of the ball and the upper from the upper, both exact dyadic Fractions. v and x map exactly.

Why the result encloses the input over the box (the proof, section 3 of WP-PROV.md):
  (T) Tiling, verified once per store from the level plans alone: each element's level-0 cells are an exact product
      grid over a rectangle R_e (cells absent from the grid are HOLES); each refined cell's children are exactly cells
      of its wpd.bisect (absent children are HOLES); a cell is refined at most once. So leaves and holes of e are
      closed boxes whose union is R_e.
  (Q) For a box Q (outward image of the consumer's cell, clipped to D-bar = [-10, u*] x [1/2, 7/2]) every point p of
      Q with p in D^kappa lies in some R_e (checked exactly by box subtraction; a remainder not provably outside
      D^kappa is a refusal), hence in a leaf or hole c whose closed box meets Q. A cell c is dropped only when c cap Q
      is proved outside D^kappa (its lower-left (u, v) corner has tau_1 > u* or tau_2 > 7/2 in exact/arb arithmetic;
      tau_1, tau_2 increase in u and v); so c cap Q contains p and c is kept. A kept hole is a refusal. A kept leaf's
      record is read; its stored upper end bounds the input over c (the producing package's claim), so the maximum
      over kept leaves bounds it at p. Lower ends symmetrically.
  Nothing outside this argument is used: the plans' may/sure flags are not trusted, interior cells are never read.
"""
import os, io, json, hashlib, math
from fractions import Fraction as Fr
import numpy as np
from flint import arb, ctx

ctx.prec = 200
G24 = 2.0 ** -24
KAP = Fr(1, 100); KAPP = Fr(1, 100); HALF = Fr(1, 2); UMIN = Fr(-10); VSTAR = Fr(7, 2)

# ------------------------------------------------------------------------------------------- what is accepted
# module md5s of the sidecars, by role (the brief's accepted set); the first listed is preferred
ACCEPT = {
    'cpl': ['2d86d7ddae457d524ffc2a8708bc6b09'],                                  # cplmod (WP-CPL, R-WP-CPL)
    'cpf': ['c097ac5a65143d1109d0bce12a11d4bf', '58dc59e4080d7b688c0b69b41508a13d'],  # cpfmod2 (gf), cpfmod fallback
    'ax': ['f99b623619acc2a2b02d8f0e7ea0701b'],                                   # axmod (WP-AX, R-WP-AX)
    'l4_wpd': ['042da6c7cdcf7400e995ce37e05b01c0'],                               # wpd.py with WP-L4's install
    'l4_letters6': ['82e9bb8c5ded60f7282f8f649915e53c'],                          # WP-L4's letters6.py
    'cf_phic': ['1871c3b7', '22124672fdf976e7f4e34412b41f5f84'],                  # fast phic (prefix as recorded) or code/phic.py
    'cf_mu': {'1A': '1e-05'},                                                     # R-WP-PROV: the case mu of the C_f records
}
# the case digests: background = 'prod:' + sha256(case.txt) (case_dir/digests.txt 'case sha256'), param_digest = the
# run configuration's digest (prodbg.parse_cfg). p1A's from S/prodprep/run_s1A/out/digests.txt and p1A's config.json.
EXPECT = {
    '1A': dict(background='prod:51bac7e8da23544268f2415448d5a0ff34828dcd1bb3bb6f467b96a3b2d235d3',
               param_digest='e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13', label='production (1, D_A)'),
}
# the pilot stores' backgrounds (NOT the production case): accepted only when named explicitly
PILOT_EXPECT = {
    'tB2': dict(background='prod:7e3031563bce9558462c30329dfc332f3e24cb2069d0ca8a9807a4ffc3f0884f',
                param_digest='1d280788290fb734919526229db07e1898c907ee7a92201c0637954d2054fc20',
                label="tB2's reduced test background (WP-D's pilot), not the production case"),
}

# WP-PROV2 (m9): the engine that wrote each record, bound per background.  For p1A's background a letters chunk is
# accepted when its meta names wpd.py 15288c29 or 042da6c7 together with gffix 1e5294a6 (WP-GF's fix installed), or
# wpd.py 1477e3e6 (v1, before the fix) only at level 0, not a copy listed in RUN/superseded_gf/superseded.tsv, and only
# if every one of its cells has no residue neighbour in WP-GF's census d5_residue.npz (gffix.residue_cells, md5 pinned;
# gffix changes nothing on a residue-free cell, WP-GF section 4.3).  A sub-box of a residue cell is a residue cell and
# residue can appear on sub-boxes, so a v1 chunk at level >= 1 has no census and is refused.  The chunk's engine record
# must be the run's (config.json 'engine').  Sidecars (cpl, cpf, ax), L4 and C_f records must carry gf_md5 1e5294a6.
# A gphi record is accepted with WP-GF's 'gf' block (gffix 1e5294a6), or without it only for an element whose G^Phi
# cover has no residue cell in the census (element (1, 1)).  Other backgrounds (the pilots, named only explicitly):
# the engine is reported per record, not bound (no WP-GF analysis exists for them).
WPD_V1 = '1477e3e67e2d9cec31da0fd2adf4995b'
WPD_GF = ['15288c29076a7b9c0b2d9ab6a8e4c9fb', '042da6c7cdcf7400e995ce37e05b01c0']
GFFIX = ['1e5294a6cd539fb42718318bf71e1f88']
ENGINE = {
    'prod:51bac7e8da23544268f2415448d5a0ff34828dcd1bb3bb6f467b96a3b2d235d3': dict(
        label="p1A: WP-GF's rule", wpd_gf=WPD_GF, gf=GFFIX, wpd_v1=[WPD_V1],
        census='d5_residue.npz', census_md5='ab1e3bc710247c8bbdba3cbc11670da2',
        census_plan_sha256='4202f8bfc4ef3b14113d1363a5a00e91c3890c58df943f0660ad7d0793071b26',   # p1A levels/L00.npz
        superseded=os.path.join('superseded_gf', 'superseded.tsv')),
}
VENDOR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'vendor')

# production layouts (prodbg.py LAYOUTS, VLAY; R-PHI-G's fixed copy, md5 0cb8e30e): element boxes in (xi, v)
LAYOUTS = {
    '1A': [(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))],
    '2A': [(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))],
    '2S': [(Fr(-1821, 200), Fr(-827, 125)), (Fr(-1421, 200), Fr(-4473, 1000))],
    '1S': [(Fr(-1821, 200), Fr(-7447, 1000)), (Fr(-7777, 1000), Fr(-5943, 1000)), (Fr(-6273, 1000), Fr(-4517, 1000))],
}
VLAY = [(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))]
A_Q = Fr(1, 500)

# ------------------------------------------------------------------------------------------- the quantities
LETTERS = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
LOWER_PREFIX = ('T_lo', 'lamM_lo', 'Eo_', 'Ei_')        # cplmod.LOWER: lower ends (max-intersected); every other is upper


def qspec(name):
    """canonical quantity name -> (role, key in the record, end).  Canonical names:
       'let:<L1..H2>' (chunk letters), 'let:k3_<case>' (stored k3 at the case constants), 'l4:<L4|LR4|L4x>',
       'cpl:<key>', 'cpf:<key>', 'ax:<key>' (sidecar keys as written)."""
    role, key = name.split(':', 1)
    if role == 'let':
        return 'chunk', key, 'up'
    if role in ('cpl', 'cpf', 'ax', 'l4'):
        return role, key, ('lo' if key.startswith(LOWER_PREFIX) else 'up')
    raise KeyError(name)


class Refusal(Exception):
    KINDS = ('config', 'plan', 'checksum', 'md5', 'binding', 'missing-leaf', 'gap', 'interior', 'quantity', 'empty',
             'engine')

    def __init__(self, kind, msg):
        assert kind in self.KINDS, kind
        self.kind = kind; self.msg = msg
        Exception.__init__(self, '%s: %s' % (kind, msg))


# ------------------------------------------------------------------------------------------- exact helpers
def sha256f(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def checked(fn):
    """the file and its .sha256 exist and the file's sha256 is the .sha256's first token; returns the sha256"""
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return None
    want = open(fn + '.sha256').read().split()
    got = sha256f(fn)
    return got if (want and want[0] == got) else False


def load_checked(fn):
    """R-WP-PROV: (sha256, npz) from ONE read of the file, so the bytes hashed are the bytes loaded (no window between
    the checksum and np.load).  sha256 is None (no .sha256) or False (mismatch); the npz is None unless they agree."""
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return None, None
    want = open(fn + '.sha256').read().split()
    with open(fn, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if not (want and want[0] == got):
        return False, None
    return got, np.load(io.BytesIO(data), allow_pickle=False)


def aq(q):
    q = Fr(q)
    return arb(q.numerator) / q.denominator


def arf_fr(x):
    m, e = x.man_exp()
    m, e = int(m), int(e)
    return Fr(m * 2 ** e) if e >= 0 else Fr(m, 2 ** (-e))


def lo_fr(x):
    return arf_fr(x.lower())


def hi_fr(x):
    return arf_fr(x.upper())


def fdn(q):
    """the largest binary64 <= q"""
    f = float(q)
    return f if Fr(f) <= q else math.nextafter(f, -math.inf)


def fup(q):
    f = float(q)
    return f if Fr(f) >= q else math.nextafter(f, math.inf)


def snap_mid(lo, hi):
    """wpd.snap_mid, verbatim"""
    m = math.floor(0.5 * (lo + hi) / G24) * G24
    assert lo < m < hi
    return m


def bisect8(b):
    """wpd.bisect for one box: its 8 children"""
    mids = [snap_mid(b[a, 0], b[a, 1]) for a in range(3)]
    out = []
    for bits in range(8):
        c = b.copy()
        for a in range(3):
            if (bits >> a) & 1: c[a, 0] = mids[a]
            else: c[a, 1] = mids[a]
        out.append(c)
    return out


def box_sub(P, R):
    """P minus R for closed boxes given as lists of (lo, hi) Fractions per axis: a list of boxes whose union contains
    the closure of P \\ R (and lies in P). Exact."""
    for a in range(len(P)):
        if R[a][1] < P[a][0] or R[a][0] > P[a][1]:
            return [P]
    out = []; cur = list(P)
    for a in range(len(P)):
        lo, hi = cur[a]
        if R[a][0] > lo:
            q = list(cur); q[a] = (lo, R[a][0]); out.append(q)
        if R[a][1] < hi:
            q = list(cur); q[a] = (R[a][1], hi); out.append(q)
        cur[a] = (max(lo, R[a][0]), min(hi, R[a][1]))
    return out


# ------------------------------------------------------------------------------------------- the store
class Store:
    def __init__(self, run, case='1A', expect=None, accept=None, log=None):
        self.run = os.path.abspath(run); self.case = case
        self.log = log or (lambda s: None)
        self.accept = dict(ACCEPT, **(accept or {}))
        cfn = os.path.join(self.run, 'config.json')
        if not os.path.exists(cfn):
            raise Refusal('config', 'no config.json in %s' % self.run)
        cfg = json.load(open(cfn)); self.cfg = cfg
        exp = expect if expect is not None else EXPECT.get(case)
        if exp is None:
            raise Refusal('config', 'no expected digest for case %s' % case)
        if cfg.get('background') != exp['background'] or cfg.get('param_digest') != exp['param_digest']:
            raise Refusal('config', 'store config of background %s / parameter digest %s, expected %s / %s' % (
                cfg.get('background'), cfg.get('param_digest'), exp['background'], exp['param_digest']))
        self.about = exp.get('label', '')
        if case not in cfg.get('cases', [cfg.get('case')]):
            raise Refusal('config', 'case %s not among the store\'s cases %s' % (case, cfg.get('cases')))
        self.ustar = Fr(-2) if case[1] == 'A' else Fr(-11, 10)
        self.mode = cfg['mode']
        self._elements()
        self._plans()
        self._structure()
        self._roles()
        self._engine_init()
        self.vals = {}           # (lev, canonical name) -> array over the plan (nan = not read)
        self.state = {}          # (lev, chunk, role) -> True | Refusal
        self.csha = {}           # (lev, chunk) -> sha256
        self.cids = {}           # (lev, chunk) -> the ids of the chunk bytes that were hashed (R-WP-PROV)
        self.read_log = []

    # ---- geometry
    def _elements(self):
        self.E = {}
        if self.mode == 'prod':
            lay = LAYOUTS[self.cfg['layout']]
            for i, (xl, xh) in enumerate(lay, 1):
                for j, (vl, vh) in enumerate(VLAY, 1):
                    self.E[(i, j)] = dict(A=A_Q, m=(xl + xh) / 2, h=(xh - xl) / 2, mv=(vl + vh) / 2, hv=(vh - vl) / 2)
        else:
            a = 1.0 / 500                                    # g0/sources.A_CH; cells.CHART = Chart(-10, -1.1, 0.5, 3.5)
            xa, xb = np.arcsinh((-10.0 + 1) / a), np.arcsinh((-1.1 + 1) / a)
            h = (xb - xa) / 2
            self.E[(0, 0)] = dict(A=Fr(a), m=Fr(float(xa)) + Fr(float(h)), h=Fr(float(h)), mv=Fr(2), hv=Fr(3, 2))

    def xi_of_t(self, e, t):
        E = self.E[e]
        return E['m'] + E['h'] * Fr(float(t))

    def v_of_s(self, e, s):
        E = self.E[e]
        return E['mv'] + E['hv'] * Fr(float(s))

    def A(self):
        As = {E['A'] for E in self.E.values()}
        assert len(As) == 1
        return As.pop()

    # ---- plans
    def _plans(self):
        self.plans = []; l = 0
        while True:
            fn = os.path.join(self.run, 'levels', 'L%02d.npz' % l)
            if not os.path.exists(fn):
                break
            c, Zp = load_checked(fn)
            if not c:
                raise Refusal('checksum', 'level plan %s fails its checksum' % fn)
            P = dict(Zp)
            if 'plev' not in P:
                P['plev'] = np.where(P['parent'] >= 0, l - 1, -1).astype(np.int64)
            self.plans.append(P); l += 1
        if not self.plans:
            raise Refusal('plan', 'no level plan')

    def _structure(self):
        """(T): level 0 a product grid per element, every refined cell's children cells of its bisection, refined
        once; leaves and holes recorded"""
        P0 = self.plans[0]
        if np.any(P0['parent'] >= 0):
            raise Refusal('plan', 'a level-0 cell has a parent')
        cells = []                                  # (kind, lev, idx, elem, box): kind 0 leaf, 1 hole
        refined = [np.zeros(len(P['box']), bool) for P in self.plans]
        self.R = {}; xgrid = None
        for e in sorted({tuple(x) for x in P0['elem'].tolist()}):
            if e not in self.E:
                raise Refusal('plan', 'element %s not in the layout' % (e,))
            idx = np.nonzero(np.all(P0['elem'] == np.array(e), axis=1))[0]
            B = P0['box'][idx]
            axes = []
            for a in range(3):
                iv = sorted({(float(b[a, 0]), float(b[a, 1])) for b in B})
                for k in range(len(iv) - 1):
                    if iv[k][1] != iv[k + 1][0]:
                        raise Refusal('plan', 'element %s level 0: axis %d intervals not contiguous' % (e, a))
                if any(lo >= hi for lo, hi in iv):
                    raise Refusal('plan', 'element %s level 0: empty interval' % (e,))
                axes.append(iv)
            have = {}
            for k, b in zip(idx, B):
                key = tuple((float(b[a, 0]), float(b[a, 1])) for a in range(3))
                if key in have:
                    raise Refusal('plan', 'element %s level 0: a cell twice' % (e,))
                have[key] = k
            for it in axes[0]:
                for js in axes[1]:
                    for kx in axes[2]:
                        key = (it, js, kx)
                        if key not in have:
                            cells.append((1, 0, -1, e, np.array(key, float)))
            self.R[e] = tuple((axes[a][0][0], axes[a][-1][1]) for a in range(3))
            xg = tuple(axes[2])
            if xgrid is None: xgrid = xg
            elif xgrid != xg: raise Refusal('plan', 'elements differ in their level-0 x grid')
        self.xpieces = [(Fr(lo), Fr(hi)) for lo, hi in xgrid]
        for l in range(1, len(self.plans)):
            P = self.plans[l]
            groups = {}
            for k in range(len(P['box'])):
                pl, pi = int(P['plev'][k]), int(P['parent'][k])
                if not (0 <= pl < l) or not (0 <= pi < len(self.plans[pl]['box'])):
                    raise Refusal('plan', 'level %d cell %d: parent (%d, %d) outside the plans' % (l, k, pl, pi))
                groups.setdefault((pl, pi), []).append(k)
            for (pl, pi), ks in groups.items():
                if refined[pl][pi]:
                    raise Refusal('plan', 'cell (%d, %d) refined twice' % (pl, pi))
                refined[pl][pi] = True
                pb = self.plans[pl]['box'][pi]; pe = tuple(self.plans[pl]['elem'][pi])
                try:
                    kids = bisect8(pb)
                except AssertionError:
                    raise Refusal('plan', 'cell (%d, %d) too small to bisect' % (pl, pi))
                used = [False] * 8
                for k in ks:
                    if tuple(P['elem'][k]) != pe:
                        raise Refusal('plan', 'level %d cell %d in another element than its parent' % (l, k))
                    hit = [q for q in range(8) if np.array_equal(kids[q], P['box'][k])]
                    if len(hit) != 1 or used[hit[0]]:
                        raise Refusal('plan', 'level %d cell %d is not a child of its parent\'s bisection' % (l, k))
                    used[hit[0]] = True
                for q in range(8):
                    if not used[q]:
                        cells.append((1, l, -1, pe, kids[q]))
        self.refined = refined
        for l, P in enumerate(self.plans):
            for k in np.nonzero(~refined[l])[0]:
                cells.append((0, l, int(k), tuple(P['elem'][k]), P['box'][k]))
        n = len(cells)
        self.c_kind = np.array([c[0] for c in cells], np.int8)
        self.c_lev = np.array([c[1] for c in cells], np.int64)
        self.c_idx = np.array([c[2] for c in cells], np.int64)
        self.c_elem = [c[3] for c in cells]
        self.c_box = np.array([c[4] for c in cells], float).reshape(n, 3, 2)
        # exact (xi, v) ends and outward floats for the prefilter
        self.c_ex = []
        F = np.empty((n, 3, 2))
        for k in range(n):
            e = self.c_elem[k]; b = self.c_box[k]
            ex = ((self.xi_of_t(e, b[0, 0]), self.xi_of_t(e, b[0, 1])), (self.v_of_s(e, b[1, 0]), self.v_of_s(e, b[1, 1])),
                  (Fr(float(b[2, 0])), Fr(float(b[2, 1]))))
            self.c_ex.append(ex)
            for a in range(3):
                F[k, a, 0] = fdn(ex[a][0]); F[k, a, 1] = fup(ex[a][1])
        self.c_f = F
        self.Rex = {e: ((self.xi_of_t(e, r[0][0]), self.xi_of_t(e, r[0][1])), (self.v_of_s(e, r[1][0]), self.v_of_s(e, r[1][1])),
                        (Fr(r[2][0]), Fr(r[2][1]))) for e, r in self.R.items()}
        # holes provably outside D^kappa as a whole are dropped once
        keep = np.ones(n, bool); self.n_holes_out = 0
        for k in np.nonzero(self.c_kind == 1)[0]:
            ex = self.c_ex[k]
            if self.outside(ex[0][0], ex[1][0]):
                keep[k] = False; self.n_holes_out += 1
        self.n_leaves = int(np.sum(self.c_kind == 0)); self.n_holes = int(np.sum(self.c_kind == 1)) - self.n_holes_out
        self._keep = keep
        self.levels = len(self.plans)

    # ---- D^kappa
    def u_lo(self, xi):
        return lo_fr(aq(xi).sinh() * aq(self.A())) - 1

    def outside(self, xi_c, v_c):
        """True only if every point (u, v) with xi >= xi_c, v >= v_c is outside D^kappa: tau_1 or tau_2 at the corner,
        from a lower bound of u, exceeds its bound (tau increasing in u and v)"""
        # quick float screen: clearly inside (no proof needed to KEEP a cell)
        uf = math.sinh(float(xi_c)) * float(self.A()) - 1.0
        vf = float(v_c)
        if uf + 0.01 * (vf - 0.5) < float(self.ustar) - 1e-9 and vf + 0.01 * (uf + 10) < 3.5 - 1e-9:
            return False
        u = self.u_lo(xi_c)
        return (u + KAPP * (v_c - HALF) > self.ustar) or (v_c + KAP * (u + 10) > VSTAR)

    # ---- roles (sidecar NAME per role)
    def _roles(self):
        ex = self.cfg.get('extras', {})
        self.side = {}; self.side_md5 = {}
        for role in ('cpl', 'cpf', 'ax'):
            for md5 in self.accept[role]:
                names = sorted(n for n, d in ex.items() if d.get('md5') == md5)
                if names:
                    pick = role if role in names else ('cpf2' if 'cpf2' in names else names[0])
                    self.side[role] = pick; self.side_md5[role] = md5
                    break
        self.l4 = None
        w = self.cfg.get('wpl4')
        if self.cfg.get('l4') is not None and w:
            self.l4 = dict(wpd=w[-1].get('wpd_md5'), letters6=w[-1].get('letters6_md5'), levels=self.cfg['l4'].get('levels', [0]))

    # ---- the engine (WP-PROV2, m9)
    def _engine_init(self):
        self.eng = ENGINE.get(self.cfg.get('background'))
        self.engines = {}                       # (lev, chunk) or record name -> what the record says of its engine
        self.res = None; self.sup = set()
        if self.eng is None:
            return
        fn = os.path.join(VENDOR, self.eng['census'])
        if not os.path.exists(fn) or md5f(fn) != self.eng['census_md5']:
            self.res = Refusal('engine', 'the residue census %s is missing or not md5 %s' % (fn, self.eng['census_md5']))
        else:
            c0 = os.path.join(self.run, 'levels', 'L00.npz')
            if sha256f(c0) != self.eng['census_plan_sha256']:
                self.res = Refusal('engine', 'the residue census is of plan L00 %s, the store\'s is %s' % (
                    self.eng['census_plan_sha256'][:12], sha256f(c0)[:12]))
            else:
                Z = np.load(fn)
                n = len(self.plans[0]['box']); r = np.full(n, -1, np.int64)
                g = {}
                for k in Z.files:
                    if k.startswith('lid_'):
                        r[Z[k]] = Z['l_' + k[4:]]
                    if k.startswith('g_'):
                        g[(int(k[2]), int(k[3]))] = int(np.asarray(Z[k]).sum())
                self.res = (r, g)
        sfn = os.path.join(self.run, self.eng['superseded'])
        if os.path.exists(sfn):
            for ln in open(sfn).read().splitlines()[1:]:
                f = ln.split('\t')
                if len(f) > 3:
                    self.sup.add((int(f[0]), int(f[1]), f[2]))

    def _engine_chunk(self, lev, c, ids, meta, sh):
        w, g = meta.get('wpd_md5'), meta.get('gf_md5')
        self.engines[(lev, c)] = dict(wpd=w, gf=g, engine_wpd=(meta.get('engine') or {}).get('wpd.py'))
        if self.eng is None:
            self.engines[(lev, c)]['bound'] = False
            return
        E = self.eng
        if meta.get('engine') != self.cfg.get('engine'):
            raise Refusal('engine', 'chunk L%02d/c%05d: its engine record is not the run\'s' % (lev, c))
        if (lev, c, sh) in self.sup:
            raise Refusal('engine', 'chunk L%02d/c%05d is the copy %s superseded by WP-GF (%s)' % (lev, c, sh[:12], E['superseded']))
        if w in E['wpd_gf']:
            if g not in E['gf']:
                raise Refusal('engine', 'chunk L%02d/c%05d by wpd.py %s without gffix %s (gf_md5 %s)' % (lev, c, w[:8], E['gf'][0][:8], g))
            self.engines[(lev, c)]['bound'] = 'gf'
            return
        if w in E['wpd_v1']:
            if lev != 0:
                raise Refusal('engine', 'chunk L%02d/c%05d by wpd.py %s (before WP-GF\'s fix) at level %d: no residue census below '
                              'level 0' % (lev, c, w[:8], lev))
            if isinstance(self.res, Refusal):
                raise self.res
            r = self.res[0][ids]
            if np.any(r != 0):
                raise Refusal('engine', 'chunk L%02d/c%05d by wpd.py %s (before WP-GF\'s fix): %d of its %d cells have residue '
                              'neighbours (or no census)' % (lev, c, w[:8], int(np.sum(r != 0)), len(ids)))
            self.engines[(lev, c)]['bound'] = 'v1-residue-free'
            return
        raise Refusal('engine', 'chunk L%02d/c%05d by wpd.py %s, accepted %s (with gffix) or %s (residue-free level-0 cells)' % (
            lev, c, w, [x[:8] for x in E['wpd_gf']], [x[:8] for x in E['wpd_v1']]))

    def _engine_gf(self, what, meta):
        """a sidecar, L4 or C_f record of the production background must have been written with WP-GF's fix installed"""
        if self.eng is None:
            return
        if meta.get('gf_md5') not in self.eng['gf']:
            raise Refusal('engine', '%s written without gffix %s (gf_md5 %s)' % (what, self.eng['gf'][0][:8], meta.get('gf_md5')))

    def _engine_gphi(self, e, meta):
        self.engines['gphi %d_%d' % e] = dict(gf=(meta.get('gf') or {}).get('gffix_md5'))
        if self.eng is None:
            return
        gfm = (meta.get('gf') or {}).get('gffix_md5')
        if gfm is not None:
            if gfm not in self.eng['gf']:
                raise Refusal('engine', 'gphi record of element %s by gffix %s, accepted %s' % (e, gfm, self.eng['gf']))
            return
        if isinstance(self.res, Refusal):
            raise self.res
        nres = self.res[1].get((int(e[0]), int(e[1])))
        if nres != 0:
            raise Refusal('engine', 'gphi record of element %s written before WP-GF\'s fix, and its G^Phi cover has %s residue '
                          'cells in the census' % (e, nres))

    # ---- reading records
    def _chunk(self, lev, c):
        key = (lev, c, 'chunk')
        if key in self.state:
            if self.state[key] is not True: raise self.state[key]
            return
        try:
            fn = os.path.join(self.run, 'store', 'L%02d' % lev, 'c%05d.npz' % c)
            if not os.path.exists(fn):
                raise Refusal('missing-leaf', 'chunk L%02d/c%05d not written' % (lev, c))
            sh, Z = load_checked(fn)
            if sh is None:
                raise Refusal('missing-leaf', 'chunk L%02d/c%05d has no .sha256 (incomplete)' % (lev, c))
            if sh is False:
                raise Refusal('checksum', 'chunk L%02d/c%05d fails its checksum' % (lev, c))
            P = self.plans[lev]
            ids = Z['id']
            if not (np.all(P['chunk'][ids] == c) and np.array_equal(Z['box'], P['box'][ids]) and np.array_equal(Z['elem'], P['elem'][ids])):
                raise Refusal('binding', 'chunk L%02d/c%05d: cells differ from the plan' % (lev, c))
            if set(np.nonzero(P['chunk'] == c)[0].tolist()) != set(ids.tolist()):
                raise Refusal('binding', 'chunk L%02d/c%05d does not hold its plan cells' % (lev, c))
            meta = json.loads(str(Z['meta']))
            if meta.get('background') != self.cfg['background']:
                raise Refusal('binding', 'chunk L%02d/c%05d of another background' % (lev, c))
            self._engine_chunk(lev, c, ids, meta, sh)                    # WP-PROV2 (m9)
            for q in LETTERS + [k for k in Z.files if k.startswith('k3_')]:
                if q in Z.files:
                    self._put(lev, 'let:' + q, ids, Z[q])
            self.csha[(lev, c)] = sh
            self.cids[(lev, c)] = np.array(ids)
            self.state[key] = True
        except Refusal as r:
            self.state[key] = r; raise

    def _put(self, lev, name, ids, arr):
        k = (lev, name)
        if k not in self.vals:
            self.vals[k] = np.full(len(self.plans[lev]['box']), np.nan)
        self.vals[k][ids] = np.asarray(arr, float)

    def _side(self, lev, c, role):
        key = (lev, c, role)
        if key in self.state:
            if self.state[key] is not True: raise self.state[key]
            return
        self._chunk(lev, c)
        try:
            if role == 'l4':
                self._l4(lev, c)
            else:
                if role not in self.side:
                    reg = {n: d.get('md5') for n, d in self.cfg.get('extras', {}).items()}
                    other = [n for n in reg if n.startswith(role)]
                    raise Refusal('md5' if other else 'missing-leaf', 'no sidecar of role %s from an accepted module '
                                  '(registered: %s)' % (role, reg))
                name = self.side[role]; md5 = self.side_md5[role]
                fn = os.path.join(self.run, 'store', 'L%02d' % lev, 'c%05d.%s.npz' % (c, name))
                if not os.path.exists(fn):
                    raise Refusal('missing-leaf', 'sidecar %s of L%02d/c%05d not written' % (name, lev, c))
                sh, Z = load_checked(fn)
                if sh is None:
                    raise Refusal('missing-leaf', 'sidecar %s of L%02d/c%05d has no .sha256' % (name, lev, c))
                if sh is False:
                    raise Refusal('checksum', 'sidecar %s of L%02d/c%05d fails its checksum' % (name, lev, c))
                meta = json.loads(str(Z['meta']))
                if meta.get('module_md5') != md5 or md5 not in self.accept[role]:
                    raise Refusal('md5', 'sidecar %s of L%02d/c%05d written by module %s, accepted %s' % (
                        name, lev, c, meta.get('module_md5'), self.accept[role]))
                if meta.get('name') != name:
                    raise Refusal('binding', 'sidecar %s of L%02d/c%05d names itself %s' % (name, lev, c, meta.get('name')))
                if meta.get('chunk_sha256') != self.csha[(lev, c)]:
                    raise Refusal('binding', 'sidecar %s of L%02d/c%05d is bound to chunk bytes %s, the chunk is %s' % (
                        name, lev, c, str(meta.get('chunk_sha256'))[:12], self.csha[(lev, c)][:12]))
                if meta.get('background') != self.cfg['background']:
                    raise Refusal('binding', 'sidecar %s of L%02d/c%05d of another background' % (name, lev, c))
                self._engine_gf('sidecar %s of L%02d/c%05d' % (name, lev, c), meta)   # WP-PROV2 (m9)
                ids = self.cids[(lev, c)]
                if not np.array_equal(Z['id'], ids):
                    raise Refusal('binding', 'sidecar %s of L%02d/c%05d holds other cells' % (name, lev, c))
                bad = np.zeros(len(ids), bool)
                if role == 'cpf' and 'cpf_interior' in Z.files:
                    # a record flagged interior at a cell the plans call a leaf: refuse that cell's values
                    bad = (np.asarray(Z['cpf_interior']) != 0) & ~self.refined[lev][ids]
                for k in Z.files:
                    if k in ('id', 'meta') or k.endswith('_raw'):
                        continue
                    a = np.asarray(Z[k], float).copy()
                    if bad.any():
                        a[bad] = np.nan
                    self._put(lev, role + ':' + k, ids, a)
                if bad.any():
                    self._put(lev, role + ':__interior__', ids, bad.astype(float))
            self.state[key] = True
        except Refusal as r:
            self.state[key] = r; raise

    def _l4(self, lev, c):
        if self.l4 is None:
            raise Refusal('missing-leaf', 'the store has no L4 records (WP-L4 not installed)')
        if self.l4['wpd'] not in self.accept['l4_wpd'] or self.l4['letters6'] not in self.accept['l4_letters6']:
            raise Refusal('md5', 'L4 records by wpd.py %s / letters6 %s, accepted %s / %s' % (
                self.l4['wpd'], self.l4['letters6'], self.accept['l4_wpd'], self.accept['l4_letters6']))
        fn = os.path.join(self.run, 'store', 'L%02d' % lev, 'c%05d.l4.npz' % c)
        if not os.path.exists(fn):
            raise Refusal('missing-leaf', 'L4 record of L%02d/c%05d not written' % (lev, c))
        sh, Z = load_checked(fn)
        if not sh:
            raise Refusal('checksum' if sh is False else 'missing-leaf', 'L4 record of L%02d/c%05d fails its checksum' % (lev, c))
        meta = json.loads(str(Z['meta']))
        if meta.get('kind') != 'l4' or meta.get('chunk_sha256') != self.csha[(lev, c)] or meta.get('background') != self.cfg['background']:
            raise Refusal('binding', 'L4 record of L%02d/c%05d not bound to its chunk' % (lev, c))
        if bool(meta.get('mock', False)):
            raise Refusal('binding', 'L4 record of L%02d/c%05d is a mock' % (lev, c))
        self._engine_gf('L4 record of L%02d/c%05d' % (lev, c), meta)       # WP-PROV2 (m9)
        if bool(meta.get('computed')) != (lev in self.l4['levels']):
            raise Refusal('binding', 'L4 record of L%02d/c%05d: computed=%s against the run\'s levels %s' % (
                lev, c, meta.get('computed'), self.l4['levels']))
        ids = self.cids[(lev, c)]
        if not np.array_equal(Z['id'], ids):
            raise Refusal('binding', 'L4 record of L%02d/c%05d holds other cells' % (lev, c))
        for k in ('L4', 'L4x', 'LR4'):
            self._put(lev, 'l4:' + k, ids, Z[k])

    def value_at(self, lev, idx, name):
        role, key, end = qspec(name)
        c = int(self.plans[lev]['chunk'][idx])
        if role == 'chunk':
            self._chunk(lev, c)
        else:
            self._side(lev, c, role)
        if role == 'cpf' and (lev, 'cpf:__interior__') in self.vals and self.vals[(lev, 'cpf:__interior__')][idx] == 1:
            raise Refusal('interior', 'L%02d cell %d: the %s record is flagged interior but the plans make it a leaf' % (
                lev, idx, self.side.get('cpf')))
        v = self.vals.get((lev, role + ':' + key) if role != 'chunk' else (lev, 'let:' + key))
        if v is None or not np.isfinite(v[idx]) and not (end == 'up' and v[idx] == np.inf):
            raise Refusal('quantity', 'L%02d cell %d lacks %s' % (lev, idx, name))
        x = float(v[idx])
        if (end == 'up' and x == np.inf) or (end == 'lo' and x == -np.inf):
            raise Refusal('quantity', 'L%02d cell %d: %s is %s (no enclosure)' % (lev, idx, name, x))
        return x, end

    # ---- the query
    def meet(self, Q):
        """indices of the cells (leaves and holes, after the once-only hole screen) whose closed box meets the closed
        box Q = ((xi_lo, xi_hi), (v_lo, v_hi), (x_lo, x_hi)) (Fractions): float prefilter with outward ends, then exact"""
        F = self.c_f
        qf = [(fdn(Q[a][0]), fup(Q[a][1])) for a in range(3)]
        m = self._keep.copy()
        for a in range(3):
            m &= (F[:, a, 0] <= qf[a][1]) & (F[:, a, 1] >= qf[a][0])
        out = []
        for k in np.nonzero(m)[0]:
            ex = self.c_ex[k]
            if all(ex[a][0] <= Q[a][1] and Q[a][0] <= ex[a][1] for a in range(3)):
                out.append(int(k))
        return out

    def _gapcheck(self, Q):
        """(Q), first half: the part of Q outside every element rectangle must be provably outside D^kappa"""
        rest = [list(Q)]
        for e, R in self.Rex.items():
            nxt = []
            for P in rest:
                nxt.extend(box_sub(P, R))
            rest = nxt
        for P in rest:
            if not self.outside(P[0][0], P[1][0]):
                raise Refusal('gap', 'part of the box (xi %s..%s, v %s..%s) lies in no element of the store' % (
                    float(P[0][0]), float(P[0][1]), float(P[1][0]), float(P[1][1])))

    def _kept(self, Q):
        """(Q), second half: the cells meeting Q, less those whose part in Q is proved outside D^kappa"""
        cand = self.meet(Q)
        kept = []
        for k in cand:
            ex = self.c_ex[k]
            xc = max(ex[0][0], Q[0][0]); vc = max(ex[1][0], Q[1][0])
            if not self.outside(xc, vc):
                kept.append(k)
        return cand, kept

    def enclose_parts(self, names, Q, pieces=None):
        """each (name, x piece) separately: returns ({name: array}, {name: [None | Refusal per piece]}, account).
        A value is the max (upper) / min (lower) over the kept leaves meeting the piece; a piece meeting a kept hole,
        or a leaf whose record for the name is missing or refused, gets that Refusal instead.  A part of Q outside
        every element and not provably outside D^kappa raises (the whole box)."""
        if pieces is None:
            pieces = [Q[2]]
        self._gapcheck(Q)
        cand, kept = self._kept(Q)
        vals = {n: np.full(len(pieces), np.nan) for n in names}
        refs = {n: [None] * len(pieces) for n in names}
        acct = dict(cells_met=len(cand), cells_kept=len(kept), levels=set(), leaves=0)
        for ip, (x0, x1) in enumerate(pieces):
            req = [k for k in kept if self.c_ex[k][2][0] <= x1 and x0 <= self.c_ex[k][2][1]]
            holes = [k for k in req if self.c_kind[k] == 1]
            if holes or not req:
                if holes:
                    k = holes[0]
                    r = Refusal('gap', 'a hole of the cover (level %d, element %s, box %s) meets the box inside D^kappa' % (
                        self.c_lev[k], self.c_elem[k], self.c_box[k].tolist()))
                else:
                    r = Refusal('empty', 'no leaf meets the box inside D^kappa')
                for n in names:
                    refs[n][ip] = r
                continue
            acct['leaves'] = max(acct['leaves'], len(req))
            for n in names:
                xs = []; end = None
                try:
                    for k in req:
                        x, end = self.value_at(int(self.c_lev[k]), int(self.c_idx[k]), n)
                        xs.append(x)
                        acct['levels'].add(int(self.c_lev[k]))
                except Refusal as r:
                    r.__traceback__ = None                   # keep no frames alive through cached refusals
                    refs[n][ip] = r; continue
                vals[n][ip] = max(xs) if end == 'up' else min(xs)
        acct['levels'] = sorted(acct['levels'])
        return vals, refs, acct

    def enclose(self, names, Q, pieces=None):
        """the enclosure of each named quantity over Q (store coordinates, exact) for each x piece (default: one piece,
        Q's own x range). Returns {name: np.array(len(pieces))} and an account; raises the first Refusal (in piece
        order, then name order)."""
        vals, refs, acct = self.enclose_parts(names, Q, pieces)
        npc = len(next(iter(refs.values()))) if refs else 0
        for ip in range(npc):
            for n in names:
                if refs[n][ip] is not None:
                    raise refs[n][ip]
        return vals, acct

    # ---- consumer coordinates -> store coordinates (outward)
    def from_uv(self, u0, u1, v0, v1, x0, x1):
        """a physical box (exact Fractions or binary64) -> Q in store coordinates, clipped to D-bar; None if empty"""
        u0, u1, v0, v1, x0, x1 = (Fr(z) if not isinstance(z, Fr) else z for z in (u0, u1, v0, v1, x0, x1))
        u0 = max(u0, UMIN); u1 = min(u1, self.ustar); v0 = max(v0, HALF); v1 = min(v1, VSTAR)
        x0 = max(x0, Fr(-1)); x1 = min(x1, Fr(1))
        if u0 > u1 or v0 > v1 or x0 > x1:
            return None
        A = self.A()
        xl = lo_fr((aq((u0 + 1) / A)).asinh()); xh = hi_fr((aq((u1 + 1) / A)).asinh())
        return ((xl, xh), (v0, v1), (x0, x1))

    def from_chart(self, ch, t0, t1, s0, s1, x0, x1):
        """a PORT-B chart box (g0/sources.Chart ch: u = -1 + a sinh(xa + (t+1) h), v = (s(vb-va) + va + vb)/2, with the
        chart's binary64 constants taken exactly) -> Q in store coordinates, clipped to D-bar"""
        a, xa, h = Fr(float(ch.a)), Fr(float(ch.xa)), Fr(float(ch.h))
        va, vb = Fr(float(ch.va)), Fr(float(ch.vb))
        def u_end(t, lower):
            z = (aq(xa + (Fr(float(t)) + 1) * h)).sinh() * aq(a) - 1
            return lo_fr(z) if lower else hi_fr(z)
        u0 = u_end(t0, True); u1 = u_end(t1, False)
        v0 = (Fr(float(s0)) * (vb - va) + va + vb) / 2; v1 = (Fr(float(s1)) * (vb - va) + va + vb) / 2
        return self.from_uv(u0, u1, v0, v1, Fr(float(x0)), Fr(float(x1)))

    # ---- whole-domain readers (H)
    def all_leaves_in_Dk(self):
        """the leaves that may meet D^kappa of the case, with the cover of D^kappa checked: Q = D-bar"""
        Q = self.from_uv(UMIN, self.ustar, HALF, VSTAR, -1, 1)
        rest = [list(Q)]
        for e, R in self.Rex.items():
            nxt = []
            for P in rest:
                nxt.extend(box_sub(P, R))
            rest = nxt
        for P in rest:
            if not self.outside(P[0][0], P[1][0]):
                raise Refusal('gap', 'D^kappa is not inside the store\'s elements')
        kept = [k for k in self.meet(Q) if not self.outside(self.c_ex[k][0][0], self.c_ex[k][1][0])]
        holes = [k for k in kept if self.c_kind[k] == 1]
        if holes:
            raise Refusal('gap', '%d holes of the cover meet D^kappa' % len(holes))
        return kept

    def k3_sup(self, mu, theta, sb, kept=None):
        """K3 at (mu, theta, s_b) = max over the leaves meeting D^kappa of k3b's upper ends from the stored letters
        (wpd.py k3at's formula: k3 at nu = mu^theta, k3^psi at mu and at nu); mu, sb decimal strings, theta dyadic"""
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vendor'))
        import k3b as KB
        th = float(Fr(theta))
        if Fr(th) != Fr(theta):
            raise Refusal('quantity', 'theta must be dyadic')
        kept = self.all_leaves_in_Dk() if kept is None else kept
        L = {q: [] for q in LETTERS}
        for k in kept:
            for q in LETTERS:
                L[q].append(self.value_at(int(self.c_lev[k]), int(self.c_idx[k]), 'let:' + q)[0])
        L = {q: np.array(v) for q, v in L.items()}
        sbb = KB.dec(sb); mub = KB.dec(mu); nu = mub.pow(th)
        args = (L['L1'], L['L2'], L['L3'], [L['LR%d' % i] for i in range(4)], [L['H%d' % i] for i in range(3)])
        with np.errstate(invalid='ignore', over='ignore'):
            up = np.asarray(KB.k3(*args, sbb, nu)[0], float); ps = np.asarray(KB.k3psi(*args, sbb, mub)[0], float)
            pn = np.asarray(KB.k3psi(*args, sbb, nu)[0], float)
        r = {}
        for k, x in (('k3', up), ('psi', ps), ('psinu', pn)):
            x = np.where(np.isfinite(x), x, np.inf)
            if np.any(x == np.inf):
                raise Refusal('quantity', 'k3 not finite at a leaf')
            r[k] = float(x.max())
        r['leaves'] = len(kept)
        return r

    def element_record(self, kind, e):
        """per-element records: kind 'gphi' (G_rho) or 'cf' (G^Phi_(k) at the case mu); complete, finite, background"""
        fn = os.path.join(self.run, 'store', kind, 'el_%d_%d.npz' % e)
        if not os.path.exists(fn):
            raise Refusal('missing-leaf', '%s record of element %s not written' % (kind, e))
        sh, Z = load_checked(fn)
        if not sh:
            raise Refusal('checksum' if sh is False else 'missing-leaf', '%s record of element %s fails its checksum' % (kind, e))
        if 'meta' not in Z.files:
            raise Refusal('binding', '%s record of element %s carries no meta' % (kind, e))
        meta = json.loads(str(Z['meta']))
        # R-WP-PROV: bound to its background (no default), its kind, its element and its constants, as wpd's gphi pass
        # and WP-L4's cf pass write them (kind, element, mu, kmax, background in every record)
        if meta.get('background') != self.cfg['background']:
            raise Refusal('binding', '%s record of element %s of another background' % (kind, e))
        if meta.get('kind') != kind or [int(z) for z in meta.get('element', [])] != [int(e[0]), int(e[1])]:
            raise Refusal('binding', '%s record at el_%d_%d names kind %s, element %s' % (kind, e[0], e[1], meta.get('kind'),
                                                                                       meta.get('element')))
        if kind == 'gphi':
            self._engine_gphi(e, meta)                                   # WP-PROV2 (m9)
        else:
            self._engine_gf('C_f record of element %s' % (e,), meta)
        if kind == 'gphi' and (meta.get('mu') != 1.0 or meta.get('kmax') != 3):
            raise Refusal('quantity', 'gphi record of element %s at mu %s, kmax %s (G_rho is at mu = 1, |J| <= 3)' % (
                e, meta.get('mu'), meta.get('kmax')))
        if kind == 'cf':
            try:
                mu_ok = Fr(str(meta['mu_decimal'])) == Fr(str(self.accept['cf_mu'][self.case]))
            except (KeyError, ValueError, ZeroDivisionError):
                mu_ok = False
        if kind == 'cf' and (not mu_ok or meta.get('kmax') != 4):
            raise Refusal('quantity', 'C_f record of element %s at mu %s, kmax %s' % (e, meta.get('mu_decimal'), meta.get('kmax')))
        if 'finite' in Z.files and not bool(np.all(Z['finite'])):
            raise Refusal('quantity', '%s record of element %s says it is not finite' % (kind, e))
        if kind == 'cf':
            pm = str(meta.get('phic_md5', ''))
            if not any(pm.startswith(a) for a in self.accept['cf_phic']):
                raise Refusal('md5', 'C_f record of element %s by phic %s' % (e, pm))
            out = {k: np.asarray(Z[k], float) for k in Z.files if k.startswith(('GJ_', 'Gw_', 'Gmax_'))}
        else:
            out = dict(Grho=np.asarray(Z['Grho'], float))
        for k, v in out.items():
            if np.any(np.isnan(v)):
                raise Refusal('quantity', '%s record of element %s: NaN in %s' % (kind, e, k))
            if not np.all(np.isfinite(v)) or np.any(v < 0):
                raise Refusal('quantity', '%s record of element %s: %s is not a finite nonnegative upper end' % (kind, e, k))
        return out, meta


# ------------------------------------------------------------------------------------------- command line
def _ranges(v):
    v = sorted(v); out = []; i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[j + 1] == v[j] + 1: j += 1
        out.append('c%05d' % v[i] if i == j else 'c%05d-c%05d' % (v[i], v[j])); i = j + 1
    return ', '.join(out)


def main(argv):
    """storeprov.py check RUN [--case 1A] [--expect tB2]   load (config, plans, tiling), cover of D^kappa, every leaf's
                                                           letters and each accepted sidecar role, L4, gphi, cf: a census
       storeprov.py k3 RUN MU THETA SB [--case 1A] [--expect tB2]   K3, k3^psi(mu), k3^psi(nu) over D^kappa
       storeprov.py query RUN u0 u1 v0 v1 x0 x1 NAME... [--case 1A] [--expect tB2]"""
    import argparse, time
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd'); ap.add_argument('run'); ap.add_argument('rest', nargs='*')
    ap.add_argument('--case', default='1A'); ap.add_argument('--expect', default='')
    a = ap.parse_args(argv[1:])
    t0 = time.process_time()
    St = Store(a.run, a.case, expect=(PILOT_EXPECT[a.expect] if a.expect else None))
    out = dict(run=St.run, about=St.about, levels=St.levels, leaves=St.n_leaves, holes_kept=St.n_holes,
               holes_dropped_outside=St.n_holes_out, roles=St.side, l4=St.l4)
    if a.cmd == 'check':
        try:
            kept = St.all_leaves_in_Dk(); out['leaves_meeting_Dk'] = len(kept); out['cover'] = 'complete'
        except Refusal as r:
            kept = [k for k in range(len(St.c_kind)) if St.c_kind[k] == 0]; out['cover'] = str(r)
        cen = {}
        roles = [('let', 'let:L1')] + [(r, '%s:%s' % (r, k)) for r, k in (('cpl', 'H_0'), ('cpf', 'F_0_0'), ('ax', 'Maleph'), ('l4', 'L4'))]
        for role, nm in roles:
            c = {}
            for k in kept:
                try:
                    St.value_at(int(St.c_lev[k]), int(St.c_idx[k]), nm); kind = 'served'
                except Refusal as r:
                    kind = r.kind
                c[kind] = c.get(kind, 0) + 1
            cen[role] = c
        out['census'] = cen
        els = {}
        for kind in ('gphi', 'cf'):
            for e in sorted(St.E):
                try:
                    St.element_record(kind, e); els['%s %d_%d' % ((kind,) + e)] = 'served'
                except Refusal as r:
                    els['%s %d_%d' % ((kind,) + e)] = r.kind
        out['elements'] = els
        eng = {}                                                    # WP-PROV2 (m9): what bound each chunk read
        for (lev, c), e in sorted((k, v) for k, v in St.engines.items() if isinstance(k, tuple)):
            key = 'L%02d %s wpd %s gf %s' % (lev, e.get('bound'), (e.get('wpd') or '-')[:8], (e.get('gf') or '-')[:8])
            eng.setdefault(key, []).append(c)
        out['engines'] = {k: '%d chunks: %s' % (len(v), _ranges(v)) for k, v in eng.items()}
        out['engine_refusals'] = {'L%02d c%05d' % (k[0], k[1]): str(v) for k, v in St.state.items()
                                  if isinstance(k, tuple) and len(k) == 3 and k[2] == 'chunk' and v is not True
                                  and getattr(v, 'kind', '') == 'engine'}
        out['engine_records'] = {k: v for k, v in St.engines.items() if not isinstance(k, tuple)}
    elif a.cmd == 'k3':
        mu, th, sb = a.rest[:3]
        out['k3'] = St.k3_sup(mu, th, sb)
    elif a.cmd == 'query':
        u0, u1, v0, v1, x0, x1 = (Fr(z) for z in a.rest[:6])
        names = a.rest[6:]
        Q = St.from_uv(u0, u1, v0, v1, x0, x1)
        vals, refs, acct = St.enclose_parts(names, Q)
        out['values'] = {n: (float(vals[n][0]) if refs[n][0] is None else 'REFUSED %s' % refs[n][0]) for n in names}
        out['account'] = acct
    out['cpu_s'] = time.process_time() - t0
    print(json.dumps(out, indent=1, default=str))


if __name__ == '__main__':
    import sys
    main(sys.argv)
