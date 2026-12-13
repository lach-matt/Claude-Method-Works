"""seta0.py (WP-F2, 2026-12-13): a proved upper bound on s_eta0 for case (1, D_A) from the store, as one step of the
provider pass (after F1-c of R-WP-F1's run procedure).

Text: reader/chapters/87-ten-l5.md (md5 102eaeba528380ac7603eeddbef2c08b); line numbers are of that file.
  s_eta0 := sup_(p in D^kappa) nu^-2 C_((inf,0),nu)^(0)(p)                              (eq:tl5-hfq-constants 6314-6315)
  C_((inf,0),nu)(p) = fx max(C_(P,0)^0, C_(1,0)(nu), 4 k1(p) max(C_(0,0)^h, C_(0,0), C_(1,0)(nu)))
      graded form 5316 with (2 M^(0))^1/2 = 4; factor 2 -> (1 - x^z)^-1 (6656-6694) -> fx := (1 - x^psi_q)^-1 (9565-9567);
      2 C_(0,0) -> C_(P,0)^0 := max(g1 C_(0,0)^h, C_(0,0)), and max(C_(0,0)^h, C_(0,0)) in the parts with eta0
      (def:tl5-hff-constants 7967-7972); g1 := 1 + 2 s_flat (5623);
      k1(p) = k1^(0,nu,p,aleph) = k_sharp K_rec (1 + nu^1/2 z') + (1 - s1)^-1 nu^1/2 r_sharp (6865; alpha^(0,nu,aleph) = 0,
      11898-11902), formed here in arb from cinf.py's per-cell k_sharp K_rec, z', r_sharp (R-WP-F1's fixed cinf.py).
  The constants on S_a at index d (def:tl5-hfd-constants 7404-7408, over def:tl5-hfp-constants 6884-6888 and
  lem:tl5-hfp-abs (c) 6928-6937; the intrinsic forms of lem:tl5-hft-face 5994-6003; base forms 4348, 4505):
      C_(0,0)^2     = 86 pi^2 C_(E,0)(y)^2   T(y)^2   w0(p)^4 sup_(S_a) v0^4
      C_(0,0)^h^2   = 86 pi^2 C_(E,0)(y^h)^2 T(y^h)^2 w0(p)^4 sup_(S_a) v0^4               (lem:tl5-hff-zero 7962-7964)
      C_(1,0)(nu)^2 = 86 pi^2 C_(E,0)(y)^2   T(y)^2   w0(p)^6 sup_(S_a) v0^6 (1 + 6 Lambda_2^nu)^2
  T(y)^2 := (nu^2 y0 + 6 nu y1 + 36)/43 (6884-6886, the steps of lem:tl5-hfq-theta); Lambda_2^nu := max(nu Lambda_1,
  nu^3/2 Lambda_2) (5646), evaluated at the points of S_a (5724-5725); C_(E,0)(y)^2 = (1/(2 pi^2)) sum_n (n+1)^2/(y0 +
  y1 n(n+2) + n^2 (n+2)^2) (lem:tl5-hfd-leaf); S_a := {tau1(p)} x {1/2} x S^3 (4343).  One form h0 per inequality
  (lem:tl5-hfe-face 7503-7540; index j, lem:tl5-hfj-face (b) 9205-9214): C_(0,0), C_(0,0)^h take the form of the
  zeroth-order step, C_(1,0) that of the first-order step; PORT-B uses one family for both, SEL[k, j] per face piece.
Choices taken from PORT-B and F, not made here: y0 = mu^-2, y1 = mu^-1, y0^h = 0.01 mu^-2 (CASES), the 169 candidate
forms and their per-piece selection SEL, s_flat = 3e-4, theta = 11/16 (nu = mu^theta).  FLOAT inputs: fx and s1 (from
the cells file, as F and cinf.py take them).

How: (1) the provider's EntryP0 is built exactly as wscan.py builds F's entry (cs3 installed, face grid (64, 32, 8),
refinement nref 12): this fixes the cover, the candidate forms, SEL, the slabs and the thresholds; that the build is F's is
checked by reproducing the cells file's C_S^f and C_S^h on every query cell bit for bit.  (2) N0 cells: degenerate in
sigma (sigma = -1 is v = 1/2), a t grid over dom.t_range() (which covers u in [-10, u*]) times an x grid over [-1, 1],
checked to cover N0 cap D-bar; their v0^2 upper ends (cs.form_v0w0 on PORT-B's cell enclosures) give, per used form c
and slab k, NT4[c, k] >= sup v0^4 and NT6[c, k] >= sup v0^6 over S_a for every a in slab k (a cell holding a point of
S_a has a in its tau1 range).  (3) Lambda_1, Lambda_2 per slab from the store (storeprov.Store.enclose of let:L1,
let:L2 over the box u in slab k, v = 1/2, x in [-1, 1]).  (4) Per query cell (the F1-c cells, checked to tile the query
loop's start grid) and per face piece (k, j) it meets, w0(p)^2 of form SEL[k, j] on the cell, and the three constants
as above, the maximum over pieces.  (5) C_((inf,0),nu) per cell and s_eta0 = max over cells of nu^-2 C_((inf,0),nu).
Every scalar step is in arb (python-flint) and every float handed on is an upper end taken outward (up()).

usage: seta0.py --selftest                          (exit 0 only if every test passes and every negative control fails)
       seta0.py run CELLS.npz CINF.npz STORE OUT_PREFIX [--theta 11/16] [--s1-file F.json] [--nt 512] [--nx 8]
                [--s1-eval MODEL,MAXLEV] [--rterm 2.126e-18] [--thetas 1/2,5/8,...|none]
       --thetas: the same bound also at these theta (default: the rows of WPH/1's case files), in by_theta.
       env WPF1_PROV: the provider directory (WP-PROV2's prov_p1A2 or a frozen copy of it); required for run.
       Writes OUT_PREFIX.npz and OUT_PREFIX.json; refuses either if it exists."""
import sys, os, json, math, time, hashlib, resource
from fractions import Fraction as Fr
import numpy as np
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT_MD5 = '102eaeba528380ac7603eeddbef2c08b'
U53 = 2.0 ** -53
OUTWARD = True          # selftest break 'no_outward': False hands on the double nearest the midpoint
BREAK = set()           # selftest breaks; empty in every run
CASE_MU = '1e-05'       # case (1, D_A) (portrun.CASES)
CASE_Y0H = 0.01
SFLAT = '3e-4'
RTERM = 2.126e-18       # eta0^sharp's r term (FLOAT, the brief)
S1_MODEL = 1.16365e-4   # the brief's model s1; the maxlev s1 is about 5,040 times smaller
H_THETAS = ('1/2', '5/8', '11/16', '3/4', '13/16', '7/8', '1')     # the theta rows of WPH/1's case files


