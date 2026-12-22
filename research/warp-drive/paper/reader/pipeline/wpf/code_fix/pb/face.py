"""RIG-S3: domain geometry and face tables.

Chart cells are boxes in (t, sigma, x) (cells.py's chart; the endpoints on the 2^-24 grid).  On D-bar,
tau1 = u + kap'(v - 1/2) and tau2 = v + kap(u + 10) are increasing in u and v, and u, v increase with t, sigma, so over a
cell tau1, tau2 range between their values at the lower and the upper corner; these are enclosed by balls here and
returned outward (tau_ranges).

Past faces (87:3738): Sigma_1(a, b) = {tau1 = a, tau2 <= b} cap D-bar, times S^3; for a <= u*, b <= v* it lies in D^kappa.
A FaceTable holds, for a nonnegative function f given by its upper bounds on the cells of a cover of D^kappa, the numbers

    FT[k, j] := max { up_f(C) : C meets {tau1 in [A_k, A_(k+1)]} and {tau2 <= b_j} },

so that sup over Sigma_1(a, b) of f <= FT[k, j] for every a in [A_k, A_(k+1)] and b <= b_j (proved: the cells cover the
face, and each cell that meets it is counted).  upper(a_lo, a_hi, b_hi) bounds the supremum over every face Sigma_1(a, b)
with a in [a_lo, a_hi] and b <= b_hi: the max over the slabs meeting [a_lo, a_hi] at the least b_j >= b_hi.  The faces
are nested in b (Sigma_1(a, b) grows with b), which is why the least b_j >= b_hi suffices."""
import math
import numpy as np
import ball as BL
import cells as CL

ch = CL.CHART
KAP = BL.Ball(np.array(0.01), np.array(2e-18))          # kap = kap' = 1/100 enclosed


def uv_balls(t, s):
    u = ((BL.asball(np.asarray(t, float)) + 1.0) * ch.h + ch.xa).sinh() * ch.a + (-1.0)
    v = (BL.asball(np.asarray(s, float)) * (ch.vb - ch.va) + (ch.va + ch.vb)) / 2.0
    return u, v


def taus(t, s):
    u, v = uv_balls(t, s)
    return u + KAP * (v + (-0.5)), v + KAP * (u + 10.0), u, v


def tau_ranges(boxes):
    """(t1lo, t1hi, t2lo, t2hi, ulo, uhi, vlo, vhi) per cell, outward"""
    a1, a2, ua, va = taus(boxes[:, 0, 0], boxes[:, 1, 0])
    b1, b2, ub, vb = taus(boxes[:, 0, 1], boxes[:, 1, 1])
    return (np.asarray(a1.lower()), np.asarray(b1.upper()), np.asarray(a2.lower()), np.asarray(b2.upper()),
            np.asarray(ua.lower()), np.asarray(ub.upper()), np.asarray(va.lower()), np.asarray(vb.upper()))


class Domain:
    """D^kappa for a case: u* in [US_LO, US_HI] (D*: -11/10 is not binary64), v* = 7/2"""
    def __init__(self, dom):
        self.dom = dom
        self.ustar = -2.0 if dom == 'A' else -1.1
        self.US_LO, self.US_HI = (-2.0, -2.0) if dom == 'A' else (-1.1 - 4.5e-16, -1.1 + 4.5e-16)
        self.VSTAR = 3.5

    def flags(self, boxes):
        """(may meet D^kappa, provably inside D^kappa) per cell"""
        t1lo, t1hi, t2lo, t2hi, ulo, uhi, vlo, vhi = tau_ranges(boxes)
        may = ~((t1lo > self.US_HI) | (t2lo > self.VSTAR))
        sure = (t1hi <= self.US_LO) & (t2hi <= self.VSTAR) & (uhi <= self.US_LO)
        return may, sure

    def t_range(self):
        """the chart t-interval covering u in [-10, u*] (2^-24 grid, outward)"""
        def t_of_w(wb):
            xi = -((wb + (wb * wb + 1.0).sqrt()).log())
            return (xi - ch.xa) / ch.h - 1.0
        t0 = math.floor(float(t_of_w(BL.Ball(np.array(9.0), np.array(0.0)) / ch.a).lower()) / CL.SNAP) * CL.SNAP
        w_end = BL.Ball(np.array(1.0), np.array(0.0)) if self.dom == 'A' else BL.Ball(np.array(0.1), np.array(1e-17))
        t1 = math.ceil(float(t_of_w(w_end / ch.a).upper()) / CL.SNAP) * CL.SNAP
        return t0, t1


def grid_boxes(t0, t1, nt, ns, nx):
    def iv(lo, hi, n):
        p = CL.snap(np.linspace(lo, hi, n + 1)); p[0], p[-1] = lo, hi
        return [(float(p[i]), float(p[i + 1])) for i in range(n)]
    tI, sI, xI = iv(t0, t1, nt), iv(-1.0, 1.0, ns), iv(-1.0, 1.0, nx)
    return np.array([[tI[i], sI[j], xI[k]] for i in range(nt) for j in range(ns) for k in range(nx)])


