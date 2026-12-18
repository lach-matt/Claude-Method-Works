"""SLAB-G: S_F, S_M (and the parts of r, eps, eps_M) of level four on tau-slabs, from a provider.

The forms are the text's (chapters/87-ten-l5.md; see TRANSCRIPTION.md):
  S_F^aleph = mu^(-3/2) ( int_(-10)^(u*) sup_(Sigma_1(t, v*)) (a_o e^(phi/2)) dt + int_(1/2)^(v*) sup_(Sigma_2(u*, t)) (a_i e^(phi/2)) dt )
              (def:tl5-hfs-constants, carried to aleph by def:tl5-hfaleph-constants 11904)
  S_M^aleph = S_M^Lambda = mu^(-3/2) int_(-10)^(u*) w_t ( cMq1 X^Lam_(1,t) Y^Lam_(1,t) + cMq2 X^Om_(2,t) Y^Om_(2,t) ) dt
              (lem:tl5-hflambda-mixed 11512, lem:tl5-hfomega-mixed 11221), w_t = e^(phi(t, v*)/2) [2 Om^2 (1 + c/kap')^(1/2)]_t m(t)
Each bracket [f]_t is a supremum over Sigma_1(t, v*); on the slab I_k it is replaced by the slab maximum M_k[f] (slabg.SlabMax),
every factor of the integrand being nonnegative and every bracket at t in I_k at most M_k[f], so the slab integrand
bound is the product of the slab maxima and the slab sum is an upper bound of the integral.

Point functions the provider must supply (names): ao, ai (S_F); Om, m, v6R3, v8R3, kk2, k2p, k0u, kmu, w1, w2, lG, lJG,
LP2, D (= |D dgam|), dg2 (= 2|dgam|^2), l2, kg (= k_gamma), v4R3 (S_M).  Scalars: mu, cA (= c^M q_1, i.e. cMq1 q3), cB
(= c^M q_2), C3 (= C_(E,3)), C4 (= C_(E,4)), and the option weights U_Om, the u_M grid UM.
"""
import math
from fractions import Fraction as Fr
import numpy as np
from slabg import (IV, Slabs, SlabMax, grid_cells, incidence, iv_sum_up, up, down, fr, weakest, rup, rdn, HALF, UMIN, KAP, KAPP, DET)

TIE = 1e-12          # relative: two outward-rounded bounds within TIE are a tie (their rounding paths differ by ulps)
from phi import exp_half_up


class Ops:
    """the same bracket formula in interval mode (cell enclosures) and in point mode (values at corners)"""
    def __init__(self, iv):
        self.iv = iv

    def K(self, x):
        return IV.of(float(x)) if self.iv else float(x)

    def sq(self, a):
        return a.sq() if self.iv else a * a

    def sqrt(self, a):
        return a.sqrt() if self.iv else np.sqrt(np.maximum(a, 0.0))

    def mx(self, a, b):
        return a.max(b) if self.iv else np.maximum(a, b)

    def div(self, a, b):
        return a / IV.of(b) if self.iv else a / b


OPS_IV, OPS_PT = Ops(True), Ops(False)