def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
def sha256(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


class Refused(Exception):
    pass


# ------------------------------------------------------------------ balls
def P():
    ctx.prec = max(ctx.prec, 128)           # storeprov sets 200 on import; never lower


def B(x):
    """the exact ball of a double (or an arb unchanged)"""
    if isinstance(x, arb): return x
    return arb(float(x))


def up(x):
    """a binary64 >= every point of the ball x (outward); with OUTWARD off, the double nearest the midpoint"""
    if isinstance(x, (float, int)) and not isinstance(x, bool):
        return float(x)
    if not x.is_finite(): return math.inf
    if not OUTWARD or 'no_outward' in BREAK:
        return float(x.mid())
    f = float(x.mid() + x.rad())
    while not (arb(f) >= x):
        f = math.nextafter(f, math.inf)
    return f


def amax(*a):
    return max(up(x) for x in a)


def frac_arb(q):
    q = Fr(q)
    return arb(q.numerator) / arb(q.denominator)


def nu_ball(mu_dec, theta):
    P()
    return frac_arb(Fr(mu_dec)) ** frac_arb(Fr(theta))


def pi2():
    P()
    return arb.pi() ** 2


# ------------------------------------------------------------------ the scalar constants
def ce0sq_ball(y0, y1, N=200000):
    """enclosure (lo, hi) of C_(E,0)(y)^2 = (1/(2 pi^2)) sum_(n>=0) (n+1)^2/(y0 + y1 n(n+2) + (n(n+2))^2) (lem:tl5-hfd-leaf).
    Partial sum to N-1 in arb; tail: with m = x(x+2), f_y(x) = (m+1)/(y0 + y1 m + m^2) <= f(x) = (m+1)/m^2 and f_y >=
    (1 - eps) f for x >= N, eps = (y0 + y1 N(N+2))/(N(N+2))^2; f_y decreases in m where m^2 + 2m >= y0 - y1 (checked for
    x >= N-1); so (1 - eps) int_N^inf f <= sum_(n>=N) f_y(n) <= int_(N-1)^inf f, int_A^inf f = (ln((A+2)/A) + 1/A +
    1/(A+2))/4."""
    P()
    y0q, y1q = Fr(float(y0)), Fr(float(y1))
    mN1 = (N - 1) * (N + 1)
    if not (Fr(mN1) ** 2 + 2 * mN1 >= y0q - y1q):
        raise Refused('ce0sq: f_y is not shown decreasing beyond N - 1 = %d' % (N - 1))
    a0, a1 = B(y0), B(y1)
    s = arb(0)
    for n in range(N):
        m = n * (n + 2)
        s += arb((n + 1) ** 2) / (a0 + a1 * m + arb(m) * m)

    def tail(A):
        A = arb(A)
        return (((A + 2) / A).log() + 1 / A + 1 / (A + 2)) / 4
    mN = N * (N + 2)
    eps = (a0 + a1 * mN) / (arb(mN) * mN)
    lo = (s + (1 - eps) * tail(N)) / (2 * pi2())
    hi = (s + tail(N - 1)) / (2 * pi2())
    lo_f = -up(-lo)
    return lo_f, up(hi)


def tsq(nu, y0, y1):
    """T(y)^2 at nu (6884-6886), a ball"""
    return (nu * nu * B(y0) + 6 * nu * B(y1) + 36) / 43


def lam2nu(nu, L1, L2):
    """Lambda_2^nu := max(nu Lambda_1, nu^3/2 Lambda_2) (5646), upper end"""
    return amax(nu * B(L1), nu * nu.sqrt() * B(L2))


def sa_consts(nu, ce_f, ce_h, y0, y1, y0h, NT4, NT6, lamnu):
    """per used form c and slab k: K00f, K00h (times w0^4 give C_(0,0)^2, C_(0,0)^h^2) and K10 (times w0^6 gives
    C_(1,0)(nu)^2); ce_f, ce_h upper ends of C_(E,0)(y)^2, C_(E,0)(y^h)^2.  Breaks: 'drop_T' (T(y)^2 dropped),
    'yh_half' (y0^h halved inside, C_(E,0)(y^h) re-enclosed)"""
    P()
    if 'yh_half' in BREAK:
        y0h = y0h / 2; ce_h = ce0sq_ball(y0h, y1)[1]
    Tf = tsq(nu, y0, y1); Th = tsq(nu, y0h, y1)
    if 'drop_T' in BREAK:
        Tf = Th = arb(1)
    c86 = 86 * pi2()
    af = c86 * B(ce_f) * Tf; ah = c86 * B(ce_h) * Th
    K00f, K00h, K10 = {}, {}, {}
    for c in NT4:
        n = len(NT4[c])
        K00f[c] = np.array([up(af * B(NT4[c][k])) for k in range(n)])
        K00h[c] = np.array([up(ah * B(NT4[c][k])) for k in range(n)])
        K10[c] = np.array([up(af * B(NT6[c][k]) * (1 + 6 * B(lamnu[k])) ** 2) if np.isfinite(lamnu[k]) else math.inf
                           for k in range(n)])
    return K00f, K00h, K10, dict(T2_y=up(Tf), T2_yh=up(Th), c86=up(c86))


def k1_ball(K, zp, rs, nu, s1):
    """k1^(0,nu,p,aleph) = K (1 + nu^1/2 z') + (1 - s1)^-1 nu^1/2 r_sharp (6865), upper end; K = k_sharp K_rec"""
    sn = nu.sqrt()
    return up(B(K) * (1 + sn * B(zp)) + sn * B(rs) / (1 - B(s1)))


def cinf0(C00, C00h, C10, k1, fx, g1):
    """C_((inf,0),nu) = fx max(max(g1 C00h, C00), C10, 4 k1 max(C00h, C00, C10)), upper end (inputs upper ends)"""
    CP00 = max(up(B(g1) * B(C00h)), C00)
    mx = max(C00h, C00, C10)
    f4 = 4 if 'drop_4' not in BREAK else 2
    return up(B(fx) * B(max(CP00, C10, up(f4 * B(k1) * B(mx)))))


# base forms (87:4348, 4505), used only by the selftest's dropped-factor controls: at the index aleph neither p2, p3 nor
# C_(S^3) appears (index d replaces 6 C_(S^3)^2 p_r by C_(E,0)(y)^2 T(y)^2 at every rank)
CS3SQ = Fr(1, 12)                   # 87:4300
def p_r(r): return 1 + 12 * r * r + 144 * r ** 4      # 87:4371: p2 = 2353, p3 = 11773


def c00sq_base(w4, v4s):
    """C_(0,0)^2 = 86 pi^2 6 C_(S^3)^2 p2 w^4 sup_(S_a) v^4 (4348, 4505), upper end"""
    p2 = 1 if 'drop_p2' in BREAK else p_r(2)
    return up(86 * pi2() * 6 * frac_arb(CS3SQ) * p2 * B(w4) * B(v4s))


def c10sq_base(w6, v6s, lam):
    """C_(1,0)^2 = 516 pi^2 C_(S^3)^2 p3 w^6 sup_(S_a) v^6 (1 + 6 Lambda)^2 (4505), upper end"""
    p3 = 1 if 'drop_p3' in BREAK else p_r(3)
    return up(516 * pi2() * frac_arb(CS3SQ) * p3 * B(w6) * B(v6s) * (1 + 6 * B(lam)) ** 2)


# ------------------------------------------------------------------ covers
def n0_cover_ok(rects, t0, t1):
    """exact: the closed rectangles (t_lo, t_hi, x_lo, x_hi) cover [t0, t1] x [-1, 1]"""
    R = sorted({float(r[0]) for r in rects} | {float(r[1]) for r in rects} | {t0, t1})
    R = [z for z in R if t0 <= z <= t1]
    if not R or R[0] > t0 or R[-1] < t1:
        return False
    for a, b in zip(R[:-1], R[1:]):
        xs = sorted((r[2], r[3]) for r in rects if r[0] <= a and r[1] >= b)
        cur = -1.0
        for lo, hi in xs:
            if lo > cur: break
            cur = max(cur, hi)
        if cur < 1.0:
            return False
    return True


def query_cover_ok(boxes, dom, FC, CL, qg=8):
    """the query cells cover D^kappa: every cell of the query loop's start grid (qg^3 over dom.t_range() x [-1, 1]^2) that
    may meet D^kappa is a query cell or is split by the loop's rule (CL.snap midpoints, 8 children; children with may =
    False, i.e. proved outside D^kappa by dom.flags, dropped) into children covered the same way"""
    S = {np.ascontiguousarray(b, float).tobytes() for b in boxes}
    minw = (boxes[:, :, 1] - boxes[:, :, 0]).min(axis=0)

    def kids(b):
        m = CL.snap(0.5 * (b[None, :, 0] + b[None, :, 1]))[0]
        out = []
        for bits in range(8):
            c = b.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c[ax, 0] = m[ax]
                else: c[ax, 1] = m[ax]
            out.append(c)
        return np.array(out)

    def cov(b, d):
        if np.ascontiguousarray(b, float).tobytes() in S: return True
        if d > 40 or np.any((b[:, 1] - b[:, 0]) < minw * (1 - 1e-12)): return False
        ks = kids(b); may, _ = dom.flags(ks)
        return all(cov(k, d + 1) for k, m in zip(ks, may) if m)
    t0, t1 = dom.t_range()
    base = FC.grid_boxes(t0, t1, qg, qg, qg); may, _ = dom.flags(base)
    return all(cov(b, 0) for b in base[may])


# ------------------------------------------------------------------ the provider
def provider(prov):
    prov = os.path.abspath(prov)
    WPF = os.path.join(prov, 'cons', 'wpf'); PB = os.path.join(WPF, 'pb')
    for d in (os.path.join(prov, 'prov'), WPF, PB):
        if d not in sys.path: sys.path.insert(0, d)
    os.environ.setdefault('WPPROV_PATH', os.path.join(prov, 'prov'))
    return prov, WPF, PB


def ce0_cache_guard(PB, keys):
    """entry_p0 reads C_(E,0) enclosures from pb/ce0_cache.json and WRITES the file on a miss: refuse before that"""
    C = json.load(open(os.path.join(PB, 'ce0_cache.json')))
    miss = [k for k in keys if k not in C]
    if miss:
        raise Refused('ce0_cache.json lacks %s: entry_p0 would write into the provider' % miss)
    return {k: C[k] for k in keys}


def build_p0(prov, log, nref=12):
    """the provider's EntryP0 exactly as wscan.py builds F's entry (EntryAleph -> EntryPi3 -> EntryPi -> EntryP0): cs3
    installed, the same arguments; returns (E, dom, modules)"""
    prov, WPF, PB = provider(prov)
    import wpfrun as WR, portrun as PR, entry_p0 as EP, cs3, cells as CL, face as FC, phi as PH, tmk as TK, cs as CS
    y0 = CS.mu_inv_pow(CASE_MU, 2); y1 = CS.mu_inv_pow(CASE_MU, 1); y0h = y0 * WR.YF[(1, 'A')]
    while y0h > y0: y0h = math.nextafter(y0h, 0.0)
    K = 200_000_000
    ce0_cache_guard(PB, ['%s|%s|%d' % (float(a).hex(), float(y1).hex(), K) for a in (y0, y0h)])
    os.chdir(PB)
    TK.set_order(3)
    EP.CS = cs3; EP.T2 = cs3.T2shim                    # as EntryPi3.__init__
    st = WR.NodeStub(WR.dump_paths(1, 'A')[0])
    assert abs(float(CASE_MU) / st.mu - 1) < 1e-12
    bg = CL.Background(1); dom = FC.Domain('A')
    ro = PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = PH.Weight(ro, ri, dom.ustar, 3.5)

    class P0(EP.EntryP0):
        TUPK = PR.EntryPi3.TUPK; ARRK = PR.EntryPi3.ARRK
    E = P0(bg, dom, (64, 32, 8), 1, CASE_MU, float(SFLAT), rule='C', Z0=6.7, y0h_frac=WR.YF[(1, 'A')],
           phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=nref, rtol=0.02, max_cells=60000, log=log)
    M = dict(WR=WR, PR=PR, EP=EP, cs3=cs3, CL=CL, FC=FC, CS=CS, st=st, dump=WR.dump_paths(1, 'A')[0])
    return E, dom, M


def light_p0(prov):
    """an EntryP0 object without its cover (for the selftest): only what cellbounds needs"""
    prov, WPF, PB = provider(prov)
    import portrun as PR, entry_p0 as EP, cs3, cells as CL, face as FC, tmk as TK, cs as CS
    os.chdir(PB); TK.set_order(3)
    EP.CS = cs3; EP.T2 = cs3.T2shim

    class P0(EP.EntryP0):
        TUPK = PR.EntryPi3.TUPK; ARRK = PR.EntryPi3.ARRK
    E = P0.__new__(P0)
    E.bg = CL.Background(1); E.dom = FC.Domain('A'); E.mu = float(CASE_MU); E.mu_up = E.mu * (1 + 2 * 2.0 ** -53)
    E.par = CS.par_for(1, E.dom.ustar); E.rule, E.Z0 = 'C', 6.7
    y0 = CS.mu_inv_pow(CASE_MU, 2); E.y0h = y0 * CASE_Y0H
    return E, dict(PR=PR, EP=EP, cs3=cs3, CL=CL, FC=FC, CS=CS)


def n0_cells(dom, CL, nt, nx):
    t0, t1 = dom.t_range()
    tp = CL.snap(np.linspace(t0, t1, nt + 1)); tp[0], tp[-1] = t0, t1
    xp = np.linspace(-1.0, 1.0, nx + 1)
    bx = np.array([[[tp[i], tp[i + 1]], [-1.0, -1.0], [xp[j], xp[j + 1]]] for i in range(nt) for j in range(nx)], float)
    return bx, (t0, t1)


def n0_tables(E, CS, FC, bx, used, slabs):
    """NT4[c][k] >= sup v0(c)^4, NT6[c][k] >= sup v0(c)^6 over the N0 cells whose tau1 range meets slab k"""
    Q = E.cellbounds(bx, soft=True)
    if np.any(Q['fail']):
        raise Refused('%d N0 cells have no enclosure' % int(Q['fail'].sum()))
    tr = FC.tau_ranges(bx)
    K = len(slabs) - 1
    NT4, NT6 = {}, {}
    memb = [np.nonzero((tr[1] >= slabs[k]) & (tr[0] <= slabs[k + 1]))[0] for k in range(K)]
    for c in used:
        v0sq = CS.form_v0w0(Q, *E.cands[c])[0]
        if 'one_node' in BREAK:          # control: sup v^4 replaced by its value at one node (the first cell's centre)
            pc = np.array([[[0.5 * (bx[0, 0, 0] + bx[0, 0, 1])] * 2, [-1.0, -1.0], [0.5 * (bx[0, 2, 0] + bx[0, 2, 1])] * 2]])
            v0sq = np.full(len(bx), CS.form_v0w0(E.cellbounds(pc, soft=True), *E.cands[c])[0][0])
        v4 = np.array([up(B(v) * B(v)) for v in v0sq]); v6 = np.array([up(B(v) * B(v) * B(v)) for v in v0sq])
        NT4[c] = np.array([v4[m].max() if len(m) else 0.0 for m in memb])
        NT6[c] = np.array([v6[m].max() if len(m) else 0.0 for m in memb])
    return NT4, NT6, Q, tr, memb


def n0_probe(E, CS, FC, pts_t, pts_x, NT4, slabs):
    """proved LOWER bounds of v0(c)^4 at points of N0 against the table of every slab holding the point's tau1: a table
    below a point's lower bound is not an upper bound (returns the largest ratio lower/table)"""
    P_ = np.array([[[t, t], [-1.0, -1.0], [x, x]] for t, x in zip(pts_t, pts_x)], float)
    Qp = E.cellbounds(P_, soft=True)
    tr = FC.tau_ranges(P_)
    worst = 0.0
    for c in NT4:
        lo = CS.form_v0w0(Qp, *E.cands[c])[2]
        for i in range(len(P_)):
            ks = np.nonzero((tr[1][i] >= slabs[:-1]) & (tr[0][i] <= slabs[1:]))[0]
            for k in ks:
                r = (lo[i] * lo[i] * (1 - 4 * U53)) / NT4[c][k] if NT4[c][k] > 0 else math.inf
                worst = max(worst, r)
    return worst


def store_lambda(store, slabs, ustar=-2.0):
    """Lambda_1, Lambda_2 upper ends over S_a for a in each slab: storeprov over the box u in slab, v = 1/2, x in [-1, 1]"""
    import storeprov as SP, rundigest as RD
    St = SP.Store(store, '1A')
    L1 = np.full(len(slabs) - 1, math.inf); L2 = L1.copy(); why = {}
    for k in range(len(slabs) - 1):
        a0 = max(float(slabs[k]), -10.0); a1 = min(float(slabs[k + 1]), ustar)
        Q = St.from_uv(Fr(a0), Fr(a1), Fr(1, 2), Fr(1, 2), Fr(-1), Fr(1))
        try:
            v, acct = St.enclose(['let:L1', 'let:L2'], Q)
            L1[k], L2[k] = float(v['let:L1'][0]), float(v['let:L2'][0])
        except SP.Refusal as r:
            why[k] = str(r)
    dg = RD.store_digest(store)
    return L1, L2, why, dict(digest=dg['digest'], n_files=dg['n_files'], incomplete=len(dg['incomplete']))


# ------------------------------------------------------------------ bindings
def bind(cells, cinf, store_dg, s1_file=None):
    """the inputs belong together: cinf.py's output is of these cells (md5 and boxes), the cells' store digest is the
    store's, s1 agrees across cells, cinf and the s1 file (sha256 checked); returns the record"""
    Z = np.load(cells, allow_pickle=False); C = np.load(cinf, allow_pickle=False)
    zm = json.loads(str(Z['meta'])); cm = json.loads(str(C['meta']))
    if cm.get('cells_md5') != md5(cells):
        raise Refused('cinf output %s is of cells md5 %s, not %s' % (cinf, cm.get('cells_md5'), md5(cells)))
    if not np.array_equal(Z['boxes'], C['boxes']):
        raise Refused('cinf output boxes differ from the cells')
    cd = (zm.get('store_digest') or {}).get('digest')
    if cd is None or cd != store_dg.get('digest'):
        raise Refused('store digest of the cells %s != the store %s' % (cd, store_dg.get('digest')))
    if store_dg.get('incomplete'):
        raise Refused('the store has incomplete files')
    if float(zm['s1']) != float(cm['s1']):
        raise Refused('s1 of the cells %r != s1 of cinf %r' % (zm['s1'], cm['s1']))
    rec = dict(cells=cells, cells_md5=md5(cells), cinf=cinf, cinf_md5=md5(cinf), store_digest=store_dg,
               s1=float(zm['s1']), s1_used=zm.get('s1_used'), fx=float(zm['fx']), su_spec=json.loads(str(Z['su_spec'])),
               cinf_code_md5=cm.get('code_md5'), cinf_labels=cm.get('labels'))
    if s1_file:
        d = json.load(open(s1_file)); sh = open(s1_file + '.sha256').read().split()[0]
        if sha256(s1_file) != sh:
            raise Refused('s1 file off its .sha256')
        if float(Fr(d['s1'])) != rec['s1']:
            raise Refused('s1 of the s1 file != s1 of the cells')
        fd = d.get('store'); fd = fd.get('digest') if isinstance(fd, dict) else fd
        if fd != cd:
            raise Refused('store digest of the s1 file (%s) != the cells (%s)' % (fd, cd))
        rec['s1_file'] = dict(path=s1_file, sha256=sh)
    return rec, Z, C, zm, cm


# ------------------------------------------------------------------ the run
def run(cells, cinf, store, out, theta='11/16', s1_file=None, nt=512, nx=8, s1_eval=None, rterm=RTERM, thetas=H_THETAS):
    for f_ in (out + '.npz', out + '.json'):
        if os.path.lexists(f_):
            raise Refused('%s exists' % f_)
    cells, cinf, store, out = (os.path.abspath(p) for p in (cells, cinf, store, out))
    if s1_file: s1_file = os.path.abspath(s1_file)
    T0 = time.time(); C0 = time.process_time()
    lines = []
    def log(s):
        print(s, flush=True); lines.append(s)
    prov = os.path.abspath(os.environ['WPF1_PROV'])
    _, WPF, PB = provider(prov)
    import rundigest as RD
    dg = RD.store_digest(store); sdg = dict(digest=dg['digest'], n_files=dg['n_files'], incomplete=len(dg['incomplete']))
    rec, Z, Cn, zm, cm = bind(cells, cinf, sdg, s1_file)
    log('seta0 run %s; cells %s (md5 %s, %d cells); cinf %s (md5 %s); store %s digest %s'
        % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), cells, rec['cells_md5'], len(Z['boxes']), cinf,
           rec['cinf_md5'], store, sdg['digest']))
    th = Fr(theta)
    if abs(float(cm['theta']) - float(th)) > 0:
        raise Refused('cinf theta %r != %s' % (cm['theta'], theta))
    nu = nu_ball(CASE_MU, th)
    E, dom, M = build_p0(prov, log)
    CS, FC, CL = M['CS'], M['FC'], M['CL']
    cpu_build = time.process_time() - C0
    used = [int(c) for c in np.unique(E.SEL)]
    sel_md5 = hashlib.md5(np.ascontiguousarray(E.SEL).tobytes() + json.dumps(E.cands).encode()).hexdigest()
    log('EntryP0 built: %d cover cells, %d forms used, SEL+cands md5 %s, cpu %.0fs' % (len(E.cover), len(used), sel_md5, cpu_build))
    # (4a) query cells: cover, enclosures, and the check that this build is F's (C_S^f, C_S^h bit for bit)
    bx = np.asarray(Z['boxes'], float); n = len(bx)
    cov_q = query_cover_ok(bx, dom, FC, CL)
    Q = E.cellbounds(bx, soft=True)
    tr = FC.tau_ranges(bx)
    if not np.array_equal(np.stack(tr[:4]), Z['tr']):
        raise Refused('tau ranges of the cells differ from the file')
    W2 = {}
    pieces = [E._pieces(tr[0][i], tr[1][i], tr[2][i], tr[3][i]) for i in range(n)]
    csf = np.zeros(n); csh = np.zeros(n)
    for i in range(n):
        if Q['fail'][i]:
            csf[i] = csh[i] = np.inf; continue
        for (k, j) in pieces[i]:
            c = int(E.SEL[k, j])
            if c not in W2: W2[c] = CS.form_v0w0(Q, *E.cands[c])[1]
            w4 = W2[c][i] ** 2 * (1 + 4 * U53)
            vf = E.CE0f[1] * w4 * E.FTf[c, k, j]; vh = E.CE0h[1] * w4 * E.FTh[c, k, j]
            csf[i] = max(csf[i], math.sqrt(vf) * (1 + 4 * U53) if vf >= 0 else np.inf)
            csh[i] = max(csh[i], math.sqrt(vh) * (1 + 4 * U53) if vh >= 0 else np.inf)
    same_F = bool(np.array_equal(csf, Z['CSf']) and np.array_equal(csh, Z['CSh']))
    log('query cells: cover of D^kappa %s; C_S^f, C_S^h reproduce the cells file bit for bit: %s' % (cov_q, same_F))
    # (2) N0 cells and the v0 tables
    n0, (t0, t1) = n0_cells(dom, CL, nt, nx)
    cov_n0 = n0_cover_ok([(b[0, 0], b[0, 1], b[2, 0], b[2, 1]) for b in n0], t0, t1)
    NT4, NT6, Q0, tr0, memb = n0_tables(E, CS, FC, n0, used, E.slabs)
    empty = [k for k in range(len(E.slabs) - 1) if len(memb[k]) == 0]
    rng = np.random.default_rng(20261213)
    pt = rng.uniform(t0, t1, 64); px = rng.uniform(-1, 1, 64)
    probe = n0_probe(E, CS, FC, pt, px, NT4, E.slabs)
    log('N0: %d cells (%d x %d), cover of N0 cap D-bar %s, %d slabs without a cell; probe max lower/table %.6f'
        % (len(n0), nt, nx, cov_n0, len(empty), probe))
    # (3) Lambda per slab from the store
    L1, L2, why, sdg2 = store_lambda(store, E.slabs)
    if sdg2['digest'] != sdg['digest']:
        raise Refused('the store changed during the run')
    lamnu = np.array([lam2nu(nu, L1[k], L2[k]) if np.isfinite(L1[k]) and np.isfinite(L2[k]) else math.inf
                      for k in range(len(L1))])
    log('Lambda on S_a: %d slabs served, %d refused; Lambda_1 max %.6g, Lambda_2 max %.6g, Lambda_2^nu max %.6g'
        % (int(np.isfinite(lamnu).sum()), len(why), np.nanmax(np.where(np.isfinite(L1), L1, np.nan)),
           np.nanmax(np.where(np.isfinite(L2), L2, np.nan)), np.nanmax(np.where(np.isfinite(lamnu), lamnu, np.nan))))
    # scalars (independent of theta)
    y0 = CS.mu_inv_pow(CASE_MU, 2); y1 = CS.mu_inv_pow(CASE_MU, 1); y0h = float(E.y0h)
    cef = ce0sq_ball(y0, y1); ceh = ce0sq_ball(y0h, y1)
    ce_meets = bool(cef[0] <= E.CE0f[1] and E.CE0f[0] <= cef[1] and ceh[0] <= E.CE0h[1] and E.CE0h[0] <= ceh[1])
    g1 = 1 + 2 * frac_arb(Fr(SFLAT))
    fx = rec['fx']; s1 = rec['s1']
    Ks, zp, rs = Cn['Ksharp_Krec'], Cn['zp'], Cn['rsharp']     # k_sharp K_rec, z', r_sharp: independent of nu

    def at_theta(th_):
        """every nu-dependent step at nu = mu^th_: T(y)^2, Lambda_2^nu, k1, the three constants, C_((inf,0),nu), nu^-2"""
        nu_ = nu_ball(CASE_MU, th_)
        lamnu_ = np.array([lam2nu(nu_, L1[k], L2[k]) if np.isfinite(L1[k]) and np.isfinite(L2[k]) else math.inf
                           for k in range(len(L1))])
        K00f, K00h, K10, sc_ = sa_consts(nu_, cef[1], ceh[1], y0, y1, y0h, NT4, NT6, lamnu_)
        k1_ = np.array([k1_ball(Ks[i], zp[i], rs[i], nu_, s1) for i in range(n)])
        C00_ = np.zeros(n); C00h_ = np.zeros(n); C10_ = np.zeros(n)
        for i in range(n):
            if Q['fail'][i]:
                C00_[i] = C00h_[i] = C10_[i] = np.inf; continue
            for (k, j) in pieces[i]:
                c = int(E.SEL[k, j]); w2 = B(W2[c][i])
                a = up((B(K00f[c][k]) * w2 * w2).sqrt()); b = up((B(K00h[c][k]) * w2 * w2).sqrt())
                d = up((B(K10[c][k]) * w2 * w2 * w2).sqrt()) if np.isfinite(K10[c][k]) else math.inf
                C00_[i] = max(C00_[i], a); C00h_[i] = max(C00h_[i], b); C10_[i] = max(C10_[i], d)
        nu_m2_ = 1 / (nu_ * nu_)
        Cinf_ = np.array([cinf0(C00_[i], C00h_[i], C10_[i], k1_[i], fx, g1) for i in range(n)])
        s_cell_ = np.array([up(nu_m2_ * B(c)) for c in Cinf_])
        return dict(nu=nu_, lamnu=lamnu_, sc=sc_, k1=k1_, C00=C00_, C00h=C00h_, C10=C10_, Cinf=Cinf_, s_cell=s_cell_)

    R = at_theta(th)
    sc, k1, C00, C00h, C10, Cinf, s_cell = (R[x] for x in ('sc', 'k1', 'C00', 'C00h', 'C10', 'Cinf', 's_cell'))
    k1_cinf_ratio = k1 / np.asarray(Cn['k1_0nu'], float)
    fin = np.isfinite(s_cell)
    s_eta0 = float(s_cell.max())
    i_ = int(np.argmax(np.where(fin, s_cell, -1.0)))
    lead = np.argmax(np.stack([np.maximum(up(g1) * C00h, C00), C10, 4 * k1 * np.maximum.reduce([C00h, C00, C10])]), axis=0)
    ok_all = bool(cov_q and same_F and cov_n0 and not empty and probe <= 1.0 and not why and ce_meets and fin.all())
    label = ('PROVED given s1 = %r and fx = %r (FLOAT inputs, from the cells file) and the choices named' % (s1, fx)
             if ok_all else 'NOT PROVED: a check failed (see checks)')
    # eta0^sharp's terms (the brief): the third term s1/(4 s_eta0) beside the r term
    s1_eval = s1_eval or [S1_MODEL, S1_MODEL / 5040.0]
    eta = []
    for s1e in s1_eval:
        t3 = s1e / (4 * s_eta0)
        eta.append(dict(s1=s1e, third=t3, r_term=rterm, binds=bool(t3 < rterm), threshold_s_eta0=s1e / (4 * rterm),
                        first=s1e / 2))
    # the same bound at the theta of every row of H's case file (only the nu-dependent steps are redone; the checks
    # above do not depend on theta)
    by_theta = []; by_theta_error = None
    try:
        for ts in (thetas or []):
            tq = Fr(ts)
            Rt = R if tq == th else at_theta(tq)
            st = Rt['s_cell']; se = float(st.max()); it = int(np.argmax(np.where(np.isfinite(st), st, -1.0)))
            fin_t = bool(np.isfinite(st).all())
            by_theta.append(dict(theta=str(tq), theta_float=float(tq), nu=up(Rt['nu']), s_eta0=se, s_eta0_hex=se.hex(),
                                 all_finite=fin_t, label=label if fin_t else 'NOT PROVED: a cell is not finite at this theta',
                                 at_box=bx[it].tolist(), k1=[float(Rt['k1'].min()), float(Rt['k1'].max())],
                                 lam2nu_max=float(np.max(Rt['lamnu'])),
                                 third=[dict(s1=s1e, third=s1e / (4 * se)) for s1e in s1_eval]))
        log('by theta: ' + '; '.join('%s %.6g' % (b['theta'], b['s_eta0']) for b in by_theta))
    except Exception as e:          # the main result is written whatever happens here; the error is recorded
        by_theta_error = '%s: %s' % (type(e).__name__, e); log('by theta FAILED: ' + by_theta_error)
    res = dict(schema='WPF2-SETA0/1', s_eta0=s_eta0, s_eta0_hex=s_eta0.hex(), label=label, stub=3.328e8,
               s_eta0_over_stub=s_eta0 / 3.328e8, at=dict(box=bx[i_].tolist(), C00=C00[i_], C00h=C00h[i_], C10=C10[i_],
               k1=k1[i_], Cinf0=Cinf[i_], lead=['C_(P,0)^0', 'C_(1,0)', '4 k1 max'][int(lead[i_])]),
               lead_share={nm: float(np.mean(lead == q)) for q, nm in enumerate(('CP00', 'C10', '4k1max'))},
               maxima=dict(C00=float(C00.max()), C00h=float(C00h.max()), C10=float(C10.max()), k1=[float(k1.min()), float(k1.max())]),
               eta0_sharp=eta, by_theta=by_theta, by_theta_error=by_theta_error, nu=up(nu), nu_lo=-up(-nu), theta=str(th), y0=y0, y1=y1, y0h=y0h, CE0_y=cef, CE0_yh=ceh,
               CE0_provider=dict(y=list(E.CE0f), yh=list(E.CE0h)), scalars=sc, g1=up(g1), fx=fx, s1=s1,
               checks=dict(query_cover=cov_q, same_build_as_F=same_F, n0_cover=cov_n0, n0_slabs_empty=len(empty),
                           n0_probe_max=probe, lambda_refused={str(k): v for k, v in why.items()}, ce0_meets_provider=ce_meets,
                           all_finite=bool(fin.all()), k1_over_cinf=[float(k1_cinf_ratio.min()), float(k1_cinf_ratio.max())]),
               n0=dict(nt=nt, nx=nx, cells=len(n0), t_range=[t0, t1]),
               lam=dict(L1_max=float(np.max(L1[np.isfinite(L1)])) if np.isfinite(L1).any() else None,
                        L2_max=float(np.max(L2[np.isfinite(L2)])) if np.isfinite(L2).any() else None,
                        lam2nu_max=float(np.max(lamnu[np.isfinite(lamnu)])) if np.isfinite(lamnu).any() else None),
               labels={'s_eta0': label,
                       'C_(0,0), C_(0,0)^h, C_(1,0)(nu)': 'PROVED for the choices (PORT-B enclosures of v0, w0; own arb C_(E,0), T)',
                       'Lambda_1, Lambda_2': 'PROVED: the store (storeprov upper ends over S_a, digest %s)' % sdg['digest'],
                       'k1': 'PROVED given s1: arb from cinf.py\'s per-cell k_sharp K_rec (%s), z\', r_sharp'
                             % (rec['cinf_labels'] or {}).get('k_sharp K_rec', '?'),
                       'fx': 'FLOAT: 1/(1 - x^psi_q), the cells file (the dump\'s x_fx, as F)',
                       's1': 'FLOAT: %s' % ((rec.get('s1_file') or {}).get('path') or (rec['s1_used'] or {}).get('source')),
                       'g1': 'PORT-B\'s choice s_flat = %s' % SFLAT,
                       'choices': 'y0 = mu^-2, y1 = mu^-1, y0^h = 0.01 mu^-2, theta = %s, PORT-B\'s forms and SEL' % th},
               sensitivity=dict(fx='s_eta0 is proportional to fx',
                                s1='s1 enters only through (1 - s1)^-1 in k1; s_eta0 is increasing in s1, so the value at s1 '
                                   'bounds every smaller s1 (the maxlev s1 among them); the factor is at most 1/(1 - s1)'),
               bindings=dict(rec, text_md5=TEXT_MD5, code_md5=md5(os.path.abspath(__file__)),
                             provider=prov, provider_code_md5=md5(os.path.join(prov, 'code.md5')),
                             provider_files={k: md5(os.path.join(PB, k)) for k in ('entry_p0.py', 'portrun.py', 'cs.py', 'cs3.py',
                                                                                  'face.py', 'cells3.py', 'pw.py', 'ce0_cache.json')},
                             storeprov_md5=md5(os.path.join(prov, 'prov', 'storeprov.py')), dump=M['dump'], dump_md5=md5(M['dump']),
                             sel_md5=sel_md5),
               cost=dict(cpu_s=time.process_time() - C0, cpu_build_s=cpu_build, wall_s=time.time() - T0,
                         maxrss_MB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0), log=lines)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    for f_ in (out + '.npz', out + '.json'):
        if os.path.lexists(f_):
            raise Refused('%s exists' % f_)
    np.savez_compressed(out + '.npz', boxes=bx, C00=C00, C00h=C00h, C10=C10, k1=k1, Cinf0=Cinf, s_cell=s_cell, lead=lead,
                        slabs=E.slabs, L1=L1, L2=L2, lam2nu=lamnu, used=np.array(used),
                        NT4=np.array([NT4[c] for c in used]), NT6=np.array([NT6[c] for c in used]),
                        meta=json.dumps({k: v for k, v in res.items() if k != 'log'}, default=float))
    open(out + '.json', 'w').write(json.dumps(res, indent=1, default=float) + '\n')
    log('s_eta0 %.9g (%s); stub 3.328e8; eta0^sharp third term %s; cpu %.0fs' % (
        s_eta0, label, ', '.join('%.4g at s1 %.6g (binds %s)' % (e['third'], e['s1'], e['binds']) for e in eta),
        time.process_time() - C0))
    return res