class FaceTable:
    def __init__(self, boxes, fup, slabs, bgrid):
        """boxes (n, 3, 2) covering D^kappa (cells that miss it may be included: harmless), fup (n,) upper bounds of f,
        slabs: increasing tau1 breakpoints A_0 < ... < A_K, bgrid: increasing tau2 thresholds, the last >= v*"""
        t1lo, t1hi, t2lo, t2hi = tau_ranges(boxes)[:4]
        self.A = np.asarray(slabs, float); self.b = np.asarray(bgrid, float)
        K, Jn = len(self.A) - 1, len(self.b)
        FT = np.full((K, Jn), 0.0)
        order = np.argsort(t2lo)
        for k in range(K):
            m = (t1hi >= self.A[k]) & (t1lo <= self.A[k + 1])
            if not m.any(): continue
            idx = order[m[order]]
            cm = np.maximum.accumulate(fup[idx]); keys = t2lo[idx]
            pos = np.searchsorted(keys, self.b, side='right')       # cells with t2lo <= b_j
            FT[k] = np.where(pos > 0, cm[np.maximum(pos - 1, 0)], 0.0)
        assert np.all(np.isfinite(FT)), 'a face table entry is infinite (a cell enclosure failed)'
        self.FT = FT

    def upper(self, a_lo, a_hi, b_hi):
        a_lo = np.atleast_1d(a_lo); a_hi = np.atleast_1d(a_hi); b_hi = np.atleast_1d(b_hi)
        k0 = np.clip(np.searchsorted(self.A, a_lo, side='right') - 1, 0, len(self.A) - 2)
        k1 = np.clip(np.searchsorted(self.A, a_hi, side='left') - 1, 0, len(self.A) - 2)
        j = np.searchsorted(self.b, b_hi, side='left')
        assert np.all(j < len(self.b)), 'b beyond the table'
        assert np.all(a_lo <= self.A[-1]) and np.all(a_hi >= self.A[0]), 'tau1 outside the slabs'
        out = np.empty(len(a_lo))
        for i in range(len(a_lo)):
            out[i] = self.FT[k0[i]:k1[i] + 1, j[i]].max()
        return out


def t_of_u(u): return (np.arcsinh((np.asarray(u) + 1.0) / ch.a) - ch.xa) / ch.h - 1.0
def s_of_v(v): return (2.0 * np.asarray(v) - ch.va - ch.vb) / (ch.vb - ch.va)


def face_probe_cells(a_lo, a_hi, b_lo, nv=9, xs=(-0.9, -0.5, 0.0, 0.5, 0.9), dt=2.0 ** -20, ds=2.0 ** -20, dx=2.0 ** -20):
    """small chart cells Q that provably meet the face Sigma_1(a, b) for EVERY a in [a_lo, a_hi] and b >= b_lo: tau1's
    range on Q contains [a_lo, a_hi] (so by continuity Q has a point with tau1 = a), tau2 <= b_lo on Q, and Q lies in
    D-bar (t >= -1, sigma >= -1).  For f >= 0 continuous, sup over the face of f >= the lower bound of f on any such Q
    (proved).  Returns the cells (m, 3, 2) (possibly empty)."""
    am = 0.5 * (a_lo + a_hi)
    out = []
    for vk in np.linspace(0.5, 3.5, nv):
        uk = am - 0.01 * (vk - 0.5)
        if uk < -10.0 or vk + 0.01 * (uk + 10.0) > b_lo: continue
        tk = float(CL.snap(t_of_u(uk))); sk = float(CL.snap(s_of_v(vk)))
        for w in (1, 4, 16, 64):
            box = np.array([[[tk - w * dt, tk + w * dt], [max(sk - w * ds, -1.0), sk + w * ds], [0.0, 0.0]]])
            if box[0, 0, 0] < -1.0: break
            t1lo, t1hi, t2lo, t2hi = tau_ranges(box)[:4]
            if t1lo[0] <= a_lo and t1hi[0] >= a_hi and t2hi[0] <= b_lo:
                for x in xs:
                    q = box[0].copy(); q[2] = [float(CL.snap(x)), float(CL.snap(x)) + dx]
                    out.append(q)
                break
    return np.array(out).reshape(-1, 3, 2)


def face_probe_cells_vx(a_lo, a_hi, b_lo, vx, dt=2.0 ** -20, ds=2.0 ** -20, dx=2.0 ** -20):
    """as face_probe_cells, at given (v, x) pairs (e.g. the centres of the cover cells where a face table is attained):
    small cells Q with tau1's range containing [a_lo, a_hi], tau2 <= b_lo on Q, Q in D-bar (proved by the same tests)"""
    am = 0.5 * (a_lo + a_hi)
    out = []
    for vk, xk in vx:
        uk = am - 0.01 * (vk - 0.5)
        if uk < -10.0 or vk + 0.01 * (uk + 10.0) > b_lo: continue
        tk = float(CL.snap(t_of_u(uk))); sk = float(CL.snap(s_of_v(vk)))
        if not (-1.0 <= sk <= 1.0): continue
        for w in (1, 4, 16, 64):
            box = np.array([[[tk - w * dt, tk + w * dt], [max(sk - w * ds, -1.0), min(sk + w * ds, 1.0)], [0.0, 0.0]]])
            if box[0, 0, 0] < -1.0: break
            t1lo, t1hi, t2lo, t2hi = tau_ranges(box)[:4]
            if t1lo[0] <= a_lo and t1hi[0] >= a_hi and t2hi[0] <= b_lo:
                x0 = float(CL.snap(min(max(xk, -1.0), 1.0 - dx)))
                if x0 < 0 < x0 + dx: x0 = 0.0
                q = box[0].copy(); q[2] = [x0, x0 + dx]
                out.append(q)
                break
    return np.array(out).reshape(-1, 3, 2)