class Assembly:
    def __init__(self, prov, dom, uu, vv, mode='tau', dmax=6, iters=400):
        self.P, self.dom, self.mode = prov, dom, mode
        self.C, self.ext = grid_cells(dom, uu, vv)
        self.ao, self.ai, self.rlab = prov.rates()
        self.cacheo, self.cachei = {}, {}
        self.dmax, self.iters = dmax, iters
        self.labels = set([self.rlab])
        # mode 'tau': on Sigma_1(t, v*) tau1 = t, so e^(Phi_o(tau1)/2) = e^(Phi_o(t)/2) is common to the face and leaves the
        # bracket: int_(I_k) sup_face (F e^(phi/2)) dt <= M_k[F e^(Phi_i(tau2)/2)] int_(I_k) e^(Phi_o(t)/2) dt (and the same
        # with o, i exchanged on Sigma_2); the last integral is bounded by wint, so the weight costs no slab slack
        self.factor = (mode == 'tau')
        self.wcache = {}

    # ---- the weight
    def Phio(self, a):
        a = min(a, self.dom.us)
        if a not in self.cacheo:
            self.cacheo[a] = self.ao.Phi(a)
        return self.cacheo[a]

    def Phii(self, b):
        b = min(b, self.dom.vs)
        if b not in self.cachei:
            self.cachei[b] = self.ai.Phi(b)
        return self.cachei[b]

    def ehalf_cells(self, ids, S, k, which):
        """upper bounds of e^(phi/2) on each cell's part in D^kap cap {tau_which in I_k}.  mode 'tau': phi = Phi_o(tau1) +
        Phi_i(tau2) (the text, prop:tl5-hf-linear); mode 'uv': phi = Phi_o(u) + Phi_i(v) (the evaluator's weight)"""
        C = self.C; out = np.empty(len(ids))
        for n, i in enumerate(ids):
            a = C.t1[i][1]; b = C.t2[i][1]
            if self.factor:                                  # only the factor that varies over the face
                out[n] = exp_half_up(up(self.Phii(b))) if which == 1 else exp_half_up(up(self.Phio(a)))
                continue
            if which == 1:
                a = min(a, S.e[k + 1])
            else:
                b = min(b, S.e[k + 1])
            if self.mode == 'uv':
                a = min(a, fr(C.u1[i])); b = min(b, fr(C.v1[i]))
            out[n] = exp_half_up(up(self.Phio(a) + self.Phii(b)))
        return out

    def wint(self, S, k, which, m=8):
        """upper bound of int over slab k of e^(Phi(t)/2) dt, Phi = Phi_o (which 1) or Phi_i (which 2).  The slab is split at
        the rate's nodes and into m pieces; on a piece [x0, x1] the rate is linear, so Phi(t) <= Phi(x0) + amax (t - x0) with
        amax its larger end value, and the piece contributes at most e^(Phi(x0)/2) (e^(amax h/2) - 1)/(amax/2)."""
        key = (id(S), k, which)
        if key in self.wcache:
            return self.wcache[key]
        r = self.ao if which == 1 else self.ai
        a, b = S.e[k], S.e[k + 1]
        cuts = sorted(set([a, b] + [a + (b - a) * Fr(j, m) for j in range(1, m)] + [x for x in r.t if a < x < b]))
        tot = 0.0
        for x0, x1 in zip(cuts, cuts[1:]):
            g = float(up(max(r.value(x0), r.value(x1)))); h = float(up(x1 - x0))
            e0 = exp_half_up(float(up(r.Phi(x0))))
            assert g >= 0, 'rates must be nonnegative'
            q = h if g == 0 else math.expm1(0.5 * g * h) / (0.5 * g)
            tot = rup(tot + rup(e0 * q * (1 + 8 * 2.0 ** -53)))
        self.wcache[key] = tot
        return tot

    def wint_neg(self, S, k, which, m=8):
        """upper bound of int over slab k of e^(-Phi(t)/2) dt: on a piece Phi(t) >= Phi(x0) + amin (t - x0)"""
        key = (id(S), k, which, 'neg')
        if key in self.wcache:
            return self.wcache[key]
        r = self.ao if which == 1 else self.ai
        a, b = S.e[k], S.e[k + 1]
        cuts = sorted(set([a, b] + [a + (b - a) * Fr(j, m) for j in range(1, m)] + [x for x in r.t if a < x < b]))
        tot = 0.0
        for x0, x1 in zip(cuts, cuts[1:]):
            g = float(down(min(r.value(x0), r.value(x1)))); h = float(up(x1 - x0))
            assert g >= 0, 'rates must be nonnegative'
            e0 = exp_neg_up(0.5 * float(down(r.Phi(x0))))
            q = h if g == 0 else -math.expm1(-0.5 * g * h) / (0.5 * g)
            tot = rup(tot + rup(e0 * q * (1 + 8 * 2.0 ** -53)))
        self.wcache[key] = tot
        return tot

    def slab_sum(self, S, M, which):
        """(float up, Fraction) of sum_k M_k int_(slab k) e^(Phi(t)/2) dt (mode tau, factored) or sum_k |I_k| M_k"""
        if self.factor:
            return iv_sum_up([fr(self.wint(S, k, which)) for k in range(S.K)], M)
        return iv_sum_up(S.w, M)

    def ehalf_face(self, t):
        """e^(phi(t, v*)/2) at the slab's right end (w_t): phi(t, v*) = Phi_o(t) + Phi_i(v*), increasing in t"""
        return exp_half_up(up(self.Phio(t) + self.Phii(self.dom.vs)))

    # ---- a bracket as a SlabMax
    def bracket(self, f, S, which=1, ephi=False, refine=True, slabs=None, inc=None):
        """f(get, ops) the point function; get(name) an IV (cell mode) or corner values (point mode)"""
        P, C = self.P, self.C

        def bound(ids, k):
            ids = list(ids)
            hi = leafmax(f(lambda nm: P.cell(nm, C, ids), OPS_IV).hi, len(ids))
            pt = f(lambda nm: P.corners(nm, C, ids), OPS_PT)
            att = np.max(np.broadcast_to(pt, (len(ids),) + np.shape(pt)[1:]).reshape(len(ids), -1), axis=1)
            if ephi:
                e = self.ehalf_cells(ids, S, k, which)
                hi = rup(hi * e); att = att * e
            return hi, att
        return SlabMax(C, S, which, bound, inc=inc, refine=refine, dmax=self.dmax, iters=self.iters, slabs=slabs)

    def cellvals(self, f, ids):
        """upper bounds of f on the given cells (no slab), vectorised"""
        return leafmax(f(lambda nm: self.P.cell(nm, self.C, ids), OPS_IV).hi, len(ids))


