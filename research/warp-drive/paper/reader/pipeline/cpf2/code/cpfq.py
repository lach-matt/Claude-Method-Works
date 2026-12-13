"""WP-CPF2, the fast point route: the same compact operators (P, a, B, c, G) of every complex word as cpfp.point_words,
computed on one word per orbit of the two reflections and laid side by side where the engine allows it.  Every bound is
an enclosure of the same quantity as cpfp's; the proofs are in the WP-CPF2 report (sec. 2).

(R) Reflections.  sigma1: phi1 -> -phi1 (z <-> zb) and sigma2: phi2 -> -phi2 are isometries of every metric of che's
    form (g depends on phi1, phi2 only through dz dzb, dx = 2 d(z zb) and dphi2^2), fix every point of phase (0, 0), map
    Z_(s1 s2) to Z_(-s1 s2) and Z_(s1 -s2) (che.Chart.field_Z) and fix T.  So sigma_* pi^w = pi^(sigma w), every natural
    tensor of the eps-algebra of a word transforms the same way, and at a phase-0 point the stored frame F~ = (E0, E1,
    f1, f2, f3) is fixed by both except f2 -> -f2 (sigma1) and f3 -> -f3 (sigma2).  Hence for every word w and every
    tensor X of the algebra, with can = che.canon(w) = sigma(w) and d = (1, 1, 1, f1, f2) the signs of sigma:
        X[w](A, B, ..) = d_A d_B .. X[can](A, B, ..)          at every point of phase 0 (every point of the cell),
    exactly.  An enclosure of X[can] times these exact signs encloses X[w]: X is computed on the canonical words only
    (198 of 781 at m = 3) and read at any word through `sgather`.  Canonical words are closed under the parent of
    letters.Words (dropping the outermost letter keeps the innermost non-T letter), so the Lie recursion stays on them.
(L) Lanes.  che's derivative of a tagged component (che.Chart.der) acts entrywise along the cell axis and depends on the
    component only through (q, k2); the components of all canonical words with one (q, k2) are laid side by side along
    the cell axis (the stacking of PHI-F sec. 3.2) and differentiated in one call.  Every operation is the engine's own
    TMK/BJet operation, entrywise along that axis; the only differences from one call per component are the coefficient
    pairs kept by BJet's zero-skipping (a pair whose factor is identically zero on every lane) and the term counts in the
    rounding bounds, both covered by tmk.py's error model (E1, E4).
(B) Batched contractions.  cov2 and the frame change are the same TMK einsums with the word as a free index (E1: any
    summation order).
Nothing in the engine is changed or patched; the module only calls it."""
import sys, os, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, 'eng'), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import tmk as TK, che as CH, bjet as BJ, cpl, cpf, cpfp
import letters as LT
from tmk import TMK

ETAP = cpfp.ETAP
CHUNK_ELEMS = cpfp.CHUNK_ELEMS


# ------------------------------------------------------------------ the reflection plan
class Plan:
    """words of length <= kmax (cpfp.WordSet's order), each word's canonical representative and the signs d"""
    _cache = {}

    def __new__(cls, kmax):
        if kmax in cls._cache:
            return cls._cache[kmax]
        self = super().__new__(cls)
        self._build(kmax)
        cls._cache[kmax] = self
        return self

    def _build(self, kmax):
        WS = cpfp.WordSet(kmax)
        self.WS = WS
        n = WS.n
        rep = np.arange(n); sg = np.ones((n, 5))
        for i, w in enumerate(WS.words):
            if not w:
                continue
            z, ww = CH.canon(w[-1], tuple(w[:-1]))
            rep[i] = WS.idx[tuple(ww) + (z,)]
            for L in [w[-1]] + list(reversed(w[:-1])):          # innermost first, as che.canon
                if L:
                    sg[i, 3], sg[i, 4] = CH.SGN[L - 1]
                    break
        can = np.array(sorted(set(rep.tolist())), int)
        assert np.all(rep[can] == can) and can[0] == 0
        pos = -np.ones(n, int); pos[can] = np.arange(len(can))
        self.rep, self.sg, self.can = rep, sg, can
        self.cpos = pos[rep]                                    # storage position of each word's canonical
        self.ncan = len(can)
        self.crow, self.cst = {}, {}
        for k in range(1, kmax + 1):
            bl = WS.bylen[k]
            rows = np.nonzero(rep[bl] == bl)[0]
            self.crow[k] = rows                                 # rows of WS.split[k] of the canonical words
            self.cst[k] = pos[bl[rows]]                         # their storage positions
        # parents are canonical (the Lie recursion stays on canonical words)
        for i in can:
            w = WS.words[i]
            if len(w) > 1:
                assert rep[WS.idx[w[1:]]] == WS.idx[w[1:]]


