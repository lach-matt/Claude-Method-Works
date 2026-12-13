"""SLAB-G (work package G of SCOPE-R): the level-four face integrals on tau-slabs.

Geometry (def:tl5-hf-domains 87:3738).  tau1 = u + kap'(v - 1/2), tau2 = v + kap(u + 10), kap = kap' = 1/100 (exact);
D-bar = [-10, u*] x [1/2, v*] in (u, v); D^kap = Q(u*, v*) = D-bar cap {tau1 <= u*} cap {tau2 <= v*};
Sigma_1(t, v*) = D^kap cap {tau1 = t} (t in [-10, u*]),  Sigma_2(u*, t) = D^kap cap {tau2 = t} (t in [1/2, v*]).

A cell is a box [u0, u1] x [v0, v1] whose ends are binary64 numbers (so exact dyadic rationals), times the whole leaf S^3
(the x-direction is the provider's: every bracket [f]_t is a supremum over the face, x included).  Its part in D^kap is
the convex polygon P = box cap {tau1 <= u*} cap {tau2 <= v*}, clipped EXACTLY (fractions.Fraction); tau1 and tau2 are
linear, so their ranges over P are [min, max] over P's vertices, exactly.  A cell meets a face Sigma_1(t, v*) iff t lies
in its tau1-range (P is convex and connected), so it meets some face of the slab I_k = [s_k, s_(k+1)] iff its tau1-range
meets I_k: the incidence is exact.  For t in I_k the face Sigma_1(t, v*) is covered by the cells meeting I_k, so

    int_(I_k) sup_(Sigma_1(t, v*)) F dt  <=  |I_k| max_(cells meeting I_k) (upper bound of F on the cell's part),

and the same in tau2 for Sigma_2.  The sum over k is formed exactly in Fractions and rounded up once.

Arithmetic per cell is interval arithmetic (class IV) with every binary64 operation followed by one step outward
(np.nextafter): round-to-nearest is within half an ulp, so the step is an outward rounding.  A provider supplies the
enclosures of every letter, coupling and rate (provider.py); this module never sees where they come from, only their
labels, and a result is labelled with the weakest label that entered it (R-PORT-B: a value formed through FLOAT stubs is
FLOAT, however proved its other parts)."""
import math, bisect, heapq
from fractions import Fraction as Fr
import numpy as np

KAP = Fr(1, 100); KAPP = Fr(1, 100); HALF = Fr(1, 2); UMIN = Fr(-10)
DET = 1 - KAP * KAPP                                   # 1 - kap kap' (on Sigma_1, dtau2 / DET = dv)
LABELS = ('PROVED', 'MIXED', 'FLOAT')                  # weakest last


def weakest(*labs):
    return max(labs, key=LABELS.index)


def fr(x):
    return x if isinstance(x, Fr) else Fr(float(x))


def tau1(u, v):
    return u + KAPP * (v - HALF)


def tau2(u, v):
    return v + KAP * (u + 10)


def up(q):
    """least binary64 >= q (q a Fraction)"""
    f = float(q)
    while Fr(f) < q:
        f = math.nextafter(f, math.inf)
    return f


def down(q):
    f = float(q)
    while Fr(f) > q:
        f = math.nextafter(f, -math.inf)
    return f


# ----------------------------------------------------------------------------------------------- interval arithmetic
def rup(x):
    return np.nextafter(x, np.inf)


def rdn(x):
    return np.nextafter(x, -np.inf)