def leafmax(h, n):
    """a bracket's upper bounds on n cells: per leaf piece (n, m) -> the maximum over the pieces; (n,) or a scalar as is"""
    h = np.asarray(h, float)
    if h.ndim == 2:
        h = h.max(axis=1)
    return np.broadcast_to(h, (n,)).astype(float)


def slabmax_from_cells(hi, inc):
    """per-slab maximum of per-cell upper bounds (no refinement); hi indexed by cell id"""
    return np.array([hi[ids].max() if ids else 0.0 for ids in inc])


def scal(P, name):
    v, lab = P.scalar(name)
    return v, lab


# ------------------------------------------------------------------------------------------------------------ S_F
def S_F(A, S1, S2, refine=True):
    """S_F (without mu^(-3/2) and the evaluator's post-factor): the two face integrals, upper bounds"""
    fo = lambda g, o: g('ao')
    fi = lambda g, o: g('ai')
    Mo = A.bracket(fo, S1, which=1, ephi=True, refine=refine)
    Mi = A.bracket(fi, S2, which=2, ephi=True, refine=refine)
    Io, Io_q = A.slab_sum(S1, Mo.M, 1); Ii, Ii_q = A.slab_sum(S2, Mi.M, 2)
    mu, lab = scal(A.P, 'mu')
    m15lo = (mu.sqrt() * mu).lo
    tot = up((Io_q + Ii_q) / Fr(float(m15lo)))
    return dict(o=Io, i=Ii, SF=tot, label=weakest(A.P.label, lab, A.rlab),
                nref=(Mo.nref, Mi.nref), ncells=(int(Mo.ncells.sum()), int(Mi.ncells.sum())), Mo=Mo, Mi=Mi)


# ------------------------------------------------------------------------------------------------------------ S_M
def _opts(P):
    U, _ = P.scalar('U_Om'); U = np.atleast_1d(U.hi)
    return [(float(u), f) for u in U for f in (1, 2)]


def Y1opt(u, f, mu):
    """the option bracket of eq:tl5-hflambda-factors: v0^6 R^-3 (mu c0 k2' + c1 LP2), r = 3 pairs of lem:tl5-hfomega-transport"""
    def g(get, o):
        D = get('D')
        c0 = (o.K(u) + o.div(o.K(18.0) * o.sq(D), u)) if f == 1 else (o.K(u) + o.K(6.0) * D)
        c1 = o.div(o.K(2.0 if f == 1 else 1.0), u)
        return get('v6R3') * (o.K(mu) * c0 * get('k2p') + c1 * get('LP2'))
    return g


def Y2opt(u, f):
    """the r = 2 inner option of eq:tl5-hfomega-factors: v0^4 R^-3 max(c0 k0^j, c1 k_gamma)"""
    def g(get, o):
        D = get('D')
        c0 = (o.K(u) + o.div(o.K(8.0) * o.sq(D), u)) if f == 1 else (o.K(u) + o.K(4.0) * D)
        c1 = o.div(o.K(2.0 if f == 1 else 1.0), u)
        return get('v4R3') * o.mx(c0 * get('k0u'), c1 * get('kg'))
    return g


def T30(uM):
    def g(get, o):
        return get('v6R3') * (o.K(uM) + o.div(o.K(18.0) * o.sq(get('D')), uM))
    return g