def sgn_tensor(sg, r):
    """prod over r frame axes of the per-index signs: (n,) + (5,)*r, exact +-1"""
    n = sg.shape[0]
    s = np.ones((n,) + (5,) * r)
    for j in range(r):
        sh = [n] + [1] * r; sh[1 + j] = 5
        s = s * sg.reshape(sh)
    return s


def sgather(X, PL, ids, r):
    """X (canonical storage: (ncan,) + (5,)*r + (nc,)) at the words ids (WordSet indices): X[can(w)] times the exact
    signs of (R)"""
    ids = np.asarray(ids)
    j = PL.cpos[ids]
    s = sgn_tensor(PL.sg[ids], r)[..., None]
    rad = np.broadcast_to(X.rad, X.shape)
    return TMK(X.c[:, j] * s[None], rad[j] * np.abs(s))


def fill(X, PL, r):
    """X at every word of PL's WordSet"""
    return sgather(X, PL, np.arange(PL.WS.n), r)


def tzeros(shape):
    return TMK(np.zeros((TK.kc(),) + tuple(shape)), np.zeros(tuple(shape)))


def tcat(parts, axis=0):
    if len(parts) == 1:
        return parts[0]
    return TMK(np.concatenate([p.c for p in parts], axis=axis + 1),
               np.concatenate([np.broadcast_to(p.rad, p.shape) for p in parts], axis=axis))


# ------------------------------------------------------------------ convolutions on canonical words
def _nfr(s):
    return len(s) - 1                                           # frame axes of an operand spec ('...p')