class IV:
    """vectorised closed intervals [lo, hi] (numpy arrays or floats), outward rounded"""
    __slots__ = ('lo', 'hi')

    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, float); self.hi = np.asarray(lo if hi is None else hi, float)

    @staticmethod
    def of(x):
        return x if isinstance(x, IV) else IV(x, x)

    def __add__(self, o):
        o = IV.of(o); return IV(rdn(self.lo + o.lo), rup(self.hi + o.hi))
    __radd__ = __add__

    def __mul__(self, o):
        o = IV.of(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return IV(rdn(np.minimum.reduce(p)), rup(np.maximum.reduce(p)))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = IV.of(o); assert np.all(o.lo > 0), 'division by an interval that may vanish'
        p = [self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi]
        return IV(rdn(np.minimum.reduce(p)), rup(np.maximum.reduce(p)))

    def sq(self):
        a, b = np.abs(self.lo), np.abs(self.hi)
        lo = np.where((self.lo <= 0) & (self.hi >= 0), 0.0, rdn(np.minimum(a, b) ** 2))
        return IV(lo, rup(np.maximum(a, b) ** 2))

    def sqrt(self):
        assert np.all(self.hi >= 0)
        return IV(np.maximum(rdn(np.sqrt(np.maximum(self.lo, 0.0))), 0.0), rup(np.sqrt(self.hi)))

    def max(self, o):
        o = IV.of(o); return IV(np.maximum(self.lo, o.lo), np.maximum(self.hi, o.hi))

    def min(self, o):
        o = IV.of(o); return IV(np.minimum(self.lo, o.lo), np.minimum(self.hi, o.hi))

    def take(self, idx):
        return IV(np.broadcast_to(self.lo, np.shape(self.hi))[idx] if np.ndim(self.lo) else self.lo,
                  self.hi[idx] if np.ndim(self.hi) else self.hi)


def iv_sum_up(ws, ms):
    """sum_k w_k m_k for nonnegative widths (Fractions) and upper bounds m_k (binary64), exactly, rounded up"""
    s = Fr(0)
    for w, m in zip(ws, ms):
        s += w * Fr(float(m))
    return up(s), s


# ------------------------------------------------------------------------------------------------------- geometry
def clip_halfplane(poly, coef, c):
    """exact Sutherland-Hodgman: keep {p : coef(p) <= c}; poly a list of (u, v) Fractions (convex, ccw or cw)"""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = coef(*p) - c, coef(*q) - c
        if fp <= 0:
            out.append(p)
        if (fp < 0 < fq) or (fq < 0 < fp):
            s = fp / (fp - fq)
            out.append((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
    # drop repeated vertices
    res = []
    for p in out:
        if not res or p != res[-1]:
            res.append(p)
    if len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res


class Domain:
    """D^kap = Q(u*, v*) for an exact u* (e.g. Fr(-2), Fr(-11, 10)) and v* = 7/2"""
    def __init__(self, ustar, vstar=Fr(7, 2)):
        self.us = fr(ustar); self.vs = fr(vstar)

    def polygon(self, u0, u1, v0, v1):
        u0, u1, v0, v1 = fr(u0), fr(u1), fr(v0), fr(v1)
        u0 = max(u0, UMIN); v0 = max(v0, HALF); u1 = min(u1, self.us); v1 = min(v1, self.vs)
        if u0 > u1 or v0 > v1:
            return []
        P = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        P = clip_halfplane(P, tau1, self.us)
        if P:
            P = clip_halfplane(P, tau2, self.vs)
        return P


class Cells:
    """the cells: float boxes, their exact polygons in D^kap and tau ranges; children appended by refinement"""
    def __init__(self, dom):
        self.dom = dom
        self.u0 = []; self.u1 = []; self.v0 = []; self.v1 = []
        self.t1 = []; self.t2 = []          # (lo, hi) Fractions over the polygon
        self.clipped = []; self.depth = []; self.kids = []
        self._B = np.empty((1024, 4)); self._n = 0          # the boxes as an array (grown by doubling), for boxes()

    def add(self, u0, u1, v0, v1, depth=0):
        P = self.dom.polygon(u0, u1, v0, v1)
        if not P:
            return None
        a = [tau1(*p) for p in P]; b = [tau2(*p) for p in P]
        box = (fr(u0), fr(u1), fr(v0), fr(v1))
        clipped = not (len(P) == 4 and set(P) == {(box[0], box[2]), (box[1], box[2]), (box[1], box[3]), (box[0], box[3])})
        self.u0.append(float(u0)); self.u1.append(float(u1)); self.v0.append(float(v0)); self.v1.append(float(v1))
        self.t1.append((min(a), max(a))); self.t2.append((min(b), max(b)))
        self.clipped.append(clipped); self.depth.append(depth); self.kids.append(None)
        if self._n == len(self._B):
            self._B = np.concatenate([self._B, np.empty_like(self._B)])
        self._B[self._n] = (float(u0), float(u1), float(v0), float(v1)); self._n += 1
        return len(self.u0) - 1

    def __len__(self):
        return len(self.u0)

    def boxes(self, ids):
        B = self._B[np.asarray(ids, int)]
        return B[:, 0], B[:, 1], B[:, 2], B[:, 3]

    def splittable(self, i):
        u0, u1, v0, v1 = self.u0[i], self.u1[i], self.v0[i], self.v1[i]
        um = 0.5 * (u0 + u1); vm = 0.5 * (v0 + v1)
        return u0 < um < u1 and v0 < vm < v1

    def children(self, i):
        """the four children (float split points strictly inside), created once and shared by every slab and bracket"""
        if self.kids[i] is None:
            u0, u1, v0, v1 = self.u0[i], self.u1[i], self.v0[i], self.v1[i]
            um = 0.5 * (u0 + u1); vm = 0.5 * (v0 + v1)
            assert u0 < um < u1 and v0 < vm < v1, 'cell too small to split'
            ks = [self.add(a, b, c, d, self.depth[i] + 1) for (a, b) in ((u0, um), (um, u1)) for (c, d) in ((v0, vm), (vm, v1))]
            self.kids[i] = [k for k in ks if k is not None]
        return self.kids[i]


def grid_cells(dom, uu, vv, extend=True):
    """cells = the grid's rectangles (uu, vv increasing binary64); with extend, a column [uu[-1], u*] and a row
    [vv[-1], v*] when the grid stops short (the stub there is the provider's clamp, labelled by it)"""
    C = Cells(dom)
    ue = [float(x) for x in uu]; ve = [float(x) for x in vv]
    ext = dict(u_lo=fr(ue[0]) - UMIN, u_hi=dom.us - fr(ue[-1]), v_lo=fr(ve[0]) - HALF, v_hi=dom.vs - fr(ve[-1]))
    if extend:
        if fr(ue[-1]) < dom.us:
            ue.append(up(dom.us))
        if fr(ue[0]) > UMIN:
            ue.insert(0, -10.0)
        if fr(ve[-1]) < dom.vs:
            ve.append(up(dom.vs))
        if fr(ve[0]) > HALF:
            ve.insert(0, 0.5)
    for i in range(len(ue) - 1):
        for j in range(len(ve) - 1):
            C.add(ue[i], ue[i + 1], ve[j], ve[j + 1])
    return C, ext


class Slabs:
    """slabs I_k = [e_k, e_(k+1)] (exact Fraction edges, increasing)"""
    def __init__(self, edges):
        self.e = [fr(x) for x in edges]
        assert all(b > a for a, b in zip(self.e, self.e[1:]))
        self.K = len(self.e) - 1
        self.w = [b - a for a, b in zip(self.e, self.e[1:])]

    @staticmethod
    def uniform(lo, hi, n):
        lo, hi = fr(lo), fr(hi)
        return Slabs([lo + (hi - lo) * Fr(k, n) for k in range(n + 1)])

    @staticmethod
    def by_density(lo, hi, n, logdens, m=20001):
        """n slabs with equal mass of the density exp(logdens(t)) (a vectorised float function): edges at its quantiles,
        computed on m points and rounded to binary64 (exact dyadic Fractions); the ends are lo and hi exactly.  Any
        increasing edges give valid bounds; this only decides where the slabs are narrow."""
        lo, hi = fr(lo), fr(hi)
        x = np.linspace(float(lo), float(hi), m)
        ld = logdens(x); d = np.exp(ld - ld.max())
        c = np.concatenate([[0.0], np.cumsum(0.5 * (d[1:] + d[:-1]) * np.diff(x))]); c /= c[-1]
        q = np.interp(np.arange(1, n) / n, c, x)
        inner = sorted(set(fr(float(v)) for v in q if lo < fr(float(v)) < hi))
        return Slabs([lo] + inner + [hi])

    def range(self, a, b):
        """indices k with [a, b] cap I_k nonempty"""
        k0 = max(bisect.bisect_left(self.e, a) - 1, 0)
        k1 = min(bisect.bisect_right(self.e, b) - 1, self.K - 1)
        return range(k0, k1 + 1)

    def straddles(self, k, a, b):
        return a < self.e[k] or b > self.e[k + 1]


def incidence(C, S, which, ids=None):
    """list per slab of the cell ids meeting it (which = 1: tau1-slabs, faces Sigma_1; 2: tau2-slabs, faces Sigma_2)"""
    T = C.t1 if which == 1 else C.t2
    out = [[] for _ in range(S.K)]
    for i in (range(len(C)) if ids is None else ids):
        a, b = T[i]
        for k in S.range(a, b):
            out[k].append(i)
    return out


# ------------------------------------------------------------------------------------------- per-slab maxima (B&B)
class SlabMax:
    """M_k := max over the cells meeting slab k of an upper bound of a bracket's integrand on the cell, refined by
    branch and bound: while the arg-max cell of a slab straddles the slab (its tau-range is not inside I_k), is clipped
    by the boundary of D^kap, or (for a bracket formed in interval arithmetic) is wider than rtol, and is above dmin
    in size, it is replaced in THAT slab by its children that still meet the slab.  `bound(ids, k)` returns the upper
    bounds of the bracket on the cells ids as members of slab k, and a value it attains on each (a lower bound of its
    supremum there, used only to decide refinement: a gap above rtol means the cell's bound is loose).  The maxima only ever decrease, and
    each stays an upper bound: a child covers its part of the parent, and a child not meeting I_k meets no face of it.
    The search stops after `patience` refinements in a row of cells whose bound was already within rtol of the value
    they attain (straddling or clipped cells of a flat bracket, or ties) that lowered the slab's maximum by less than
    rtol; it also stops after `iters` refinements per slab and at depth dmax.  Stopping early only leaves the bound
    larger."""
    def __init__(self, C, S, which, bound, inc=None, refine=True, dmax=6, iters=200, rtol=1e-3, slabs=None, patience=12):
        self.C, self.S, self.which, self.bound = C, S, which, bound
        T = C.t1 if which == 1 else C.t2
        inc = incidence(C, S, which) if inc is None else inc
        self.M = np.zeros(S.K); self.arg = np.full(S.K, -1); self.nref = 0; self.ncells = np.zeros(S.K, int)
        for k in (range(S.K) if slabs is None else slabs):
            ids = inc[k]
            if not ids:
                self.M[k] = 0.0; continue
            hi, at = bound(ids, k)
            H = [(-float(h), int(i), float(l)) for h, i, l in zip(hi, ids, at)]
            heapq.heapify(H)
            n = 0; best = -H[0][0]; stall = 0
            while refine and n < iters and stall < patience:
                h, i, l = H[0]
                a, b = T[i]
                loose = (-h - l) > rtol * (-h)
                need = (S.straddles(k, a, b) or C.clipped[i] or loose) and C.depth[i] < dmax and C.splittable(i)
                if not need:
                    break
                heapq.heappop(H)
                kid = [j for j in C.children(i) if not (T[j][1] < S.e[k] or T[j][0] > S.e[k + 1])]
                if kid:
                    hk, lk = bound(kid, k)
                    for hh, j, ll in zip(hk, kid, lk):
                        heapq.heappush(H, (-float(hh), int(j), float(ll)))
                n += 1
                top = -H[0][0]
                if top < best * (1 - rtol):
                    best = top; stall = 0
                elif not loose:
                    stall += 1                  # no gain from a cell whose bound was already tight: a flat bracket
                                                # straddling slabs, or ties; a loose cell's refinement is never a stall
                                                # (many near-equal loose cells along a ridge lower the top only together)
            self.nref += n; self.ncells[k] = len(H)
            self.M[k] = -H[0][0]; self.arg[k] = H[0][1]

    def integral_up(self):
        return iv_sum_up(self.S.w, self.M)


def selftest_geometry():
    """exact incidence against brute force; and a wrong incidence (tau1 with kap' -> -kap') must be rejected"""
    rng = np.random.default_rng(3)
    dom = Domain(Fr(-2))
    C = Cells(dom)
    ue = np.sort(np.concatenate([[-10.0, -2.0], rng.uniform(-10, -2, 9)])); ve = np.sort(np.concatenate([[0.5, 3.5], rng.uniform(0.5, 3.5, 7)]))
    for i in range(len(ue) - 1):
        for j in range(len(ve) - 1):
            C.add(ue[i], ue[i + 1], ve[j], ve[j + 1])
    S = Slabs.uniform(-10, -2, 37)
    inc = incidence(C, S, 1)
    miss = 0; wrong = 0; checked = 0
    for k in range(S.K):
        for _ in range(4):
            t = S.e[k] + (S.e[k + 1] - S.e[k]) * Fr(int(rng.integers(0, 1000)), 1000)
            # points of the face Sigma_1(t, v*): v in [1/2, v_max], u = t - kap'(v - 1/2)
            for _ in range(25):
                v = HALF + Fr(int(rng.integers(0, 3000)), 1000)
                u = t - KAPP * (v - HALF)
                if u < UMIN or tau2(u, v) > dom.vs or v > dom.vs:
                    continue
                checked += 1
                owners = [i for i in range(len(C)) if fr(C.u0[i]) <= u <= fr(C.u1[i]) and fr(C.v0[i]) <= v <= fr(C.v1[i])]
                assert owners, 'point of D^kap in no cell'
                if not any(i in inc[k] for i in owners):
                    miss += 1
    # negative control: the incidence computed with the sign of kap' flipped misses faces
    tau1_bad = lambda u, v: u - KAPP * (v - HALF)
    Cb = Cells(dom)
    for i in range(len(ue) - 1):
        for j in range(len(ve) - 1):
            Cb.add(ue[i], ue[i + 1], ve[j], ve[j + 1])
    Cb.t1 = []
    for i in range(len(Cb)):
        P = dom.polygon(Cb.u0[i], Cb.u1[i], Cb.v0[i], Cb.v1[i]); a = [tau1_bad(*p) for p in P]; Cb.t1.append((min(a), max(a)))
    incb = incidence(Cb, S, 1)
    for k in range(S.K):
        for _ in range(4):
            t = S.e[k] + (S.e[k + 1] - S.e[k]) * Fr(int(rng.integers(0, 1000)), 1000)
            for _ in range(25):
                v = HALF + Fr(int(rng.integers(0, 3000)), 1000)
                u = t - KAPP * (v - HALF)
                if u < UMIN or tau2(u, v) > dom.vs or v > dom.vs:
                    continue
                owners = [i for i in range(len(Cb)) if fr(Cb.u0[i]) <= u <= fr(Cb.u1[i]) and fr(Cb.v0[i]) <= v <= fr(Cb.v1[i])]
                if not any(i in incb[k] for i in owners):
                    wrong += 1
    return dict(points=checked, missed=miss, negative_control_missed=wrong)


if __name__ == '__main__':
    print(selftest_geometry())