def S_M(A, S1, refine=True, choose='least', use_dec=True):
    """S_M^Lambda at N = 4 with the options fixed per slab.  Returns the slab sum (upper bound) and every slab's factors
    and option.  choose='least': the option with the least upper bound of the slab's S_M contribution, o-circle winning
    ties, then the least weight, form 1 before form 2 (the evaluator's order and strict <).  A tie is a difference
    below TIE relative: the outward-rounded bounds of ∘ and of an option take different rounding paths, so an exact tie
    would otherwise be decided by ulps."""
    P = A.P
    mu_iv, lab_mu = scal(P, 'mu'); mu = float(mu_iv.hi)
    sqmu = mu_iv.sqrt()
    labs = [P.label, lab_mu, A.rlab]
    br = {}
    plain = dict(Om=lambda g, o: g('Om'), m=lambda g, o: g('m'), x3=lambda g, o: g('v6R3'), x4=lambda g, o: g('v8R3'),
                 kk2=lambda g, o: g('kk2'), l2=lambda g, o: g('l2'), t31=lambda g, o: g('v6R3') * g('dg2'),
                 t2=lambda g, o: g('v4R3') * o.mx(o.K(1.0) + o.K(8.0) * o.sq(g('D')), g('dg2')),
                 XA=lambda g, o: g('k2p') + g('w1') * g('k0u'),
                 XB=lambda g, o: g('lG') * o.sqrt(g('k2p')) + (g('lJG') + (sqmu if o.iv else math.sqrt(mu)) * o.sqrt(g('w2'))) * o.sqrt(g('kmu')))
    # the decomposed brackets: every option's bracket is at most a fixed combination of these (the supremum of a sum is
    # at most the sum of the suprema, and that of a max the max of the suprema), so once they are refined every option
    # has a refined upper bound in every slab and the least of all 194 (and of all 49 u_M for o-circle) can be chosen
    dec = dict(y1P=lambda g, o: g('v6R3') * g('k2p'), y1Q=lambda g, o: g('v6R3') * o.sq(g('D')) * g('k2p'),
               y1R=lambda g, o: g('v6R3') * g('D') * g('k2p'), y1L=lambda g, o: g('v6R3') * g('LP2'),
               y2P=lambda g, o: g('v4R3') * g('k0u'), y2Q=lambda g, o: g('v4R3') * o.sq(g('D')) * g('k0u'),
               y2R=lambda g, o: g('v4R3') * g('D') * g('k0u'), y2G=lambda g, o: g('v4R3') * g('kg'),
               x3D=lambda g, o: g('v6R3') * o.sq(g('D')))
    if not use_dec:                         # selection on base-cell bounds alone (the first version; a cost study)
        dec = {}
    for nm, f in list(plain.items()) + list(dec.items()):
        br[nm] = A.bracket(f, S1, which=1, refine=refine)
    M = {k: v.M for k, v in br.items()}
    # options: every option's bound per slab = the smaller of its base-cell bound and its decomposed refined bound
    base = [i for i in range(len(A.C)) if A.C.depth[i] == 0]
    inc = incidence(A.C, S1, 1, ids=base)
    opts = _opts(P)
    UM = np.atleast_1d(P.scalar('UM')[0].hi)
    Y1u = np.array([slabmax_from_cells(_full(A, Y1opt(u, f, mu), base), inc) for (u, f) in opts])       # (nopt, K)
    Y2u = np.array([slabmax_from_cells(_full(A, Y2opt(u, f), base), inc) for (u, f) in opts])
    T30u = np.array([slabmax_from_cells(_full(A, T30(uM), base), inc) for uM in UM])                    # (nUM, K)
    Uc = np.array([u for (u, f) in opts])[:, None]; F1 = np.array([f == 1 for (u, f) in opts])[:, None]
    if use_dec:
        g_ = lambda nm: M[nm][None, :]
        y1d = np.where(F1, rup(rup(mu * rup(rup(Uc * g_('y1P')) + rup(rup(18.0 * g_('y1Q')) / Uc))) + rup(rup(2.0 * g_('y1L')) / Uc)),
                       rup(rup(mu * rup(rup(Uc * g_('y1P')) + rup(6.0 * g_('y1R')))) + rup(g_('y1L') / Uc)))
        y2d = np.where(F1, np.maximum(rup(rup(Uc * g_('y2P')) + rup(rup(8.0 * g_('y2Q')) / Uc)), rup(rup(2.0 * g_('y2G')) / Uc)),
                       np.maximum(rup(rup(Uc * g_('y2P')) + rup(4.0 * g_('y2R'))), rup(g_('y2G') / Uc)))
        Um = UM[:, None]
        t30d = rup(rup(Um * g_('x3')) + rup(rup(18.0 * g_('x3D')) / Um))
        Y1u = np.minimum(Y1u, y1d); Y2u = np.minimum(Y2u, y2d); T30u = np.minimum(T30u, t30d)
    # o-circle: Y_(o,t) := Y^l_(1,t) [k2]_t^(1/2), Y^l = (mu t30(u_M) + t31(u_M) [l(V2)]^2)^(1/2), u_M per slab from UM
    # R-SLAB-G fix: every product and the sum rounded up (the original rounded only the sum, after two nearest steps)
    csq = rup(rup(mu * T30u) + rup(rup(M['t31'][None, :] / UM[:, None]) * rup(M['l2'] ** 2)[None, :]))
    circ_sq = np.min(csq, axis=0)
    iuM = np.argmin(csq, axis=0)
    Ycirc = rup(np.sqrt(rup(circ_sq * M['kk2'])))
    K = S1.K
    ch = np.full(K, -1); Y1 = Ycirc.copy()
    if choose == 'least':
        for k in range(K):
            best = Ycirc[k]
            for n in range(len(opts)):
                y = rup(math.sqrt(Y1u[n, k]))
                if y < best * (1 - TIE):
                    best = y; ch[k] = n
            Y1[k] = best
    elif choose == 'circ':
        pass
    else:
        raise ValueError(choose)
    # refine the chosen option's bracket in its slabs
    nref = sum(b.nref for b in br.values())
    if refine:
        for n in sorted(set(ch[ch >= 0].tolist())):
            ks = [k for k in range(K) if ch[k] == n]
            u, f = opts[n]
            sm = A.bracket(Y1opt(u, f, mu), S1, which=1, refine=True, slabs=ks, inc=inc)
            nref += sm.nref
            for k in ks:
                Y1[k] = min(Y1[k], rup(math.sqrt(sm.M[k])))
    # o-circle chosen: refine its t_(3,0)(u_M) bracket in those slabs (grouped by u_M)
    if refine:
        cks = [k for k in range(K) if ch[k] < 0]
        for i in sorted(set(iuM[cks].tolist())):
            ks = [k for k in cks if iuM[k] == i]
            bt = A.bracket(T30(UM[i]), S1, which=1, refine=True, slabs=ks, inc=inc)
            nref += bt.nref
            for k in ks:
                v = rup(math.sqrt(rup(rup(rup(mu * bt.M[k]) + rup(rup(M['t31'][k] / UM[i]) * rup(M['l2'][k] ** 2))) * M['kk2'][k])))
                Ycirc[k] = min(Ycirc[k], v); Y1[k] = min(Y1[k], v)
    # Y^Om_(2,t) = min(Y_(2,t) [k2]^(1/2), min_o [v4 R^-3 max(c0 k0^j, c1 k_gamma)]^(1/2)): per slab the smaller of the
    # base form and the option of least base-cell bound, that option's bracket then refined in its slabs (any option is
    # an upper bound of the minimum at every t, so this is a valid bound; no choice is involved)
    Y2base = rup(np.sqrt(rup(M['t2'] * M['kk2'])))
    n2 = np.argmin(Y2u, axis=0)
    Y2o = rup(np.sqrt(Y2u[n2, np.arange(K)]))
    ch2 = np.where(Y2o < Y2base, n2, -1)
    Y2 = np.minimum(Y2base, Y2o)
    if refine:
        for n in sorted(set(ch2[ch2 >= 0].tolist())):
            ks = [k for k in range(K) if ch2[k] == n]
            u, f = opts[n]
            b2 = A.bracket(Y2opt(u, f), S1, which=1, refine=True, slabs=ks, inc=inc)
            nref += b2.nref
            for k in ks:
                Y2[k] = min(Y2[k], rup(math.sqrt(b2.M[k])))
    # the slab integrand
    cA, lA = scal(P, 'cA'); cB, lB = scal(P, 'cB'); C3, l3 = scal(P, 'C3'); C4, l4 = scal(P, 'C4')
    labs += [lA, lB, l3, l4]
    ev = exp_half_up(up(A.Phii(A.dom.vs)))                  # e^(Phi_i(v*)/2): w_t's phi(t, v*) = Phi_o(t) + Phi_i(v*)
    W = [rup(A.wint(S1, k, 1) * ev) for k in range(K)]       # (the same in both readings, so in both modes)
    X1 = rup(C3.hi * rup(rup(np.sqrt(M['x3'])) * rup(np.sqrt(M['XA']))))
    X2 = rup(C4.hi * rup(rup(np.sqrt(M['x4'])) * M['XB']))
    w = rup(M['Om'] * M['m'])
    partA = rup(w * rup(cA.hi * rup(X1 * Y1)))
    partB = rup(w * rup(cB.hi * rup(X2 * Y2)))
    Wf = [fr(x) for x in W]
    IA, IA_q = iv_sum_up(Wf, partA); IB, IB_q = iv_sum_up(Wf, partB)
    m15lo = float((mu_iv.sqrt() * mu_iv).lo)
    SM = up((IA_q + IB_q) / Fr(m15lo))
    return dict(A=IA, B=IB, SM=SM, label=weakest(*labs), choice=ch, choice2=ch2, opts=opts, iuM=iuM, Y1=Y1, Y2=Y2, X1=X1, X2=X2, w=w, W=Wf,
                Ycirc=Ycirc, partA=partA, partB=partB, M=M, nref=nref, br=br,
                n_circ=int((ch < 0).sum()), n_form2=int(sum(1 for n in ch if n >= 0 and opts[n][1] == 2)))