def conv_q(PL, X, Y, spec, x0=True, y0=True, scale=None):
    """cpfp.conv with X, Y and the result in canonical storage: the result is computed at the canonical words only, by
    cpfp.conv's per-word formula, reading X and Y at the sub-words through sgather"""
    WS = PL.WS
    ins, o = spec.split('->'); a, b = ins.split(',')
    sp = 'w%s,w%s->w%s' % (a, b, o)
    ra, rb = _nfr(a), _nfr(b)
    Z = None
    for k in range(1, WS.kmax + 1):
        S, Cm = WS.split[k]
        rows = PL.crow[k]
        masks = [m for m in range(2 ** k) if (x0 or m != 0) and (y0 or m != 2 ** k - 1)]
        nm = len(masks); nw = len(rows)
        if nm == 0:
            Zk = tzeros((nw,) + tuple(X.shape[-1] if ch == 'p' else 5 for ch in o))
        else:
            Sx = S[rows][:, masks]; Cy = Cm[rows][:, masks]
            big = 5 ** (max(len(a), len(b), len(o)) - 1)
            per = max(1, int(CHUNK_ELEMS // max(1, nm * big * X.c.shape[0] * X.shape[-1] * 3)))
            parts = []
            for w0 in range(0, nw, per):
                w1 = min(nw, w0 + per)
                Pz = TK.einsum(sp, sgather(X, PL, Sx[w0:w1].ravel(), ra), sgather(Y, PL, Cy[w0:w1].ravel(), rb))
                Pz = Pz.reshape((w1 - w0, nm) + Pz.shape[1:])
                parts.append(cpl.tsum(Pz, 1))
            Zk = tcat(parts)
        if Z is None:
            Z = tzeros((PL.ncan,) + Zk.shape[1:])
            if x0 and y0:
                Z[0] = TK.einsum(spec, X[0], Y[0])
        Z[PL.cst[k]] = Zk
    if scale is not None:
        Z = Z * float(scale)
    return Z


def conv_seq_q(PL, X, base, spec):
    """cpfp.conv_seq (x0 False, y0 True) on canonical storage: Z = base(empty) - X Z"""
    WS = PL.WS
    ins, o = spec.split('->'); a, b = ins.split(',')
    sp = 'w%s,w%s->w%s' % (a, b, o)
    ra, rb = _nfr(a), _nfr(b)
    Z = tzeros((PL.ncan,) + base.shape)
    Z[0] = base
    for k in range(1, WS.kmax + 1):
        S, Cm = WS.split[k]
        rows = PL.crow[k]
        masks = list(range(1, 2 ** k))
        Sx = S[rows][:, masks]; Cy = Cm[rows][:, masks]
        Pz = TK.einsum(sp, sgather(X, PL, Sx.ravel(), ra), sgather(Z, PL, Cy.ravel(), rb))
        Pz = Pz.reshape((len(rows), len(masks)) + Pz.shape[1:])
        Z[PL.cst[k]] = -cpl.tsum(Pz, 1)
    return Z


# ------------------------------------------------------------------ word inputs: lanes along the cell axis
def tile_tmk(T, L):
    rad = np.broadcast_to(T.rad, T.shape)
    return TMK(np.tile(T.c, (1,) * (T.c.ndim - 1) + (L,)), np.tile(rad, (1,) * (rad.ndim - 1) + (L,)))


class _LaneChart:
    """the one attribute of che.Chart that Chart.der reads (xp1 = 1 + x), laid out L times along the cell axis"""

    def __init__(self, C, L):
        self.xp1 = BJ.BJet(tile_tmk(C.xp1.c, L), C.xp1.N)


def dense012_lanes(C, V0, Ts, nc, gkey=None):
    """cpfp.dense012 of every tensor of the list Ts (rank 2, che.Ten) at once: returns TMK arrays h0 (n, 5, 5, nc),
    h1 (n, 5, 5, 5, nc), h2 (n, 5, 5, 5, 5, nc) with h1[i, r, I] = e_r (T_i)_I and h2[i, s, r, I] = e_s e_r (T_i)_I
    (che's derivatives in the chart's basis) at phase 0.  gkey (selftest only): the lane key (q, k2) -> key, default the
    identity; the control groups by q alone and must disagree"""
    n = len(Ts)
    KC = TK.kc()
    h0 = tzeros((n, 5, 5, nc)); h1 = tzeros((n, 5, 5, 5, nc)); h2 = tzeros((n, 5, 5, 5, 5, nc))
    groups = {}
    for i, T in enumerate(Ts):
        assert len(T.sl) == 2
        for I, F in T.c.items():
            assert F.N >= 2, ('order', F.N)
            kk = (T.q(I), T.k[1]) if gkey is None else gkey(T.q(I), T.k[1])
            groups.setdefault(kk, []).append((i, I, F.trunc(2) if F.N > 2 else F))
    rp = {}
    def rpow(qq, L):
        key = (abs(qq), L)
        if key not in rp:
            rp[key] = tile_tmk(V0.rpow(abs(qq)), L)
        return rp[key]
    def val(F, qq, L):
        v = F.c[0]
        return v if qq == 0 else v * rpow(qq, L)
    def put(H, pre, ii, I0, I1, v, L):
        c = v.c.reshape((KC, L, nc)); r = np.broadcast_to(v.rad, v.shape).reshape((L, nc))
        idx = (ii,) + pre + (I0, I1)
        H.c[(slice(None),) + idx] = c
        H.rad[idx] = r
    for (q, k2), lanes in groups.items():
        L = len(lanes)
        ii = np.array([l[0] for l in lanes]); I0 = np.array([l[1][0] for l in lanes]); I1 = np.array([l[1][1] for l in lanes])
        cs = [l[2].c for l in lanes]
        F2 = BJ.BJet(TMK(np.concatenate([c.c for c in cs], axis=-1),
                         np.concatenate([np.broadcast_to(c.rad, c.shape) for c in cs], axis=-1)), 2)
        LC = _LaneChart(C, L)
        put(h0, (), ii, I0, I1, val(F2, q, L), L)
        for a in range(5):
            d = CH.Chart.der(LC, F2, q, a, k2)
            if d is None:
                continue
            put(h1, (np.full(L, a),), ii, I0, I1, val(d[0], d[1], L), L)
            for b in range(5):
                dd = CH.Chart.der(LC, d[0], d[1], b, k2)
                if dd is None:
                    continue
                put(h2, (np.full(L, b), np.full(L, a)), ii, I0, I1, val(dd[0], dd[1], L), L)
    return h0, h1, h2


def cov2_w(B0, h0, h1, h2):
    """Background0.cov2 with the word as a free index"""
    G, dG = B0.Gam, B0.dGam
    E = TK.einsum
    Dh = h1 - E('dabp,wdcp->wabcp', G, h0) - E('dacp,wbdp->wabcp', G, h0)
    dDh = (h2 - E('sdabp,wdcp->wsabcp', dG, h0) - E('dabp,wsdcp->wsabcp', G, h1)
           - E('sdacp,wbdp->wsabcp', dG, h0) - E('dacp,wsbdp->wsabcp', G, h1))
    DDh = (dDh - E('esap,webcp->wsabcp', G, Dh) - E('esbp,waecp->wsabcp', G, Dh) - E('escp,wabep->wsabcp', G, Dh))
    return Dh, DDh


def tocov_w(T, Fm):
    """cpfp.tocov with the word as a free index (axis 0)"""
    r = len(T.shape) - 2
    letters = 'abcdefgh'[:r]; up = 'ABCDEFGH'[:r]
    cur = T; cs = letters
    for s in range(r):
        ns = cs[:s] + up[s] + cs[s + 1:]
        cur = TK.einsum('w%sp,%s%sp->w%sp' % (cs, up[s], cs[s], ns), cur, Fm)
        cs = ns
    return cur


def word_inputs_q(C, V0, Fm, B0, PL, timing=None, lanes=True, wchunk=64):
    """h, D^h, D^D^h (F~, all covariant) of pi^w for the canonical words (canonical storage; empty word: 0)"""
    Wd = LT.Words(C)
    nc = V0.nc
    h = tzeros((PL.ncan, 5, 5, nc)); Dh = tzeros((PL.ncan, 5, 5, 5, nc)); DDh = tzeros((PL.ncan, 5, 5, 5, 5, nc))
    a0 = time.process_time()
    Ts = []
    for i in PL.can[1:]:
        w = PL.WS.words[i]
        Ts.append(Wd.get('P', w[-1], tuple(w[:-1])))
    a1 = time.process_time()
    pos = np.arange(1, PL.ncan)
    for s0 in range(0, len(Ts), wchunk):
        s1 = min(len(Ts), s0 + wchunk)
        if lanes:
            h0, h1, h2 = dense012_lanes(C, V0, Ts[s0:s1], nc)
        else:
            hs = [cpfp.dense012(C, V0, T) for T in Ts[s0:s1]]
            h0, h1, h2 = (cpl.tstack([x[j] for x in hs], 0) for j in range(3))
        D1, D2 = cov2_w(B0, h0, h1, h2)
        p = pos[s0:s1]
        h[p] = tocov_w(h0, Fm); Dh[p] = tocov_w(D1, Fm); DDh[p] = tocov_w(D2, Fm)
    a2 = time.process_time()
    if timing is not None:
        timing['P'] = a1 - a0; timing['dense'] = a2 - a1
    return h, Dh, DDh


# ------------------------------------------------------------------ the eps-algebra on canonical words
def algebra_q(PL, h, Dh, DDh, B0, nc):
    """cpfp.algebra with every quantity in canonical storage (the same formulas, line by line)"""
    tadd, tr1, raise_ax = cpfp.tadd, cpfp.tr1, cpfp.raise_ax
    eta = tzeros((5, 5, nc))
    for A in range(5):
        eta[A, A] = TMK.const(np.full(nc, ETAP[A]))
    Hq = raise_ax(h, 1)
    Q = conv_seq_q(PL, Hq, eta, 'abp,bcp->acp')
    L = tadd((1, tr1('wbcmp->wmbcp', Dh)), (1, tr1('wcbmp->wmbcp', Dh)), (-1, Dh))
    C = conv_q(PL, Q, L, 'lmp,mbcp->lbcp', True, False, scale=0.5)
    T1 = conv_q(PL, Q, Dh, 'lsp,astp->altp', True, False)
    DQ = conv_q(PL, T1, Q, 'altp,tmp->almp', False, True, scale=-1.0)
    del T1
    DL = tadd((1, tr1('wabcmp->wambcp', DDh)), (1, tr1('wacbmp->wambcp', DDh)), (-1, DDh))
    DC = tadd((1, conv_q(PL, DQ, L, 'almp,mbcp->albcp', False, False)), (1, conv_q(PL, Q, DL, 'lmp,ambcp->albcp', True, False)))
    DC = DC * 0.5
    del DQ, DL
    CC = conv_q(PL, C, C, 'lbsp,snmp->lbnmp', False, False)
    Rup = tadd((1, tr1('wblnmp->wlmbnp', DC)), (-1, tr1('wnlbmp->wlmbnp', DC)),
               (1, tr1('wlbnmp->wlmbnp', CC)), (-1, tr1('wlnbmp->wlmbnp', CC)))
    del CC
    Rup[0] = B0.Rup
    Ric = tr1('wrsrnp->wsnp', Rup)
    gpl = h.copy(); gpl[0] = eta
    Rlow = conv_q(PL, gpl, Rup, 'alp,lmbnp->ambnp', True, True)
    del Rup
    Gam = conv_q(PL, Q, C, 'bcp,abcp->ap', True, False)
    KQ = conv_q(PL, Q, C, 'abp,ramp->brmp', True, False)
    c = tadd((-1, conv_q(PL, Q, DC, 'abp,asbmp->smp', True, False)), (1, conv_q(PL, Gam, C, 'ap,samp->smp', False, False)),
             (1, conv_q(PL, KQ, C, 'brmp,sbrp->smp', False, False)), (-1, conv_q(PL, Ric, Q, 'xmp,xsp->smp', True, True)))
    del DC
    G1 = conv_q(PL, KQ, C, 'brmp,sbnp->rsmnp', False, False)
    T2 = conv_q(PL, Rlow, Q, 'mxnyp,xrp->rmnyp', True, True)
    del Rlow
    G2 = conv_q(PL, T2, Q, 'rmnyp,ysp->rsmnp', True, True)
    del T2
    G = (G1 + G2) * 2.0
    a = -Gam
    B = KQ * -2.0
    return Q, a, B, c, G


def point_vals_q(PL, ops, wchunk=128):
    """cpfp.point_vals from canonical storage: {(z, w): (Pv, av, Bv, QY)} for every nonempty word"""
    P, a, B, c, G = ops
    cf = cpfp.conv_factor
    Pv = cpfp.smask(P, cf('uu')[None]); av = cpfp.smask(a, cf('u')[None]); Bv = cpfp.smask(B, cf('uud')[None])
    cv = cpfp.smask(c, cf('ud')[None]); Gv = cpfp.smask(G, cf('uudd')[None])
    n = PL.WS.n
    Pf, af, Bf = fill(Pv, PL, 2), fill(av, PL, 1), fill(Bv, PL, 3)
    QYs = []
    for w0 in range(0, n, wchunk):
        ids = np.arange(w0, min(n, w0 + wchunk))
        cvf = sgather(cv, PL, ids, 2); Gvf = sgather(Gv, PL, ids, 4)
        QYs.append(cpf.wtein('wCMp,klCM->wklp', cvf, cpf.WTS['Wk']) * 2.0 + cpf.wtein('wCDMNp,klCDMN->wklp', Gvf, cpf.WTS['WG']))
    QY = tcat(QYs)
    out = {}
    for i, w in enumerate(PL.WS.words):
        if not w:
            continue
        out[(w[-1], tuple(w[:-1]))] = (Pf[i], af[i], Bf[i], QY[i])
    return out


def point_words_q(C, V0, Fm, mmax, timing=None, lanes=True):
    PL = Plan(mmax + 1)
    B0 = cpfp.Background0(C, V0, Fm)
    t0 = time.process_time()
    h, Dh, DDh = word_inputs_q(C, V0, Fm, B0, PL, timing, lanes=lanes)
    t1 = time.process_time()
    ops = algebra_q(PL, h, Dh, DDh, B0, V0.nc)
    del h, Dh, DDh
    t2 = time.process_time()
    vals = point_vals_q(PL, ops)
    if timing is not None:
        timing['inputs'] = t1 - t0; timing['algebra'] = t2 - t1; timing['vals'] = time.process_time() - t2
    return vals


def side_F(bg, boxes, side, mmax=2, N=None, want_FD=True, timing=None, centres=False, lanes=True):
    """cpfp.side_F with point_words_q"""
    t0 = time.process_time()
    N = N if N is not None else max(5, mmax + 3)
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, boxes, side, N)
    tj = time.process_time()
    C = CH.Chart(F, Ut, Xt, N, side=side)
    V0 = cpl.P0(C, rho)
    nc = V0.nc
    Fm, cof, g, nX2 = cpl.frame(C, V0)
    R90 = cpf.recovery(C, V0, Fm, cof, nX2, rho)
    tr = time.process_time()
    tw = {}
    vals = point_words_q(C, V0, Fm, mmax, tw, lanes=lanes)
    t2 = time.process_time()
    out = {}
    for m in range(mmax + 1):
        res = cpf.family_bounds(vals, R90, m, nc, want_FD=want_FD, centres_only=centres)
        for k, v in res.items():
            out[('F_%d_%s' % (m, k)) if k != 'D' else 'FD_%d' % m] = v
    if timing is not None:
        for k, v in dict(jets=tj - t0, rec=tr - tj, words=t2 - tr, gram=time.process_time() - t2).items():
            timing[k] = timing.get(k, 0.0) + v
        for k, v in tw.items():
            timing['w_' + k] = timing.get('w_' + k, 0.0) + v
    return out


def cell_F(bg, boxes, mmax=2, N=None, batch=8, want_FD=True, timing=None, centres=False, lanes=True):
    """cpfp.cell_F with the fast route: a dict name -> (n,) upper ends (centre values with centres)"""
    boxes = np.asarray(boxes, float)
    n = len(boxes)
    sideA = boxes[:, 2, 1] <= 0
    sideB = boxes[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    res = {}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        for b0 in range(0, len(sel), batch):
            ids = sel[b0:b0 + batch]
            o = side_F(bg, boxes[ids], side, mmax, N, want_FD, timing, centres, lanes)
            for k, v in o.items():
                if k not in res:
                    res[k] = np.full(n, np.nan)
                res[k][ids] = v
    return res
