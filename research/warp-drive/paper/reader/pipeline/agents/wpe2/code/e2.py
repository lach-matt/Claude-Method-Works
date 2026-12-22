"""WP-E2 task 3: E's per-cell driver (SCOPE-P section 7.3 task 3, route (b)): the inputs of WPE's rate test R2 enclosed
on V0x's own (u, v) cells, on production's g-hat (prodbg, with WP-GF's gffix), case (1, D_A), layout 1A.

  e2.py init RUN --cover COVER.npz [--cells all|LIST|@FILE] [--nx 16] [--nxc 8] [--coarse 6] [--m0 coarse|fine]
                 [--chunk-cells 2] [--chunk-coarse 8] [--blocks p1A|own] [--scale 1.01] [--vmode min]
        plan level 0: every cell of the cover (or the listed rows) mapped OUTWARD into element-chart boxes, x cut into
        nx pieces; the coarse grid's boxes that meet them; config.json (the bindings), L00/plan.npz, L00/coarse_c6.npz.
  e2.py work RUN TIER [--level K] [--part I/N] [--max-chunks K] [--batch B]
        TIER fine (cpl's B branch with the vertex bound; with --m0 fine also cpl's M branch at m = 0), cM (cpl's M
        branch, m = 0..3, vertex bound), cF (cpf's F, m = 0..3; with --m0 fine, fF: F at m = 0 on the fine boxes).
        Chunks already complete are skipped (resume); each chunk is written atomically with its sha256.
  e2.py assemble RUN [--level K]      per cell and x piece: max (upper) / min (lower) over every box meeting it;
                                       level K >= 1: each child intersected with its parent (Lemma 3); coverage check
  e2.py r2 RUN [--level K] [--s S]    WPE's R2 (ratetest.RateTest.test, R-WPE's fixed copy) at V0x * S
  e2.py split RUN --s S [--level K] [--nx-mult 1] [--dmax 12]
                                       plan level K + 1: the children (slabg.Cells.children; one-sided for slivers) of
                                       the cells failing at K, x pieces nx(K) * nx-mult; the coarse tiers are computed
                                       once, at level 0: a child's coupling ends are its parent's (Lemma 3)
  e2.py verify RUN --s S              the covering check (every cover cell once, every piece's boxes once, children =
                                       kids(parent), bindings) and the verdict per cover cell; exit 0 iff all certified
  e2.py status RUN                    chunks done per tier and level, CPU, R2 summaries
Geometry (proved in the WP-E2 report section 3): a cell's polygon in D^kappa (slabg.Domain.polygon, exact) has bounding
box [u0, u1] x [v0, v1]; u maps to xi = asinh((u + 1)/A) outward in arb (200 bits, storeprov.from_uv's rule), v exactly;
the box is cut at the layout's seams xi = c (-801/100) and v = 2, each piece belongs to one element's use region U_e and
is mapped to e's chart t = (xi - m)/h, sigma = (v - mv)/hv outward onto the 2^-24 grid and intersected with e's
use_box_chart; the union of the images is checked to contain the box exactly (Fractions, storeprov.box_sub), any rest
being refused unless proved outside D^kappa.  x pieces end at snap(-1 + 2k/nx) on the 2^-24 grid, nx even, so 0 is an
end and no box straddles x = 0."""
import sys, os, json, time, hashlib, glob, math, argparse, itertools
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CPL0 = os.path.join(HERE, 'cpl0'); CPF0 = os.path.join(HERE, 'cpf0'); PROV0 = os.path.join(HERE, 'prov0')
R2DIR = os.path.join(HERE, 'r2'); GFDIR = os.path.join(HERE, 'gf')
import numpy as np

G24 = 2.0 ** -24
CASE = '1A'; LAYOUT = '1A'; USTAR = Fr(-2); VSTAR = Fr(7, 2); UMIN = Fr(-10); HALF = Fr(1, 2)
A_Q = Fr(1, 500)
XI_C = [Fr(-801, 100)]; V_C = [Fr(2)]               # the layout's seams (prodbg.LAYOUTS['1A']['c'], VLAY['c'])
XI_BOX = [(Fr(-1821, 200), Fr(-7891, 1000)), (Fr(-813, 100), Fr(-3421, 500))]
V_BOX = [(Fr(1, 2), Fr(21231, 10000)), (Fr(18769, 10000), Fr(7171, 2000))]
ELEMS = [(1, 1), (1, 2), (2, 1), (2, 2)]
UPPER_B = ['B_%d_%d' % (k, l) for k in range(4) for l in range(k, 4)]
GF_MD5 = {'gffix.py': '1e5294a6cd539fb42718318bf71e1f88', 'gphi_gf.py': 'f8d9d1b1f73b39639048a750c8b3df4a'}
MEMLIM = float(os.environ.get('E2_MEMLIM_MB', '2300'))