def _full(A, f, ids):
    hi = np.zeros(len(A.C))
    hi[ids] = A.cellvals(f, ids)
    return hi


# ------------------------------------------------------------------------------- the line structure of the base cells
def exp_neg_up(phi_lo):
    """upper bound of e^(-phi) for phi >= phi_lo"""
    return math.exp(-phi_lo) * (1 + 4 * 2.0 ** -53)


class Lines:
    """the base cells (depth 0, or split depth times) grouped by row (which 1: faces Sigma_1(t, v*) are parametrised by v,
    dtau2/(1 - kap kap') = dv) or column (which 2: Sigma_2(u*, t) by u, dtau1/(1 - kap kap') = du); the rows partition
    the parameter range and refine every cell's range.  A face of slab k meets row j only in base cells whose range
    covers row j and that meet slab k (its points have tau_which = t in I_k), and its part in row j has v-measure at
    most the row's height inside [1/2, v*]: so int_face g dv <= sum_j h_j max_(i covers row j, i meets I_k) [g]_i."""
    def __init__(self, A, S, which, depth=0):
        C = A.C; dom = A.dom
        base = [i for i in range(len(C)) if C.depth[i] == 0]
        for _ in range(depth):                       # the cells of a regular sub-grid: every base cell split depth times
            base = [j for i in base for j in (C.children(i) if C.splittable(i) else [i])]
        # R-SLAB-G fix: the rows are the intervals of the partition refined by every base cell's clipped range, and a cell
        # belongs to every row its range covers.  (Keyed by the first cell's v0, an unsplittable cell kept at depth d
        # beside split ones -- the one-ulp column [-10, uu[0]] -- gave rows that overlap, and the sum over rows counted
        # their common part twice: a valid but looser bound at depth >= 1.)  At depth 0 the rows are the grid's, as before.
        if which == 1:
            rng = lambda i: (max(fr(C.v0[i]), HALF), min(fr(C.v1[i]), dom.vs))
        else:
            rng = lambda i: (max(fr(C.u0[i]), UMIN), min(fr(C.u1[i]), dom.us))
        R = {i: rng(i) for i in base}
        pts = sorted(set(x for a, b in R.values() if b > a for x in (a, b)))
        pos = {x: n for n, x in enumerate(pts)}
        self.rows = {i: (list(range(pos[a], pos[b])) if b > a else []) for i, (a, b) in R.items()}
        self.line = {i: (r[0] if r else -1) for i, r in self.rows.items()}
        self.lo = pts[:-1]; self.hi = pts[1:]
        self.h = [b - a for a, b in zip(self.lo, self.hi)]
        self.inc = incidence(C, S, which, ids=base)
        self.base = base; self.which = which; self.S = S; self.nl = len(self.lo)
        # the faces' parameter range over the slab: [1/2, max_t vtop(t)] (which 1), [-10, max_t utop(t)] (which 2); top(t)
        # is a minimum of linear functions (concave), so its max over [a, b] is at a, b or the kink, exactly
        us, vs = dom.us, dom.vs
        if which == 1:
            top = lambda t: min(HALF + (t + 10) / KAPP, (vs - KAP * (t + 10) - KAP * KAPP / 2) / DET, vs)
            kink = -10 + KAPP * (vs - HALF)
        else:
            top = lambda t: min(UMIN + (t - HALF) / KAP, (us + 10 * KAP * KAPP - KAPP * (t - HALF)) / DET, us)
            kink = HALF + KAP * (us + 10)
        self.top = []
        for k in range(S.K):
            a, b = S.e[k], S.e[k + 1]
            self.top.append(max([top(a), top(b)] + ([top(kink)] if a <= kink <= b else [])))

    def hk(self, j, k):
        """the height of line j inside the faces' parameter range over slab k"""
        return max(min(self.hi[j], self.top[k]) - self.lo[j], Fr(0))

    def bound(self, cellhi):
        """per slab: sum_j h_j max over the line's cells meeting the slab of cellhi (indexed by cell id), rounded up"""
        out = np.zeros(self.S.K)
        for k, ids in enumerate(self.inc):
            m = {}
            for i in ids:
                for j in self.rows[i]:
                    m[j] = max(m.get(j, 0.0), float(cellhi[i]))
            out[k] = iv_sum_up([self.hk(j, k) for j in m], [m[j] for j in m])[0] if m else 0.0
        return out