# ------------------------------------------------------------------ selftest
def selftest(prov=None):
    """each test must pass, and each negative control must make its test fail"""
    global OUTWARD
    R = {}
    rng = np.random.default_rng(7)
    pl = Fr(3141592653589793238462643383279502884, 10 ** 36); ph = pl + Fr(1, 10 ** 36)      # pi in [pl, ph]

    def ctl(name, test, brk):
        """run test() intact (must be True) and with the break (must be False)"""
        BREAK.clear(); ok = bool(test())
        BREAK.add(brk); bad = bool(test()); BREAK.clear()
        R[name] = dict(intact=ok, broken_detected=not bad, ok=ok and not bad)

    # T1 outward rounding: products and roots against exact rationals
    def t_outward():
        for _ in range(400):
            a, b, c = (float(x) for x in rng.uniform(0.1, 10, 3))
            if Fr(up(B(a) * B(b) * B(c))) < Fr(a) * Fr(b) * Fr(c): return False
            r = up(B(a).sqrt())
            if Fr(r) ** 2 < Fr(a): return False
            q = up(B(a) / B(b))
            if Fr(q) < Fr(a) / Fr(b): return False
        return True
    ctl('T1_outward_rounding', t_outward, 'no_outward')

    # T2 base forms (87:4348, 4505) against exact rationals with pi bracketed; controls drop p2, p3
    w4, v4, w6, v6, lam = 1.7, 2.3, 2.9, 3.1, 0.37
    def t_base(which):
        def t():
            if which == 2:
                g = c00sq_base(w4, v4); lo = 86 * pl * pl * 6 * CS3SQ * 2353 * Fr(w4) * Fr(v4); hi = lo * (ph / pl) ** 2
            else:
                g = c10sq_base(w6, v6, lam); lo = 516 * pl * pl * CS3SQ * 11773 * Fr(w6) * Fr(v6) * (1 + 6 * Fr(lam)) ** 2
                hi = lo * (ph / pl) ** 2
            return Fr(g) >= hi and Fr(g) <= hi * (1 + Fr(1, 10 ** 12))
        return t
    ctl('T2a_base_C00_p2', t_base(2), 'drop_p2')
    ctl('T2b_base_C10_p3', t_base(3), 'drop_p3')

    # T3 C_(E,0)(y)^2 against PORT-B's cached enclosures (pb/ce0_cache.json, K = 2e8), and T(y)^2; control: y0^h halved
    prov = prov or os.environ.get('WPF1_PROV')
    _, WPF, PB = provider(prov)
    Cc = json.load(open(os.path.join(PB, 'ce0_cache.json')))
    y0, y1 = 1e10, 1e5; y0h = 1e8
    key = lambda a: '%s|%s|%d' % (float(a).hex(), float(y1).hex(), 200_000_000)
    cf = ce0sq_ball(y0, y1); chh = ce0sq_ball(y0h, y1)
    nu = nu_ball(CASE_MU, Fr(11, 16))
    def meets(e, k):
        a, b = (float.fromhex(h) for h in Cc[k]); return e[0] <= b and a <= e[1]
    R['T3a_ce0_y_meets_provider'] = dict(mine=cf, provider=Cc[key(y0)], width_rel=(cf[1] - cf[0]) / cf[1], ok=meets(cf, key(y0)))
    def t_yh():
        NT4 = {0: np.array([2.0])}; NT6 = {0: np.array([3.0])}
        _, K00h, _, sc = sa_consts(nu, cf[1], chh[1], y0, y1, y0h, NT4, NT6, np.array([0.5]))
        nuf = 1e-5 ** 0.6875
        want = 86 * math.pi ** 2 * chh[1] * (nuf ** 2 * y0h + 6 * nuf * y1 + 36) / 43 * 2.0
        return meets(chh, key(y0h)) and abs(K00h[0][0] / want - 1) < 1e-9
    ctl('T3b_weight_yh', t_yh, 'yh_half')
    def t_T():
        NT4 = {0: np.array([2.0])}; NT6 = {0: np.array([3.0])}
        K00f, _, K10, sc = sa_consts(nu, cf[1], chh[1], y0, y1, y0h, NT4, NT6, np.array([0.5]))
        nuf = 1e-5 ** 0.6875; T2 = (nuf ** 2 * y0 + 6 * nuf * y1 + 36) / 43
        return (abs(K00f[0][0] / (86 * math.pi ** 2 * cf[1] * T2 * 2.0) - 1) < 1e-9 and
                abs(K10[0][0] / (86 * math.pi ** 2 * cf[1] * T2 * 3.0 * 4.0 ** 2) - 1) < 1e-9 and abs(T2 - 36.945) < 0.01)
    ctl('T3c_factor_T', t_T, 'drop_T')

    # T4 the per-cell combination against an independent float computation (factor 4, fx, g1, the maxima)
    def t_comb():
        for _ in range(200):
            C00, C00h, C10, k1 = (float(x) for x in rng.uniform(0.1, 3, 4)); fx = 1.0117; g1 = 1.0006
            g = cinf0(C00, C00h, C10, k1, fx, g1)
            w = fx * max(max(g1 * C00h, C00), C10, 4 * k1 * max(C00h, C00, C10))
            if not (w <= g <= w * (1 + 1e-14)): return False
        return True
    ctl('T4_cinf0_formula', t_comb, 'drop_4')

    # T5 covers: N0 sweep and the query tree, intact and with one cell removed
    E, Mm = light_p0(prov)
    dom, FC, CL, CS = E.dom, Mm['FC'], Mm['CL'], Mm['CS']
    n0, (t0, t1) = n0_cells(dom, CL, 16, 4)
    rects = [(b[0, 0], b[0, 1], b[2, 0], b[2, 1]) for b in n0]
    R['T5a_n0_cover'] = dict(intact=n0_cover_ok(rects, t0, t1), one_removed_detected=not n0_cover_ok(rects[:7] + rects[8:], t0, t1),
                             ok=n0_cover_ok(rects, t0, t1) and not n0_cover_ok(rects[:7] + rects[8:], t0, t1))
    base = FC.grid_boxes(t0, t1, 2, 2, 2); may, _ = dom.flags(base); cells_ = list(base[may])
    hb = cells_.pop(0); m = CL.snap(0.5 * (hb[None, :, 0] + hb[None, :, 1]))[0]
    for bits in range(8):
        c = hb.copy()
        for ax in range(3):
            if (bits >> ax) & 1: c[ax, 0] = m[ax]
            else: c[ax, 1] = m[ax]
        if dom.flags(c[None])[0][0]: cells_.append(c)
    cells_ = np.array(cells_)
    a = query_cover_ok(cells_, dom, FC, CL, qg=2); b = query_cover_ok(np.delete(cells_, len(cells_) - 1, axis=0), dom, FC, CL, qg=2)
    R['T5b_query_cover'] = dict(intact=a, one_removed_detected=not b, ok=a and not b, cells=len(cells_))

    # T6 the N0 table against proved lower bounds at random points of N0; control: sup v^4 replaced by one node's value
    E.cands = [(0.0, 0.0), (1.5, -1.0)]
    slabs = np.array([-10.0 - 1e-9, -9.0, -8.0])
    trs = FC.tau_ranges(n0); keep = trs[0] <= -8.0
    sub = n0[keep]
    def t_probe():
        NT4, NT6, _, _, memb = n0_tables(E, CS, FC, sub, [0, 1], slabs)
        rr = np.random.default_rng(3)
        tt = rr.uniform(sub[:, 0, 0].min(), sub[:, 0, 1].max(), 40); xx = rr.uniform(-1, 1, 40)
        trp = FC.tau_ranges(np.array([[[t, t], [-1.0, -1.0], [x, x]] for t, x in zip(tt, xx)]))
        sel = trp[1] <= -8.0
        return n0_probe(E, CS, FC, tt[sel], xx[sel], NT4, slabs) <= 1.0
    ctl('T6_n0_sup_probe', t_probe, 'one_node')

    # T7 bindings: a wrong store digest, cinf of other cells, an s1 mismatch are refused (synthetic files)
    import tempfile
    with tempfile.TemporaryDirectory(dir=os.environ.get('SETA0_TMP', HERE)) as td:
        bx = np.array([[[-0.5, -0.4], [-1.0, -0.9], [0.0, 0.5]]] * 2, float); bx[1, 0] += 0.1
        meta = dict(s1=1.1636501258745998e-04, fx=1.0116994, store_digest=dict(digest='d' * 64), s1_used=dict(source='x'))
        cf_ = os.path.join(td, 'cells.npz')
        np.savez_compressed(cf_, boxes=bx, tr=np.zeros((4, 2)), su_spec=json.dumps(dict(sha256='a' * 64)), meta=json.dumps(meta))
        def cinf_file(cm5, s1v, nm):
            fn = os.path.join(td, nm)
            np.savez_compressed(fn, boxes=bx, meta=json.dumps(dict(cells_md5=cm5, s1=s1v, theta=0.6875)))
            return fn
        good = cinf_file(md5(cf_), meta['s1'], 'c1.npz')
        res = {}
        try:
            bind(cf_, good, dict(digest='d' * 64, incomplete=0)); res['good'] = True
        except Refused:
            res['good'] = False
        for nm, args in (('wrong_digest', (cf_, good, dict(digest='e' * 64, incomplete=0))),
                         ('other_cells', (cf_, cinf_file('0' * 32, meta['s1'], 'c2.npz'), dict(digest='d' * 64, incomplete=0))),
                         ('s1_mismatch', (cf_, cinf_file(md5(cf_), 2e-4, 'c3.npz'), dict(digest='d' * 64, incomplete=0)))):
            try:
                bind(*args); res[nm] = False
            except Refused:
                res[nm] = True
        R['T7_bindings'] = dict(res, ok=all(res.values()))
    BREAK.clear(); OUTWARD = True
    R['PASS'] = all(v['ok'] for k, v in R.items() if isinstance(v, dict) and 'ok' in v)
    R['code_md5'] = md5(os.path.abspath(__file__)); R['text_md5'] = TEXT_MD5
    return R


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == '--selftest':
        R = selftest()
        print(json.dumps(R, indent=1, default=float))
        sys.exit(0 if R['PASS'] else 1)
    if a[0] == 'run':
        kw = {}
        if '--thetas' in a:
            v = a[a.index('--thetas') + 1]; kw['thetas'] = [] if v == 'none' else v.split(',')
        for opt, key, f in (('--theta', 'theta', str), ('--s1-file', 's1_file', str), ('--nt', 'nt', int), ('--nx', 'nx', int),
                            ('--rterm', 'rterm', float)):
            if opt in a: kw[key] = f(a[a.index(opt) + 1])
        if '--s1-eval' in a: kw['s1_eval'] = [float(z) for z in a[a.index('--s1-eval') + 1].split(',')]
        try:
            r = run(a[1], a[2], a[3], a[4], **kw)
        except Refused as e:
            print('REFUSED: %s' % e, flush=True); sys.exit(8)
        sys.exit(0 if r['label'].startswith('PROVED') else 4)
    print(__doc__); sys.exit(2)