# ----------------------------------------------------------------------------------------------- small utilities
def md5f(fn):
    h = hashlib.md5()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def sha256f(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def atomic_savez(fn, **arrs):
    tmp = fn + '.tmp%d' % os.getpid()
    with open(tmp, 'wb') as f:
        np.savez(f, **arrs)
    os.replace(tmp, fn)
    sha = sha256f(fn)
    t2 = fn + '.sha256.tmp%d' % os.getpid()
    open(t2, 'w').write('%s  %s\n' % (sha, os.path.basename(fn)))
    os.replace(t2, fn + '.sha256')


def complete(fn):
    if not (os.path.exists(fn) and os.path.exists(fn + '.sha256')):
        return False
    return open(fn + '.sha256').read().split()[0] == sha256f(fn)


def atomic_json(fn, obj):
    tmp = fn + '.tmp%d' % os.getpid()
    open(tmp, 'w').write(json.dumps(obj, indent=1, default=str))
    os.replace(tmp, fn)


def vm(key):
    for l in open('/proc/self/status'):
        if l.startswith(key):
            return int(l.split()[1]) // 1024
    return -1


def lname(k):
    return 'L%02d' % k


def code_md5s():
    """md5 of every file the computation reads under code/ (the engine), this driver and the provider included"""
    fs = []
    for pat in ('e2.py', 'e2prov.py', 'cplv.py', 'cpl0/*.py', 'cpl0/eng/*.py', 'cpl0/g0/*', 'cpl0/ref/*', 'cpf0/*.py', 'cpf0/eng/*.py', 'cpf0/g0/*',
                'cpf0/ref/*', 'prov0/*.py', 'r2/*.py', 'r2/lib/*.py', 'gf/*.py', 'bg/*'):
        fs += glob.glob(os.path.join(HERE, pat))
    return {os.path.relpath(f, HERE): md5f(f) for f in sorted(set(fs)) if os.path.isfile(f)}


def digest(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()


# ----------------------------------------------------------------------------------------------- exact geometry
_ARB = {}


def _flint():
    if not _ARB:
        from flint import arb, ctx
        ctx.prec = 200
        _ARB['arb'] = arb
    return _ARB['arb']


def aq(q):
    arb = _flint(); q = Fr(q)
    return arb(q.numerator) / q.denominator


def _arf(x):
    m, e = x.man_exp(); m, e = int(m), int(e)
    return Fr(m * 2 ** e) if e >= 0 else Fr(m, 2 ** (-e))


def lo_fr(x):
    return _arf(x.lower())


def hi_fr(x):
    return _arf(x.upper())


def xi_lo_of_u(u):
    return lo_fr(aq((Fr(u) + 1) / A_Q).asinh())


def xi_hi_of_u(u):
    return hi_fr(aq((Fr(u) + 1) / A_Q).asinh())


def u_lo_of_xi(xi):
    return lo_fr(aq(xi).sinh() * aq(A_Q)) - 1


def elem_chart(e):
    i, j = e
    xl, xh = XI_BOX[i - 1]; vl, vh = V_BOX[j - 1]
    return dict(m=(xl + xh) / 2, h=(xh - xl) / 2, mv=(vl + vh) / 2, hv=(vh - vl) / 2)


_UBC = {}


def use_box_chart(e):
    """prodbg.ProdBackground.use_box_chart of element e, called on a stand-in carrying only what it reads"""
    if e not in _UBC:
        sys.path[:0] = [p for p in (CPL0, os.path.join(CPL0, 'eng')) if p not in sys.path]
        import prodbg as PB

        class _Case:
            lay = LAYOUT

        class _Bg:
            pass
        b = _Bg(); b.case = _Case(); b.i, b.j = e; b.E = elem_chart(e)
        _UBC[e] = PB.ProdBackground.use_box_chart(b)
    return _UBC[e]


def box_sub(P, R):
    """storeprov.box_sub (P minus R, closed boxes of Fractions; the union of the result contains closure(P \\ R))"""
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


def outside_Dk(xi_c, v_c, kap=Fr(1, 100), kapp=Fr(1, 100)):
    """True only if every (u, v) with xi >= xi_c, v >= v_c is outside D^kappa (storeprov.Store.outside's test, exact)"""
    u = u_lo_of_xi(xi_c)
    return (u + kapp * (v_c - HALF) > USTAR) or (v_c + kap * (u + 10) > VSTAR)


def _split(lo, hi, cuts):
    """[lo, hi] cut at the seams (sorted): [(k, a, b)], element index k = the number of seams below b (element k covers
    [cuts[k-1], cuts[k]]); a degenerate [lo, lo] is one piece"""
    pts = [lo] + [c for c in cuts if lo < c < hi] + [hi]
    if lo == hi:
        pts = [lo, hi]
    return [(sum(1 for c in cuts if c < b) if a < b else sum(1 for c in cuts if c < a), a, b) for a, b in zip(pts, pts[1:])]


def cell_boxes(u0, u1, v0, v1, dom):
    """(Q, boxes): Q = the cell's polygon's bounding box in (xi, v) (Fractions; None if the polygon is empty) and its
    chart boxes [(e, (ta, tb), (sa, sb))] (floats on the 2^-24 grid), with the exact coverage check"""
    P = dom.polygon(u0, u1, v0, v1)
    if not P:
        return None, []
    us = [p[0] for p in P]; vs = [p[1] for p in P]
    ua, ub, va, vb = min(us), max(us), min(vs), max(vs)
    ua = max(ua, UMIN); ub = min(ub, USTAR); va = max(va, HALF); vb = min(vb, VSTAR)
    xa, xb = xi_lo_of_u(ua), xi_hi_of_u(ub)
    Q = ((xa, xb), (va, vb))
    out = []
    for ii, xl, xh in _split(xa, xb, XI_C):
        for jj, vl, vh in _split(va, vb, V_C):
            e = (ii + 1, jj + 1)
            E = elem_chart(e); (TA, TB), (SA, SB) = use_box_chart(e)
            g = Fr(1, 2 ** 24)
            ta = math.floor((xl - E['m']) / E['h'] / g); tb = math.ceil((xh - E['m']) / E['h'] / g)
            sa = math.floor((vl - E['mv']) / E['hv'] / g); sb = math.ceil((vh - E['mv']) / E['hv'] / g)
            ta, tb = max(ta * G24, TA), min(tb * G24, TB); sa, sb = max(sa * G24, SA), min(sb * G24, SB)
            if tb <= ta:                       # a degenerate piece (zero width after clipping): give it one grid step
                tb = ta + G24 if ta + G24 <= TB else tb; ta = tb - G24
            if sb <= sa:
                sb = sa + G24 if sa + G24 <= SB else sb; sa = sb - G24
            out.append((e, (ta, tb), (sa, sb)))
    # exact coverage: Q minus the images must be empty or provably outside D^kappa
    rest = [list(Q)]
    for e, (ta, tb), (sa, sb) in out:
        E = elem_chart(e)
        R = ((E['m'] + E['h'] * Fr(ta), E['m'] + E['h'] * Fr(tb)), (E['mv'] + E['hv'] * Fr(sa), E['mv'] + E['hv'] * Fr(sb)))
        nxt = []
        for Pq in rest:
            nxt.extend(box_sub(Pq, R))
        rest = nxt
    for Pq in rest:
        if Pq[0][0] < Pq[0][1] and Pq[1][0] < Pq[1][1] and not outside_Dk(Pq[0][0], Pq[1][0]):
            raise RuntimeError('cell (%r, %r, %r, %r): part of its box lies in no chart box' % (u0, u1, v0, v1))
        if (Pq[0][0] == Pq[0][1] or Pq[1][0] == Pq[1][1]) and not outside_Dk(Pq[0][0], Pq[1][0]):
            # a closed segment left over: covered only if it lies on a box's closed edge, which box_sub does not leave
            raise RuntimeError('cell (%r, %r, %r, %r): a segment of its box is uncovered' % (u0, u1, v0, v1))
    return Q, out


def x_pieces(nx):
    assert nx % 2 == 0 and nx >= 2
    xs = [round((-1 + 2 * k / nx) / G24) * G24 for k in range(nx + 1)]
    xs[0], xs[nx // 2], xs[-1] = -1.0, 0.0, 1.0
    assert all(b > a for a, b in zip(xs, xs[1:]))
    return np.array(xs)


def coarse_grid(e, level, nxc):
    """the coarse tier's product grid over e's use_box_chart (prodbg.elem_grid/elem_cells with chart 'global', half-width
    2^-level in the global chart's t and sigma): (tg, sg, xg) grid lines"""
    sys.path[:0] = [p for p in (CPL0, os.path.join(CPL0, 'eng')) if p not in sys.path]
    import cells as CL
    E = elem_chart(e); (ta, tb), (sa, sb) = use_box_chart(e)
    ht = 2.0 ** -level * CL.CHART.h / float(E['h']); hs = 2.0 ** -level * (CL.CHART.vb - CL.CHART.va) / 2 / float(E['hv'])
    nt = math.ceil((tb - ta) / (2 * ht)); ns = math.ceil((sb - sa) / (2 * hs))
    tg = np.round(np.linspace(ta, tb, nt + 1) / G24) * G24; sg = np.round(np.linspace(sa, sb, ns + 1) / G24) * G24
    tg[0], tg[-1], sg[0], sg[-1] = ta, tb, sa, sb
    xg = np.linspace(-1, 1, nxc + 1)
    return tg, sg, xg


# ----------------------------------------------------------------------------------------------- R2's side (slabg, ratetest)
def r2_modules():
    """R-WPE's fixed ratetest (82f7b04f) over this package's byte-identical copy of WPE-K's lib (slabg imported from here
    before ratetest inserts its own path, so the copy is the module used)"""
    lib = os.path.join(R2DIR, 'lib')
    if lib not in sys.path:
        sys.path.insert(0, lib)
    import slabg
    assert os.path.dirname(os.path.abspath(slabg.__file__)) == lib, slabg.__file__
    if R2DIR not in sys.path:
        sys.path.insert(0, R2DIR)
    import ratetest
    import phi
    assert os.path.dirname(os.path.abspath(ratetest.__file__)) == R2DIR
    return slabg, ratetest, phi


# ----------------------------------------------------------------------------------------------- init (plan level 0)
def parse_cells(spec, n):
    if spec == 'all':
        return list(range(n))
    if spec.startswith('@'):
        return [int(x) for x in open(spec[1:]).read().split()]
    return [int(x) for x in spec.split(',')]


def plan_level(run, cfg, cells, lev, nx=None):
    """cells: list of (row, u0, u1, v0, v1, depth, parent_row) -> Lxx/plan.npz (fine boxes) and, at level 0 only,
    L00/coarse_<tier>.npz (the coarse tiers are computed once: a child's coupling ends are its parent's, Lemma 3)"""
    slabg, ratetest, _ = r2_modules()
    ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
    dom = slabg.Domain(USTAR, VSTAR)
    nx = nx or cfg['nx']
    xs = x_pieces(nx)
    rows, Bx, El, Cr, Pc, Ch = [], [], [], [], [], []
    cellQ = []; empty = []
    t0 = time.process_time()
    chunk = 0; in_chunk = 0; cur_e = None
    # order: by element, then cell (a chunk holds the boxes of chunk_cells cells of one element)
    per_e = {e: [] for e in ELEMS}
    for c in cells:
        row, u0, u1, v0, v1 = c[:5]
        Q, bx = cell_boxes(u0, u1, v0, v1, dom)
        if Q is None:
            empty.append(row); continue
        cellQ.append((row, [[float(Q[0][0]), float(Q[0][1])], [float(Q[1][0]), float(Q[1][1])]], len(bx)))
        for e, tt, ss in bx:
            per_e[e].append((row, tt, ss))
    for e in ELEMS:
        k = 0
        for (row, tt, ss) in per_e[e]:
            for ip in range(nx):
                Bx.append([[tt[0], tt[1]], [ss[0], ss[1]], [xs[ip], xs[ip + 1]]]); El.append(e); Cr.append(row); Pc.append(ip)
                Ch.append(chunk)
            k += 1
            if k == cfg['chunk_cells']:
                chunk += 1; k = 0
        if k:
            chunk += 1
    Bx = np.array(Bx, float).reshape(-1, 3, 2); El = np.array(El, np.int64).reshape(-1, 2)
    assert np.all((Bx[:, 2, 1] <= 0) | (Bx[:, 2, 0] >= 0)), 'a box straddles x = 0'
    d = os.path.join(run, lname(lev)); os.makedirs(d, exist_ok=True)
    es = set(empty)
    cl = np.array([c[0] for c in cells if c[0] not in es], np.int64)
    meta = dict(level=lev, cells=len(cl), empty=len(empty), boxes=len(Bx), chunks=int(chunk), nx=nx,
                cpu_plan=time.process_time() - t0)
    cinfo = {c[0]: c for c in cells}
    atomic_savez(os.path.join(d, 'plan.npz'), box=Bx, elem=El, cell=np.array(Cr, np.int64), piece=np.array(Pc, np.int64),
                 chunk=np.array(Ch, np.int64), xs=xs, cells=cl,
                 cellbox=np.array([[cinfo[r][1], cinfo[r][2], cinfo[r][3], cinfo[r][4]] for r in cl], float).reshape(-1, 4),
                 depth=np.array([cinfo[r][5] for r in cl], np.int64), parent=np.array([cinfo[r][6] for r in cl], np.int64),
                 Q=np.array([q[1] for q in cellQ], float).reshape(-1, 2, 2), nbox=np.array([q[2] for q in cellQ], np.int64),
                 meta=np.array(json.dumps(meta)))
    if lev == 0:
        plan_coarse(run, cfg, lev, Bx, El, Cr, Pc)
    return meta


def plan_coarse(run, cfg, lev, Bx, El, Cr, Pc):
    """for each coarse tier: the grid boxes (per element) that meet a fine box of this level (closed, in the element's
    chart: both are on the 2^-24 grid of the same chart, so float comparison is exact), and the incidences
    (fine box -> coarse boxes meeting it).  A fine box lies in its element's use_box_chart, which the grid tiles, so the
    coarse boxes meeting it cover it."""
    d = os.path.join(run, lname(lev))
    for tier in cfg['coarse']:
        boxes, elem, inc_f, inc_c, chunk = [], [], [], [], []
        index = {}
        for e in ELEMS:
            tg, sg, xg = coarse_grid(e, tier['level'], tier['nxc'])
            sel = np.nonzero((El[:, 0] == e[0]) & (El[:, 1] == e[1]))[0]
            if tier.get('vmax') is not None:
                E = elem_chart(e)
                smax = float((Fr(tier['vmax']) - E['mv']) / E['hv'])
                sel = sel[Bx[sel, 1, 0] <= smax]
            for fb in sel:
                b = Bx[fb]
                ia = np.nonzero((tg[:-1] <= b[0, 1]) & (tg[1:] >= b[0, 0]))[0]
                ja = np.nonzero((sg[:-1] <= b[1, 1]) & (sg[1:] >= b[1, 0]))[0]
                ka = np.nonzero((xg[:-1] <= b[2, 1]) & (xg[1:] >= b[2, 0]))[0]
                assert len(ia) and len(ja) and len(ka)
                for a, bb, c in itertools.product(ia, ja, ka):
                    key = (e, int(a), int(bb), int(c))
                    if key not in index:
                        index[key] = len(boxes)
                        boxes.append([[tg[a], tg[a + 1]], [sg[bb], sg[bb + 1]], [xg[c], xg[c + 1]]]); elem.append(e)
                    inc_f.append(int(fb)); inc_c.append(index[key])
        nb = len(boxes)
        elem = np.array(elem, np.int64).reshape(-1, 2)
        order = np.lexsort((np.arange(nb), elem[:, 1], elem[:, 0])) if nb else np.arange(0)
        # chunks: consecutive boxes of one element
        ch = np.zeros(nb, np.int64); k = 0; cnt = 0; prev = None
        for o in order:
            ee = tuple(elem[o])
            if prev is not None and (ee != prev or cnt == tier['chunk']):
                k += 1; cnt = 0
            ch[o] = k; cnt += 1; prev = ee
        atomic_savez(os.path.join(d, 'coarse_%s.npz' % tier['name']), box=np.array(boxes, float).reshape(-1, 3, 2),
                     elem=elem, chunk=ch, inc_fine=np.array(inc_f, np.int64), inc_coarse=np.array(inc_c, np.int64),
                     meta=np.array(json.dumps(dict(tier=tier, boxes=nb, chunks=int(ch.max() + 1) if nb else 0,
                                                   incidences=len(inc_f)))))


def cmd_init(a):
    run = os.path.abspath(a.run)
    if os.path.exists(os.path.join(run, 'config.json')):
        raise SystemExit('%s exists: a run is initialised once (resume with work)' % run)
    os.makedirs(run, exist_ok=True)
    Z = np.load(a.cover)
    boxes = Z['boxes']; depth = Z['depth']
    assert abs(float(Z['kap']) - 0.01) < 1e-15 and abs(float(Z['kapp']) - 0.01) < 1e-15
    rows = parse_cells(a.cells, len(boxes))
    coarse = [dict(name='c%d' % a.coarse, level=a.coarse, nxc=a.nxc, mmax=3, chunk=a.chunk_coarse, vmax=None)]
    if a.coarse_lo is not None:           # an extra m = 0 tier near v = 1/2 (SCOPE-P: F_(0,0) at 2^-7 there)
        lv, vmax = a.coarse_lo.split(',')
        coarse.append(dict(name='c%slo' % lv, level=int(lv), nxc=a.nxc, mmax=0, chunk=a.chunk_coarse, vmax=vmax))
    cfg = dict(version=1, case=CASE, layout=LAYOUT, ustar=str(USTAR), cover=os.path.abspath(a.cover),
               cover_md5=md5f(a.cover), scale=a.scale, nx=a.nx, coarse=coarse, m0=a.m0, chunk_cells=a.chunk_cells,
               cells=a.cells if not a.cells.startswith('@') else 'file:' + md5f(a.cells[1:]), ncells=len(rows),
               blocks=a.blocks, vmode=a.vmode, created=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    cfg['background'] = bg_spec(a.blocks, run)
    eng = code_md5s()
    cfg['engine'] = eng; cfg['engine_digest'] = digest(eng)
    cfg['provider_md5'] = eng['e2prov.py'] if 'e2prov.py' in eng else None
    atomic_json(os.path.join(run, 'config.json'), cfg)
    cells = [(int(r), float(boxes[r][0]), float(boxes[r][1]), float(boxes[r][2]), float(boxes[r][3]), int(depth[r]), -1)
             for r in rows]
    meta = plan_level(run, cfg, cells, 0)
    print('init %s: %s' % (run, json.dumps(meta)))


def bg_spec(blocks, run):
    P = json.load(open(os.path.join(HERE, 'bg', 'p1A_config.json')))
    spec = dict(case_dir=P['case_dir'], cfg=P['cfg'], background=P['background'],
                case_txt_md5=None, digests_md5=md5f(os.path.join(P['case_dir'], 'digests.txt')),
                cfg_md5=md5f(P['cfg']))
    if blocks == 'p1A':
        npz = os.path.join(HERE, 'bg', 'case_cache_p1A.npz')
        Z = np.load(npz, allow_pickle=True)
        bl = Z['blocks'].item()
        spec['npz'] = npz; spec['npz_md5'] = md5f(npz)
        spec['block_md5'] = {'%d_%d_%s' % k: md5f(v['path']) for k, v in sorted(bl.items())}
        spec['case_sha'] = str(Z['case_sha'])
    else:
        spec['npz'] = os.path.join(run, 'bg', 'case_cache.npz'); spec['store'] = os.path.join(run, 'bg', 'blocks')
    return spec


# ----------------------------------------------------------------------------------------------- work
_CASE = {}


def prod_case(cfg, engine):
    """production's g-hat (prodbg.Case) with WP-GF's fix installed in this process; engine 'cpl0' or 'cpf0'"""
    if 'case' in _CASE:
        return _CASE['case']
    root = CPL0 if engine == 'cpl0' else CPF0
    for p in (os.path.join(root, 'eng'), root):
        if p not in sys.path:
            sys.path.insert(0, p)
    import prodbg as PB
    assert os.path.dirname(os.path.abspath(PB.__file__)) == root, PB.__file__
    for nm, want in GF_MD5.items():
        got = md5f(os.path.join(GFDIR, nm))
        if got != want:
            raise SystemExit('gf/%s md5 %s, pinned %s' % (nm, got, want))
    if GFDIR not in sys.path:
        sys.path.append(GFDIR)
    import gffix as GF
    GF.install('all')
    B = cfg['background']
    if not os.path.exists(B['npz']):
        os.makedirs(os.path.dirname(B['npz']), exist_ok=True)
    case = PB.Case(os.path.join(B['case_dir'], 'case.txt'), B['cfg'], LAYOUT, digests=os.path.join(B['case_dir'], 'digests.txt'),
                   npz=B['npz'], store=B.get('store'))
    assert 'prod:' + case.case_sha == B['background'], (case.case_sha, B['background'])
    _CASE['case'] = case
    return case


def fine_names(cfg):
    out = UPPER_B + ['sqcO3', 'T_lo', 'lamM_lo', 'Krec0']
    out += ['Eo_%d_%s' % (k, CASE) for k in (0, 2, 3)] + ['Ei_%d_%s' % (k, CASE) for k in (1, 2, 3)]
    return out


def is_lower(k):
    return k.startswith(('T_lo', 'lamM_lo', 'Eo_', 'Ei_'))


def run_cpl(bg, boxes, want, mmax, batch, vmode):
    """cpl.cell_quantities with the vertex bound; a batch that raises is halved, a single box that still raises gets
    +inf (upper) or 0 (lower), as cplmod does"""
    for p in (os.path.join(CPL0, 'eng'), CPL0, HERE):
        if p not in sys.path:
            sys.path.insert(0, p)
    import cpl, cplv
    import tmk as TK
    TK.set_order(3)
    cplv.install(vmode)
    n = len(boxes); res = {}; nfail = [0]

    def go(ids):
        try:
            o = cpl.cell_quantities(bg, boxes[ids], [CASE], N=4, mmax=mmax, want=want, batch=len(ids))
        except (AssertionError, FloatingPointError, ValueError, ZeroDivisionError, OverflowError, np.linalg.LinAlgError) as e:
            if len(ids) == 1:
                sys.stderr.write('e2: box failed (%s); written as the trivial end\n' % e); nfail[0] += 1
                return
            h = len(ids) // 2
            go(ids[:h]); go(ids[h:]); return
        for k, v in o.items():
            if k not in res:
                res[k] = np.full(n, 0.0 if is_lower(k) else np.inf)
            v = np.asarray(v, float)
            res[k][ids] = np.where(np.isfinite(v), v, 0.0 if is_lower(k) else np.inf)   # lower ends here are >= 0
        if vm('VmRSS') > MEMLIM:
            raise MemoryError('VmRSS %d MB above %d' % (vm('VmRSS'), MEMLIM))

    for b0 in range(0, n, batch):
        go(np.arange(b0, min(n, b0 + batch)))
    return res, nfail[0]


def run_cpf(bg, boxes, mmax, batch):
    """cpfq.cell_F (WP-CPF2's fast route, the frozen p1A copy) as cpfmod2._compute: halving, +inf for a box that fails"""
    for p in (os.path.join(CPF0, 'eng'), CPF0):
        if p not in sys.path:
            sys.path.insert(0, p)
    import cpfq
    import tmk as TK
    TK.set_order(3)
    KAPPA = ('p', 'm', 'par', '0')
    names = []
    for m in range(mmax + 1):
        names += ['F_%d_%s' % (m, k) for k in KAPPA] + ['FD_%d' % m, 'FY_%d' % m]
    n = len(boxes); res = {k: np.full(n, np.inf) for k in names}; nfail = [0]

    def go(ids):
        try:
            o = cpfq.cell_F(bg, boxes[ids], mmax=mmax, batch=len(ids), want_FD=True)
        except (AssertionError, FloatingPointError, ValueError, ZeroDivisionError, OverflowError, np.linalg.LinAlgError) as e:
            if len(ids) == 1:
                sys.stderr.write('e2: box failed in cpf (%s); +inf\n' % e); nfail[0] += 1
                return
            h = len(ids) // 2
            go(ids[:h]); go(ids[h:]); return
        for m in range(mmax + 1):
            o['FY_%d' % m] = o['F_%d_0' % m]
        for k in names:
            v = np.asarray(o[k], float)
            res[k][ids] = np.where(np.isfinite(v), v, np.inf)
        if vm('VmRSS') > MEMLIM:
            raise MemoryError('VmRSS %d MB above %d' % (vm('VmRSS'), MEMLIM))

    cap = {0: 8, 1: 1, 2: 1, 3: 1}[mmax]
    for b0 in range(0, n, min(batch, cap)):
        go(np.arange(b0, min(n, b0 + min(batch, cap))))
    return res, nfail[0]


def tier_files(run, lev, tier, cfg):
    d = os.path.join(run, lname(lev))
    if tier in ('fine', 'fF'):
        return os.path.join(d, 'plan.npz'), os.path.join(d, 'out', tier)
    t, cname = tier[:2], tier[3:]          # 'cM:c6' / 'cF:c6'
    return os.path.join(d, 'coarse_%s.npz' % cname), os.path.join(d, 'out', tier.replace(':', '_'))


def cmd_work(a):
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    eng = code_md5s()
    if digest(eng) != cfg['engine_digest']:
        bad = [k for k in set(eng) | set(cfg['engine']) if eng.get(k) != cfg['engine'].get(k)]
        raise SystemExit('the engine differs from the run\'s record: %s' % bad)
    tier = a.tier
    if tier in ('cM', 'cF'):
        tier = '%s:%s' % (tier, a.ctier or cfg['coarse'][0]['name'])
    pf, od = tier_files(run, a.level, tier, cfg)
    if not complete(pf):
        raise SystemExit('%s missing or damaged' % pf)
    P = np.load(pf); os.makedirs(od, exist_ok=True)
    chunks = P['chunk']; nch = int(chunks.max()) + 1 if len(chunks) else 0
    pi, pn = (int(x) for x in a.part.split('/'))
    engine = 'cpf0' if tier.startswith(('cF', 'fF')) else 'cpl0'
    case = prod_case(cfg, engine)
    done = 0; t_all = time.process_time()
    for ch in range(nch):
        if ch % pn != pi:
            continue
        fn = os.path.join(od, 'c%05d.npz' % ch)
        if complete(fn):
            continue
        if a.max_chunks and done >= a.max_chunks:
            break
        ids = np.nonzero(chunks == ch)[0]
        boxes = P['box'][ids]; el = P['elem'][ids]
        assert np.all(el == el[0]), 'a chunk spans two elements'
        bg = case.bg(int(el[0][0]), int(el[0][1]))
        t0 = time.process_time(); w0 = time.time()
        if tier == 'fine':
            want = ('M', 'B') if cfg['m0'] == 'fine' else ('B',)
            res, nf = run_cpl(bg, boxes, want, 0, a.batch, cfg['vmode'])
        elif tier == 'fF':
            res, nf = run_cpf(bg, boxes, 0, a.batch)
        elif tier.startswith('cM'):
            tdef = [t for t in cfg['coarse'] if t['name'] == tier[3:]][0]
            res, nf = run_cpl(bg, boxes, ('M',), tdef['mmax'], a.batch, cfg['vmode'])
        else:
            tdef = [t for t in cfg['coarse'] if t['name'] == tier[3:]][0]
            res, nf = run_cpf(bg, boxes, tdef['mmax'], a.batch)
        cpu = time.process_time() - t0
        meta = dict(run=run, tier=tier, level=a.level, chunk=ch, boxes=len(ids), cpu=cpu, wall=time.time() - w0,
                    failed_boxes=nf, vmhwm_mb=vm('VmHWM'), engine_digest=cfg['engine_digest'], cover_md5=cfg['cover_md5'],
                    background=cfg['background']['background'], plan_sha256=open(pf + '.sha256').read().split()[0],
                    host_time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
        atomic_savez(fn, ids=ids, meta=np.array(json.dumps(meta)), **{k: np.asarray(v, float) for k, v in res.items()})
        done += 1
        print('%s %s L%02d chunk %d: %d boxes, %.1f CPU-s (%.2f per box), %d failed, VmHWM %d MB' % (
            time.strftime('%H:%M:%S', time.gmtime()), tier, a.level, ch, len(ids), cpu, cpu / max(len(ids), 1), nf,
            vm('VmHWM')), flush=True)
    print('work %s: %d chunks written, %.1f CPU-s' % (tier, done, time.process_time() - t_all))


# ----------------------------------------------------------------------------------------------- assemble
R2_UP = UPPER_B + ['sqcO3'] + ['M_%d_%d' % (m, k) for m in range(4) for k in range(3)] + \
    ['F_%d_%d' % (m, k) for m in range(4) for k in range(4)] + ['H_%d' % m for m in range(4)]
R2_LO = ['Eo_%d' % k for k in range(4)] + ['Ei_%d' % k for k in range(4)]


def r2_source(name):
    """WPE's name -> (tier kind, the computed key): adapters.wpe_map's correspondence (prov0/adapters.py)"""
    if name.startswith('B_'):
        return 'fine', '%s_%s' % (name, CASE)
    if name == 'sqcO3':
        return 'fine', 'sqcO3'
    if name in ('Eo_1', 'Ei_0'):
        return 'zero', None
    if name.startswith(('Eo_', 'Ei_')):
        return 'fine', '%s_%s' % (name, CASE)
    if name.startswith('M_'):
        return 'M', 'M_%s_%s' % (name[2], ('p', 'm', 'par')[int(name[4])])
    if name.startswith('F_'):
        return 'F', 'F_%s_%s' % (name[2], ('p', 'm', 'par', '0')[int(name[4])])
    if name.startswith('H_'):
        return 'M', name
    raise KeyError(name)


def load_tier(run, lev, tier, cfg):
    """(plan, values {key: (nbox,)}, account) for a tier of a level; refuses a missing or damaged chunk"""
    pf, od = tier_files(run, lev, tier, cfg)
    P = np.load(pf)
    nch = int(P['chunk'].max()) + 1 if len(P['chunk']) else 0
    vals = {}; seen = np.zeros(len(P['chunk']), np.int64); cpu = 0.0; hwm = 0; nf = 0
    for ch in range(nch):
        fn = os.path.join(od, 'c%05d.npz' % ch)
        if not complete(fn):
            return P, None, dict(missing=fn)
        Z = np.load(fn); ids = Z['ids']; meta = json.loads(str(Z['meta']))
        if meta['engine_digest'] != cfg['engine_digest'] or meta['plan_sha256'] != open(pf + '.sha256').read().split()[0]:
            raise SystemExit('%s: not bound to this run (engine or plan differs)' % fn)
        if not np.array_equal(np.sort(ids), np.nonzero(P['chunk'] == ch)[0]):
            raise SystemExit('%s: ids differ from the plan' % fn)
        seen[ids] += 1; cpu += meta['cpu']; hwm = max(hwm, meta['vmhwm_mb']); nf += meta['failed_boxes']
        for k in Z.files:
            if k in ('ids', 'meta'):
                continue
            if k not in vals:
                vals[k] = np.full(len(P['chunk']), np.nan)
            vals[k][ids] = Z[k]
    assert np.all(seen == 1), 'a box is in no chunk output, or in two'
    return P, vals, dict(cpu=cpu, vmhwm_mb=hwm, failed_boxes=nf, chunks=nch, boxes=len(seen))


def cmd_assemble(a):
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    lev = a.level; d = os.path.join(run, lname(lev))
    P, F, accF = load_tier(run, lev, 'fine', cfg)
    if F is None:
        raise SystemExit('fine tier incomplete: %s' % accF['missing'])
    cells = P['cells']; nc = len(cells); nx = len(P['xs']) - 1
    pos = {int(r): k for k, r in enumerate(cells)}
    cidx = np.array([pos[int(r)] for r in P['cell']], np.int64)
    pc = P['piece']
    # coverage: every (cell, piece) has its fine boxes, every box belongs to one (cell, piece)
    cnt = np.zeros((nc, nx), np.int64)
    np.add.at(cnt, (cidx, pc), 1)
    assert np.all(cnt == P['nbox'][:, None]), 'a cell piece lacks a planned box'
    out = {}; src = {}
    for name in R2_UP + R2_LO:
        kind, key = r2_source(name)
        low = name in R2_LO
        if kind == 'zero':
            out[name] = np.zeros((nc, nx)); src[name] = 'zero'; continue
        cands = []
        if kind == 'fine' or (kind in ('M', 'F') and cfg['m0'] == 'fine' and name[2] == '0'):
            tier = 'fine' if kind != 'F' else 'fF'
            if tier == 'fF':
                _, FF, acc = load_tier(run, lev, 'fF', cfg)
                vals = FF
            else:
                vals = F
            if vals is not None and key in vals:
                v = vals[key]
                A = np.full((nc, nx), -np.inf)
                if low:
                    np.maximum.at(A, (cidx, pc), -v); A = -A        # min over the boxes of the piece
                else:
                    np.maximum.at(A, (cidx, pc), v)
                cands.append(A)
        if kind in ('M', 'F') and lev == 0:
            for tdef in cfg['coarse']:
                if int(name[2]) > tdef['mmax']:
                    continue
                tier = ('cM:' if kind == 'M' else 'cF:') + tdef['name']
                Pc, V, acc = load_tier(run, lev, tier, cfg)
                if V is None or key not in V:
                    continue
                v = V[key][Pc['inc_coarse']]
                fb = Pc['inc_fine']
                A = np.full((nc, nx), -np.inf)
                np.maximum.at(A, (cidx[fb], pc[fb]), v)
                # a coarse tier restricted in v (vmax) does not cover every fine box: only pieces all of whose fine
                # boxes it met may use it
                hit = np.zeros(len(pc), bool); hit[fb] = True
                full = np.ones((nc, nx), bool)
                np.logical_and.at(full, (cidx, pc), hit)
                A = np.where(full, A, np.inf)
                cands.append(A)
        if not cands:
            out[name] = np.full((nc, nx), -np.inf if low else np.inf); src[name] = 'none'; continue
        out[name] = (np.max if low else np.min)(np.stack(cands), axis=0)
        src[name] = kind
    # Lemma 3: a child's ends intersected with its parent's (levels >= 1)
    if lev > 0:
        pf = os.path.join(run, lname(lev - 1), 'assembled.npz')
        if not complete(pf):
            raise SystemExit('%s missing or damaged' % pf)
        prev = np.load(pf)
        if json.loads(str(prev['meta']))['engine_digest'] != cfg['engine_digest']:
            raise SystemExit('%s: not bound to this run' % pf)
        ppos = {int(r): k for k, r in enumerate(prev['cells'])}
        pidx = np.array([ppos[int(p)] for p in P['parent']], np.int64)
        xp, xc = prev['xs'], P['xs']                  # the child's x pieces refine the parent's (x_pieces(k nx) contains x_pieces(nx))
        jp = np.searchsorted(xp, xc[:-1], side='right') - 1
        assert np.all(xp[jp] <= xc[:-1]) and np.all(xc[1:] <= xp[jp + 1]), 'a child x piece is not inside a parent piece'
        for name in R2_UP:
            out[name] = np.minimum(out[name], prev[name][pidx][:, jp])
        for name in R2_LO:
            out[name] = np.maximum(out[name], prev[name][pidx][:, jp])
    acc = dict(fine=accF, parent_sha256=open(os.path.join(run, lname(lev - 1), 'assembled.npz.sha256')).read().split()[0]
               if lev > 0 else None)
    meta = dict(level=lev, cells=nc, nx=nx, sources=src, cover_md5=cfg['cover_md5'], engine_digest=cfg['engine_digest'],
                background=cfg['background']['background'], provider_md5=md5f(os.path.join(HERE, 'e2prov.py')),
                e2_md5=md5f(os.path.abspath(__file__)), account=acc,
                infinite_upper=int(sum(np.sum(~np.isfinite(out[n])) for n in R2_UP)),
                time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    atomic_savez(os.path.join(d, 'assembled.npz'), cells=cells, cellbox=P['cellbox'], depth=P['depth'], parent=P['parent'],
                 xs=P['xs'], meta=np.array(json.dumps(meta)), **out)
    print('assembled %s L%02d: %d cells x %d pieces, %d infinite upper ends; sources %s' % (
        run, lev, nc, nx, meta['infinite_upper'], json.dumps(src)))


# ----------------------------------------------------------------------------------------------- R2 and splits
def cmd_r2(a):
    import e2prov
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    res = e2prov.run_r2(run, cfg, a.level, a.s)
    print(json.dumps({k: v for k, v in res.items() if k not in ('lam',)}, default=float))


def cmd_split(a):
    slabg, ratetest, _ = r2_modules()
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    R = np.load(os.path.join(run, lname(a.level), 'r2_s%g.npz' % a.s))
    A = np.load(os.path.join(run, lname(a.level), 'assembled.npz'))
    ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
    dom = slabg.Domain(USTAR, VSTAR); C = slabg.Cells(dom)
    meta_r = json.loads(str(R['meta']))
    if meta_r['engine_digest'] != cfg['engine_digest'] or meta_r['assembled_sha256'] != open(
            os.path.join(run, lname(a.level), 'assembled.npz.sha256')).read().split()[0]:
        raise SystemExit('the R2 file is not bound to this level\'s assembly')
    fail = np.nonzero(~(R['lam'] <= 1.0))[0]
    nxt = []; base = int(1e7) * (a.level + 1)
    k = 0; stuck = []
    for f in fail:
        u0, u1, v0, v1 = A['cellbox'][f]; dp = int(A['depth'][f])
        i = C.add(float(u0), float(u1), float(v0), float(v1), dp)
        kd = kids(C, i) if dp < a.dmax else []
        if not kd:
            stuck.append(int(A['cells'][f])); continue
        for c in kd:
            nxt.append((base + k, C.u0[c], C.u1[c], C.v0[c], C.v1[c], C.depth[c], int(A['cells'][f]))); k += 1
    if not nxt:
        print('nothing to split at level %d (failing %d, at dmax or unsplittable %d)' % (a.level, len(fail), len(stuck)))
        return
    nx = len(A['xs']) - 1
    nxc = nx * a.nx_mult
    meta = plan_level(run, cfg, nxt, a.level + 1, nx=nxc)
    atomic_json(os.path.join(run, lname(a.level + 1), 'split.json'), dict(
        from_level=a.level, s=a.s, failing=[int(A['cells'][f]) for f in fail], stuck=stuck, children=len(nxt), nx=nxc,
        r2_sha256=open(os.path.join(run, lname(a.level), 'r2_s%g.npz.sha256' % a.s)).read().split()[0]))
    print('split: %d failing cells at level %d -> %d children planned at level %d: %s' % (
        len(fail), a.level, len(nxt), a.level + 1, json.dumps(meta)))


def kids(C, i):
    """the children of cell i: slabg.Cells.children when both float midpoints fall strictly inside; otherwise the two
    halves along the side that can be split (WPE-K's r2cover.kids: the cover's first column [-10, -9.999999999999998]
    cannot be split in u); [] if neither side can.  Children lie in the parent and cover its part in D^kappa (a quadrant
    with an empty polygon is outside D^kappa and is not made: slabg.Cells.add returns None)."""
    if C.splittable(i):
        return C.children(i)
    if C.kids[i] is None:
        u0, u1, v0, v1 = C.u0[i], C.u1[i], C.v0[i], C.v1[i]
        um = 0.5 * (u0 + u1); vm = 0.5 * (v0 + v1)
        if v0 < vm < v1:
            ks = [C.add(u0, u1, v0, vm, C.depth[i] + 1), C.add(u0, u1, vm, v1, C.depth[i] + 1)]
        elif u0 < um < u1:
            ks = [C.add(u0, um, v0, v1, C.depth[i] + 1), C.add(um, u1, v0, v1, C.depth[i] + 1)]
        else:
            ks = []
        C.kids[i] = [k for k in ks if k is not None]
    return C.kids[i]


def cmd_verify(a):
    """the covering check: level 0 holds every listed cover cell once; at each level every (cell, x piece) has all its
    planned boxes computed once (load_tier) and the R2 file is bound to that level's assembly; every child's parent failed
    at the level before, and the children of each parent are exactly kids(parent) (they tile its part in D^kappa); a
    cell is a leaf when it passes or was not split.  Prints per original cover cell PASS (every leaf passes) or FAIL."""
    slabg, ratetest, _ = r2_modules()
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    ok = True
    if md5f(cfg['cover']) != cfg['cover_md5']:
        print('FAIL cover md5'); ok = False
    Z = np.load(cfg['cover']); boxes = Z['boxes']
    want = parse_cells(cfg['cells'], len(boxes)) if not str(cfg['cells']).startswith('file:') else None
    ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
    dom = slabg.Domain(USTAR, VSTAR); C = slabg.Cells(dom)
    lev = 0; parent_fail = None; root = {}; status = {}; byid = {}
    while os.path.exists(os.path.join(run, lname(lev), 'plan.npz')):
        d = os.path.join(run, lname(lev))
        P, F, acc = load_tier(run, lev, 'fine', cfg)
        if F is None:
            print('L%02d: fine tier incomplete (%s)' % (lev, acc['missing'])); ok = False; break
        cells = [int(r) for r in P['cells']]
        if len(set(cells)) != len(cells):
            print('FAIL L%02d: a cell twice' % lev); ok = False
        pos = {r: k for k, r in enumerate(cells)}
        cnt = np.zeros((len(cells), len(P['xs']) - 1), np.int64)
        np.add.at(cnt, (np.array([pos[int(r)] for r in P['cell']]), P['piece']), 1)
        if not np.all(cnt == P['nbox'][:, None]):
            print('FAIL L%02d: a cell piece lacks a box' % lev); ok = False
        rf = os.path.join(d, 'r2_s%g.npz' % a.s)
        if not complete(rf):
            print('L%02d: no complete R2 file at s = %g' % (lev, a.s)); ok = False; break
        R = np.load(rf); mr = json.loads(str(R['meta']))
        if mr['assembled_sha256'] != open(os.path.join(d, 'assembled.npz.sha256')).read().split()[0] or \
                mr['engine_digest'] != cfg['engine_digest'] or mr['cover_md5'] != cfg['cover_md5']:
            print('FAIL L%02d: R2 file not bound to the assembly' % lev); ok = False
        if [int(r) for r in R['cells']] != cells:
            print('FAIL L%02d: R2 cells differ from the plan' % lev); ok = False
        lam = dict(zip(cells, R['lam']))
        if lev == 0:
            if want is not None and sorted(cells) != sorted(want):
                print('FAIL L00: the planned cells are not the listed cover cells (%d vs %d)' % (len(cells), len(want))); ok = False
            for r in cells:
                u0, u1, v0, v1 = boxes[r]
                byid[r] = C.add(float(u0), float(u1), float(v0), float(v1), int(Z['depth'][r])); root[r] = r
        else:
            kids_of = {}
            for k, r in enumerate(cells):
                kids_of.setdefault(int(P['parent'][k]), []).append((r, tuple(float(x) for x in P['cellbox'][k])))
            for pr, ch in kids_of.items():
                if parent_fail is None or pr not in parent_fail:
                    print('FAIL L%02d: parent %d did not fail at level %d' % (lev, pr, lev - 1)); ok = False; continue
                want_b = sorted((C.u0[c], C.u1[c], C.v0[c], C.v1[c]) for c in kids(C, byid[pr]))
                if sorted(b for _, b in ch) != want_b:
                    print('FAIL L%02d: the children of %d are not its kids' % (lev, pr)); ok = False
                for r, b in ch:
                    byid[r] = [c for c in kids(C, byid[pr]) if (C.u0[c], C.u1[c], C.v0[c], C.v1[c]) == b][0]
                    root[r] = root[pr]
            for pr in parent_fail or ():
                if pr not in kids_of:
                    status.setdefault(root[pr], []).append((pr, 'FAIL-UNSPLIT'))
        for r in cells:
            if lam[r] <= 1.0:
                status.setdefault(root[r], []).append((r, 'PASS'))
        parent_fail = {r for r in cells if not lam[r] <= 1.0}
        print('L%02d: %d cells, %d pass, %d fail at s = %g' % (lev, len(cells), len(cells) - len(parent_fail), len(parent_fail), a.s))
        lev += 1
    for pr in parent_fail or ():
        status.setdefault(root[pr], []).append((pr, 'FAIL-OPEN'))
    roots = sorted(r for r in root if root[r] == r)
    npass = sum(1 for r in roots if all(st == 'PASS' for _, st in status.get(r, [('?', 'NONE')])))
    print('cover cells %d: %d certified (every leaf passes), %d not; structure %s' % (
        len(roots), npass, len(roots) - npass, 'OK' if ok else 'FAILED'))
    atomic_json(os.path.join(run, 'verify_s%g.json' % a.s), dict(ok=ok, roots=len(roots), certified=npass, s=a.s,
                status={str(r): status.get(r, []) for r in roots}, time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    return ok and npass == len(roots)


def cmd_status(a):
    run = os.path.abspath(a.run); cfg = json.load(open(os.path.join(run, 'config.json')))
    for d in sorted(glob.glob(os.path.join(run, 'L??'))):
        lev = int(d[-2:])
        tiers = ['fine'] + (['fF'] if cfg['m0'] == 'fine' else []) + \
            ['%s:%s' % (k, t['name']) for t in cfg['coarse'] for k in ('cM', 'cF')]
        for t in tiers:
            pf, od = tier_files(run, lev, t, cfg)
            if not os.path.exists(pf):
                continue
            P = np.load(pf); nch = int(P['chunk'].max()) + 1 if len(P['chunk']) else 0
            fs = [os.path.join(od, 'c%05d.npz' % c) for c in range(nch)]
            done = [f for f in fs if os.path.exists(f + '.sha256')]
            cpu = sum(json.loads(str(np.load(f)['meta']))['cpu'] for f in done)
            nb = sum(json.loads(str(np.load(f)['meta']))['boxes'] for f in done)
            print('L%02d %-8s chunks %d/%d boxes %d/%d CPU-s %.0f (%.2f per box)' % (
                lev, t, len(done), nch, nb, len(P['chunk']), cpu, cpu / max(nb, 1)))
        for f in sorted(glob.glob(os.path.join(d, 'r2_s*.json'))):
            r = json.load(open(f))
            print('L%02d R2 s=%g: %d cells, %d fail, max lam %.6f' % (lev, r['s'], r['cells'], r['fail'], r['max']))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('init'); p.add_argument('run'); p.add_argument('--cover', required=True)
    p.add_argument('--cells', default='all'); p.add_argument('--nx', type=int, default=16)
    p.add_argument('--nxc', type=int, default=8); p.add_argument('--coarse', type=int, default=6)
    p.add_argument('--coarse-lo', default=None, help='LEVEL,VMAX: an extra m = 0 coarse tier below v = VMAX')
    p.add_argument('--m0', choices=('coarse', 'fine'), default='coarse')
    p.add_argument('--chunk-cells', type=int, default=2); p.add_argument('--chunk-coarse', type=int, default=8)
    p.add_argument('--blocks', choices=('p1A', 'own'), default='p1A'); p.add_argument('--scale', type=float, default=1.01)
    p.add_argument('--vmode', choices=('min', 'vertex', 'std'), default='min')
    p = sp.add_parser('work'); p.add_argument('run'); p.add_argument('tier', choices=('fine', 'fF', 'cM', 'cF'))
    p.add_argument('--level', type=int, default=0); p.add_argument('--part', default='0/1')
    p.add_argument('--max-chunks', type=int, default=0); p.add_argument('--batch', type=int, default=16)
    p.add_argument('--ctier', default=None, help='the coarse tier by name (default: the first)')
    p = sp.add_parser('assemble'); p.add_argument('run'); p.add_argument('--level', type=int, default=0)
    p = sp.add_parser('r2'); p.add_argument('run'); p.add_argument('--level', type=int, default=0)
    p.add_argument('--s', type=float, default=1.0)
    p = sp.add_parser('split'); p.add_argument('run'); p.add_argument('--level', type=int, default=0)
    p.add_argument('--s', type=float, default=1.0); p.add_argument('--dmax', type=int, default=12)
    p.add_argument('--nx-mult', type=int, default=1, help='the children\'s x pieces: the parent\'s number times this')
    p = sp.add_parser('status'); p.add_argument('run')
    p = sp.add_parser('verify'); p.add_argument('run'); p.add_argument('--s', type=float, default=1.0)
    a = ap.parse_args(argv)
    r = {'init': cmd_init, 'work': cmd_work, 'assemble': cmd_assemble, 'r2': cmd_r2, 'split': cmd_split,
         'status': cmd_status, 'verify': cmd_verify}[a.cmd](a)
    if a.cmd == 'verify':
        sys.exit(0 if r else 1)


if __name__ == '__main__':
    main()