def cell_eneg(A, ids, S, which, k):
    """upper bounds of e^(-phi) on each cell's part in D^kap cap {tau_which in I_k} (rates >= 0: Phi increasing)"""
    C = A.C; out = np.empty(len(ids))
    for n, i in enumerate(ids):
        a = C.t1[i][0]; b = C.t2[i][0]
        if A.factor:                                         # e^(-Phi(t)) of the face's own tau leaves the norm (S_norm)
            a = max(a, UMIN); b = max(b, HALF)
            out[n] = exp_neg_up(float(down(A.Phii(b)))) if which == 1 else exp_neg_up(float(down(A.Phio(a))))
            continue
        if which == 1:
            a = max(a, S.e[k])
        else:
            b = max(b, S.e[k])
        if A.mode == 'uv':
            a = fr(C.u0[i]); b = fr(C.v0[i])
        a = max(a, UMIN); b = max(b, HALF)
        out[n] = exp_neg_up(float(down(A.Phio(a) + A.Phii(b))))
    return out


def face_sq_up(A, S, which, f, weight=True, L=None, depth=0):
    """per slab, an upper bound of sup_(t in slab) int_(face(t)) f dmu dtau/(1 - kap kap') for a nonnegative point function
    f(get, ops) that INCLUDES the leaf measure's density (e.g. 2 pi^2 R^3 f^2), with e^(-phi) when weight"""
    L = L or Lines(A, S, which, depth)
    hi = np.zeros(len(A.C))
    base = L.base
    hi[base] = A.cellvals(f, base)
    if not weight:
        return L.bound(hi), L
    out = np.zeros(S.K)
    for k, ids in enumerate(L.inc):
        if not ids:
            continue
        e = cell_eneg(A, ids, S, which, k)
        m = {}
        for i, ee in zip(ids, e):
            g = rup(float(hi[i]) * ee)
            for j in L.rows[i]:
                m[j] = max(m.get(j, 0.0), g)
        out[k] = iv_sum_up([L.hk(j, k) for j in m], [m[j] for j in m])[0]
    return out, L


def S_norm(A, S1, S2, f1, f2, weight=True, depth=0):
    """the S-norm of def (3930-3932): int ||2 Om^2 s||_(1,t) dt + int ||2 sqrt(c) Om^2 s||_(2,t) dt on slabs, each
    ||.||_(w,t) bounded on slab k by (sum_lines h_j max [density]_cell)^(1/2); f1, f2 the squared integrands with the
    leaf density, e.g. f1 = vol (2 Om^2 s)^2"""
    q1, _ = face_sq_up(A, S1, 1, f1, weight, depth=depth); q2, _ = face_sq_up(A, S2, 2, f2, weight, depth=depth)
    n1 = rup(np.sqrt(q1)); n2 = rup(np.sqrt(q2))
    if weight and A.factor:      # ||f||_(1,t) = e^(-Phi_o(t)/2) (int_face e^(-Phi_i(tau2)) f^2)^(1/2) on Sigma_1(t, v*)
        I1, I1q = iv_sum_up([fr(A.wint_neg(S1, k, 1)) for k in range(S1.K)], n1)
        I2, I2q = iv_sum_up([fr(A.wint_neg(S2, k, 2)) for k in range(S2.K)], n2)
    else:
        I1, I1q = iv_sum_up(S1.w, n1); I2, I2q = iv_sum_up(S2.w, n2)
    return dict(o=I1, i=I2, S=up(I1q + I2q), n1=n1, n2=n2)


# ------------------------------------------------------------------------------------------------- r_w, r_M, eps_M
def r_w(A, S1, S2, names=('bro', 'bri'), factor=1.0, refine=True):
    """mu^(-3/2) (int sup_(Sigma_1) b_o dt + int sup_(Sigma_2) b_i dt), no e^(phi/2) (5834); names the point functions"""
    Mo = A.bracket(lambda g, o: g(names[0]), S1, which=1, ephi=False, refine=refine)
    Mi = A.bracket(lambda g, o: g(names[1]), S2, which=2, ephi=False, refine=refine)
    Io, Ioq = Mo.integral_up(); Ii, Iiq = Mi.integral_up()
    mu, lab = scal(A.P, 'mu')
    m15lo = float((mu.sqrt() * mu).lo)
    tot = up((Ioq + Iiq) * fr(factor) / Fr(m15lo)) if factor != 1.0 else up((Ioq + Iiq) / Fr(m15lo))
    return dict(o=Io, i=Ii, R=tot, nref=(Mo.nref, Mi.nref), label=weakest(A.P.label, lab))


def r_M(A, S1, sm, refine=True, depth=0):
    """the coefficients of rho and eta_0 in r_M^Lambda (11242, 11525) and eps_M / (rho eta_0) (7156) on the slabs of S_M,
    with S_M's options: the same o_k (and u_M) in Y' as in Y^Lambda_(1,t).  Needs v6 (= v0^6), v4 (= v0^4), k2z (k_2^z),
    vol (leaf density 2 pi^2 R^3); scalars rmn (mu/nu), Tq (T(y)), xz (x^z)."""
    P = A.P
    mu_iv, _ = scal(P, 'mu'); mu = float(mu_iv.hi)
    M = sm['M']
    br = {nm: A.bracket(lambda g, o, nm=nm: g(nm), S1, which=1, refine=refine) for nm in ('v6', 'v4', 'k2z')}
    area, _ = face_sq_up(A, S1, 1, lambda g, o: g('vol'), weight=False, depth=depth)
    rmn = float(scal(P, 'rmn')[0].hi); Tq = float(scal(P, 'Tq')[0].hi); xz = float(scal(P, 'xz')[0].hi)
    xzc = float(scal(P, 'xz')[0].hi)
    sig = rup(rup(br['k2z'].M / rdn(1.0 - xzc)) * rup(np.sqrt(area)))
    opts = sm['opts']; ch = sm['choice']; UM = np.atleast_1d(P.scalar('UM')[0].hi)
    c7 = rup(7.0 * rup(rmn ** 1.5))
    Yp = np.empty(S1.K)
    for k in range(S1.K):
        if ch[k] < 0:
            q = rup(M['t31'][k] / UM[sm['iuM'][k]])                 # t_(3,1)(t; u_M) = [2 u^-1 v6R3 |dg|^2]
        else:
            u, f = opts[ch[k]]; c1 = rup((2.0 if f == 1 else 1.0) / u)     # R-SLAB-G fix: c1 = 2/u or 1/u rounded up
            q = rup(rup(c1 * M['t31'][k]) / 2.0)                    # [v6R3 c1 dgam^2] = c1 [v6R3 dg2] / 2
        Yp[k] = rup(c7 * rup(rup(math.sqrt(q)) * sig[k]))           # R-SLAB-G fix: the root rounded up before the product
    m15 = rup(mu ** 1.5)
    Ypp1 = rup(m15 * rup(math.pi * rup(np.sqrt(rup(98.0 * br['v6'].M)))))
    Ypp2 = rup(m15 * rup(math.pi * rup(np.sqrt(rup(686.0 * br['v4'].M)))))
    C4 = scal(P, 'C4')[0].hi; cA = scal(P, 'cA')[0].hi; cB = scal(P, 'cB')[0].hi
    Xp = rup(rup(math.sqrt(301.0) * Tq * rmn ** 2 * (1 + 8 * 2.0 ** -53)) * rup(C4 * rup(rup(np.sqrt(M['x4'])) * sig)))
    w, X1, X2, Y2 = sm['w'], sm['X1'], sm['X2'], sm['Y2']
    prho = rup(w * rup(rup(cA * rup(X1 * Yp)) + rup(cB * rup(Xp * Y2))))
    peta = rup(w * rup(rup(cA * rup(X1 * Ypp1)) + rup(cB * rup(X2 * Ypp2))))
    peps = rup(w * rup(cB * rup(Xp * Ypp2)))
    m15lo = float((mu_iv.sqrt() * mu_iv).lo)
    out = {}
    for nm, p in (('rMr', prho), ('rM0', peta), ('eMc', peps)):
        v, q = iv_sum_up(sm['W'], p)
        out[nm] = up(q / Fr(m15lo))
    out.update(sig=sig, area=area, Yp=Yp, Ypp1=Ypp1, Ypp2=Ypp2, Xp=Xp, nref=sum(b.nref for b in br.values()))
    return out
