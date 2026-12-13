"""WP-CPF, the point route: the compact operator (P, a, B, c, G) of every complex word K = (Z_1..Z_k) at phase 0, as
the top coefficient of the operator L^[g + sum_B eps^B pi^B] (eps_i^2 = 0, B the nonempty sub-words of K in their order,
pi^B = L_(Z_b1) .. L_(Z_b(l-1)) pi^(Z_bl)), written against the fixed background connection D^.

Why this is p_K (proved in the report, sec. 3.2): L^ = box + 2 Rcal is natural in g, so [L_Z, L^[g]] = L^'[g](L_Z g)
(the derivative along the flow of Z), and the same holds for every natural multilinear operator built from g and
tensors; by induction p_K = ad_(Z_1) .. ad_(Z_k) L^ = sum over the set partitions {B_1..B_j} of the positions of
L^^(j)[g](pi^(B_1), .., pi^(B_j)), which is exactly the eps_1 .. eps_k coefficient of L^[g + sum_B eps^B pi^B].  For an
eps-polynomial X the coefficient of eps^S equals the top coefficient of X for the sub-word K|S, so every quantity is
carried as its top coefficient per word and products are sums over the 2^k splits of the positions.

With g_e = g + h, C = Gamma[g_e] - Gamma^ = 1/2 g_e^-1 (D^h + D^h - D^h) exactly, D^e = D^ - C on covectors, and
  P = g_e^-1 =: Q,  a^a = -Q^bc C^a_bc,  B^ar_m = -2 Q^ab C^r_bm,
  c^s_m = -Q^ab D^_a C^s_bm + (Q^bc C^a_bc) C^s_am + Q^ab C^r_am C^s_br - Ric_e(sig, m) Q^(sig s),
  G^rs_mn = 2 Q^ab C^r_am C^s_bn + 2 R_e(m mu n nu) Q^(mu r) Q^(nu s),
  R_e^l_(m b n) = R^^l_(m b n) + D^_b C^l_(n m) - D^_n C^l_(b m) + C^l_(b s) C^s_(n m) - C^l_(n s) C^s_(b m),
  R_e(a m b n) = g_e(a l) R_e^l_(m b n),  Ric_e(s n) = R_e^r_(s r n),  D^Q = -Q (D^h) Q.
Everything is computed at phase 0 in the stored real frame F~ of cpl.frame (metric diag(-1, 1, 1, -1, -1)), from the
phase-0 values of pi^B, e_r pi^B, e_s e_r pi^B (che's own derivatives) and of Gamma^, e_s Gamma^ and R^, in TMK arithmetic;
the result is converted to the pre-signed frame values of cpf.compact_vals, so cpf.family_bounds applies unchanged."""
import sys, os, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, 'eng'), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import tmk as TK, che as CH, cpl, cpf
import letters as LT
from tmk import TMK

PF = cpl.PF
ETAP = np.array([-1.0, 1.0, 1.0, -1.0, -1.0])        # g(F~_A, F~_A) of the stored frame: eta_A (-1)^PF(A)


# ------------------------------------------------------------------ exact sign multiplications and sums
def smask(T, s):
    """T times an exact array of +-1 / 0 broadcast from the left over T's index axes (the cell axis last): exact"""
    s = np.asarray(s, float)
    s = s.reshape(s.shape + (1,) * (len(T.shape) - s.ndim))
    return TMK(T.c * s[None], T.rad * np.abs(s))


def raise_ax(T, ax):
    """raise (or lower) the index on axis ax with eta' (+-1, diagonal): exact"""
    sh = [1] * len(T.shape); sh[ax] = 5
    s = ETAP.reshape(sh)
    return TMK(T.c * s[None], T.rad * np.abs(s))


def tadd(*terms):
    """sum of (float sign, TMK) of one shape"""
    out = None
    for s, T in terms:
        if T is None:
            continue
        x = T if s == 1 else (-T if s == -1 else T * float(s))
        out = x if out is None else out + x
    return out


def tr1(spec, T):
    """a one-operand einsum (transpose or trace)"""
    return TK.einsum(spec, T)


def gather(T, idx):
    return TMK(T.c[:, idx], T.rad[idx])


# ------------------------------------------------------------------ words and their splits
class WordSet:
    def __init__(self, kmax):
        self.kmax = kmax
        self.words = [()] + [w for k in range(1, kmax + 1) for w in itertools.product(range(5), repeat=k)]
        self.idx = {w: i for i, w in enumerate(self.words)}
        self.bylen = {k: np.array([i for i, w in enumerate(self.words) if len(w) == k], int) for k in range(kmax + 1)}
        self.split = {}
        for k in range(1, kmax + 1):
            ws = [self.words[i] for i in self.bylen[k]]
            S = np.zeros((len(ws), 2 ** k), int); Cm = np.zeros_like(S)
            for i, w in enumerate(ws):
                for mask in range(2 ** k):
                    a = tuple(w[j] for j in range(k) if (mask >> j) & 1)
                    b = tuple(w[j] for j in range(k) if not (mask >> j) & 1)
                    S[i, mask] = self.idx[a]; Cm[i, mask] = self.idx[b]
            self.split[k] = (S, Cm)

    @property
    def n(self):
        return len(self.words)


CHUNK_ELEMS = 6.0e6        # TMK coefficient elements of one batched product (memory bound, with the radius stack)


def conv(WS, X, Y, spec, x0=True, y0=True, out=None, scale=None):
    """top coefficients of the eps-product X Y for every word: Z(w) = sum over splits S of X(w|S) Y(w|S^c), for
    words of length 1..kmax in order (X, Y may be read at shorter words only, or at w itself with the other factor at
    the empty word); x0/y0 False when X(empty)/Y(empty) is identically zero (those splits are skipped).  spec is the
    per-word einsum ('...p' with the cell axis p last); returns a TMK over all words (empty word: X(0) Y(0) if both
    are nonzero there, else 0)"""
    ins, o = spec.split('->'); a, b = ins.split(',')
    sp = 'w%s,w%s->w%s' % (a, b, o)
    Z = None
    for k in range(1, WS.kmax + 1):
        S, Cm = WS.split[k]
        masks = [m for m in range(2 ** k) if (x0 or m != 0) and (y0 or m != 2 ** k - 1)]
        nm = len(masks)
        Sx = S[:, masks]; Cy = Cm[:, masks]
        nw = S.shape[0]
        if nm == 0:
            Zk = cpl.tzeros((nw,) + tuple(X.shape[-1] if ch == 'p' else 5 for ch in o))
            if Z is None:
                Z = cpl.tzeros((WS.n,) + Zk.shape[1:])
            Z[WS.bylen[k]] = Zk
            continue
        # chunk over words
        big = 5 ** (max(len(a), len(b), len(o)) - 1)            # the largest per-word block of the inputs and output
        per = max(1, int(CHUNK_ELEMS // max(1, nm * big * X.c.shape[0] * X.shape[-1] * 3)))
        parts = []
        for w0 in range(0, nw, per):
            w1 = min(nw, w0 + per)
            ia = Sx[w0:w1].ravel(); ib = Cy[w0:w1].ravel()
            Pz = TK.einsum(sp, gather(X, ia), gather(Y, ib))
            Pz = Pz.reshape((w1 - w0, nm) + Pz.shape[1:])
            parts.append(cpl.tsum(Pz, 1))
        Zk = parts[0] if len(parts) == 1 else TMK(np.concatenate([p.c for p in parts], axis=1),
                                                   np.concatenate([p.rad for p in parts], axis=0))
        if Z is None:
            Z = cpl.tzeros((WS.n,) + Zk.shape[1:])
            if x0 and y0:
                Z[0] = TK.einsum(spec, X[0], Y[0])
        Z[WS.bylen[k]] = Zk
    if scale is not None:
        Z = Z * float(scale)
    return Z


def conv_seq(WS, X, Y, spec, x0, y0, base):
    """as conv, but for a quantity defined by Z = base(empty) - X Z (Y is Z itself, read at shorter words only): Z(w) =
    - sum over splits with X's part nonempty of X(w|S) Z(w|S^c), computed length by length"""
    ins, o = spec.split('->'); a, b = ins.split(',')
    sp = 'w%s,w%s->w%s' % (a, b, o)
    Z = cpl.tzeros((WS.n,) + base.shape)
    Z[0] = base
    for k in range(1, WS.kmax + 1):
        S, Cm = WS.split[k]
        masks = [m for m in range(1, 2 ** k)]
        Sx = S[:, masks]; Cy = Cm[:, masks]
        Pz = TK.einsum(sp, gather(X, Sx.ravel()), gather(Z, Cy.ravel()))
        Pz = Pz.reshape((S.shape[0], len(masks)) + Pz.shape[1:])
        Z[WS.bylen[k]] = -cpl.tsum(Pz, 1)
    return Z


# ------------------------------------------------------------------ phase-0 data from che
def val(V0, F, q):
    v = F.c[0]
    return v if q == 0 else v * V0.rpow(abs(q))


def dense012(C, V0, T):
    """phase-0 values of a che tensor T, of e_r T [r, I] and of e_s e_r T [s, r, I] (che's derivatives, so the chart's
    own basis e_0..e_4), as TMK arrays"""
    r = len(T.sl); nc = V0.nc
    h0 = cpl.tzeros((5,) * r + (nc,)); h1 = cpl.tzeros((5,) * (r + 1) + (nc,)); h2 = cpl.tzeros((5,) * (r + 2) + (nc,))
    k2 = T.k[1]
    for I, F in T.c.items():
        assert F.N >= 2, ('order', F.N)
        q = T.q(I)
        F2 = F.trunc(2) if F.N > 2 else F
        h0[I] = val(V0, F2, q)
        for a in range(5):
            d = C.der(F2, q, a, k2)
            if d is None:
                continue
            h1[(a,) + I] = val(V0, d[0], d[1])
            for b in range(5):
                dd = C.der(d[0], d[1], b, k2)
                if dd is None:
                    continue
                h2[(b, a) + I] = val(V0, dd[0], dd[1])
    return h0, h1, h2


class Background0:
    """the background at phase 0 in the stored frame F~: Gamma, e Gamma (chart), the frame, R^ (F~, up index by eta')"""

    def __init__(self, C, V0, Fm):
        self.C, self.V0, self.Fm = C, V0, Fm
        Gam = C.christoffel()
        g0, g1, _ = dense012_1(C, V0, Gam)
        self.Gam = g0                                       # [l, a, b]
        self.dGam = g1                                      # [s, l, a, b]
        Rl = V0.dense(C.riemann())                          # R_(a b c d) = g_ae R^e_(bcd), chart
        self.Rlow = tocov(Rl, Fm)
        self.Rup = raise_ax(self.Rlow, 0)                   # R^^l_(m b n) in F~ (dual basis)

    def cov2(self, h0, h1, h2):
        """D^h [a, b, c] = D^_a h_bc and D^D^h [s, a, b, c] in the chart basis, from the phase-0 jets of h"""
        G, dG = self.Gam, self.dGam
        E = TK.einsum
        Dh = h1 - E('dabp,dcp->abcp', G, h0) - E('dacp,bdp->abcp', G, h0)
        dDh = (h2 - E('sdabp,dcp->sabcp', dG, h0) - E('dabp,sdcp->sabcp', G, h1)
               - E('sdacp,bdp->sabcp', dG, h0) - E('dacp,sbdp->sabcp', G, h1))
        DDh = (dDh - E('esap,ebcp->sabcp', G, Dh) - E('esbp,aecp->sabcp', G, Dh) - E('escp,abep->sabcp', G, Dh))
        return Dh, DDh


def dense012_1(C, V0, T):
    """values and first derivatives of a che tensor whose order may be 1"""
    r = len(T.sl); nc = V0.nc
    h0 = cpl.tzeros((5,) * r + (nc,)); h1 = cpl.tzeros((5,) * (r + 1) + (nc,))
    k2 = T.k[1]
    for I, F in T.c.items():
        q = T.q(I)
        F1 = F.trunc(1) if F.N > 1 else F
        h0[I] = val(V0, F1, q)
        for a in range(5):
            d = C.der(F1, q, a, k2)
            if d is not None:
                h1[(a,) + I] = val(V0, d[0], d[1])
    return h0, h1, None


def tocov(T, Fm):
    """all slots covariant: T(F~_A, F~_B, ..) from chart components"""
    r = len(T.shape) - 1
    letters = 'abcdefgh'[:r]; up = 'ABCDEFGH'[:r]
    cur = T; cs = letters
    for s in range(r):
        ns = cs[:s] + up[s] + cs[s + 1:]
        cur = TK.einsum('%sp,%s%sp->%sp' % (cs, up[s], cs[s], ns), cur, Fm)
        cs = ns
    return cur


# ------------------------------------------------------------------ the eps-algebra
def word_inputs(C, V0, Fm, B0, WS, timing=None):
    """h, D^h, D^D^h (F~, all covariant) of pi^w for every word (empty word: 0)"""
    Wd = LT.Words(C)
    nc = V0.nc
    h = cpl.tzeros((WS.n, 5, 5, nc)); Dh = cpl.tzeros((WS.n, 5, 5, 5, nc)); DDh = cpl.tzeros((WS.n, 5, 5, 5, 5, nc))
    t0 = time.process_time(); tP = tD = 0.0
    for i, w in enumerate(WS.words):
        if not w:
            continue
        a = time.process_time()
        T = Wd.get('P', w[-1], w[:-1])
        b = time.process_time()
        h0, h1, h2 = dense012(C, V0, T)
        D1, D2 = B0.cov2(h0, h1, h2)
        h[i] = tocov(h0, Fm); Dh[i] = tocov(D1, Fm); DDh[i] = tocov(D2, Fm)
        c = time.process_time(); tP += b - a; tD += c - b
    if timing is not None:
        timing['P'] = tP; timing['dense'] = tD
    return h, Dh, DDh


def algebra(WS, h, Dh, DDh, B0, nc):
    """compact operators (P, a, B, c, G) in F~ (contravariant slots in the dual basis) for every word"""
    eta = cpl.tzeros((5, 5, nc))
    for A in range(5):
        eta[A, A] = TMK.const(np.full(nc, ETAP[A]))
    # Q = (eta' + h)^-1 = eta' - (eta' h) Q
    Hq = raise_ax(h, 1)                                       # eta'^AA h_AB : axis 1 is A (axis 0 the word)
    Q = conv_seq(WS, Hq, None, 'abp,bcp->acp', False, True, eta)
    L = tadd((1, tr1('wbcmp->wmbcp', Dh)), (1, tr1('wcbmp->wmbcp', Dh)), (-1, Dh))           # L_(m b c)
    C = conv(WS, Q, L, 'lmp,mbcp->lbcp', True, False, scale=0.5)                               # C^l_(b c)
    T1 = conv(WS, Q, Dh, 'lsp,astp->altp', True, False)                                         # Q^ls D_a h_st
    DQ = conv(WS, T1, Q, 'altp,tmp->almp', False, True, scale=-1.0)                            # D_a Q^lm
    del T1
    DL = tadd((1, tr1('wabcmp->wambcp', DDh)), (1, tr1('wacbmp->wambcp', DDh)), (-1, DDh))      # D_a L_(m b c)
    DC = tadd((1, conv(WS, DQ, L, 'almp,mbcp->albcp', False, False)), (1, conv(WS, Q, DL, 'lmp,ambcp->albcp', True, False)))
    DC = DC * 0.5                                                                               # D_a C^l_(b c)
    del DQ, DL
    CC = conv(WS, C, C, 'lbsp,snmp->lbnmp', False, False)                                     # C^l_(b s) C^s_(n m)
    Rup = tadd((1, tr1('wblnmp->wlmbnp', DC)), (-1, tr1('wnlbmp->wlmbnp', DC)),
               (1, tr1('wlbnmp->wlmbnp', CC)), (-1, tr1('wlnbmp->wlmbnp', CC)))                 # R^l_(m b n), eps part
    del CC
    Rup[0] = B0.Rup
    Ric = tr1('wrsrnp->wsnp', Rup)
    gpl = h.copy(); gpl[0] = eta
    Rlow = conv(WS, gpl, Rup, 'alp,lmbnp->ambnp', True, True)
    del Rup
    Gam = conv(WS, Q, C, 'bcp,abcp->ap', True, False)
    KQ = conv(WS, Q, C, 'abp,ramp->brmp', True, False)                                        # Q^ab C^r_am
    c = tadd((-1, conv(WS, Q, DC, 'abp,asbmp->smp', True, False)), (1, conv(WS, Gam, C, 'ap,samp->smp', False, False)),
             (1, conv(WS, KQ, C, 'brmp,sbrp->smp', False, False)), (-1, conv(WS, Ric, Q, 'xmp,xsp->smp', True, True)))
    del DC
    G1 = conv(WS, KQ, C, 'brmp,sbnp->rsmnp', False, False)
    T2 = conv(WS, Rlow, Q, 'mxnyp,xrp->rmnyp', True, True)
    del Rlow
    G2 = conv(WS, T2, Q, 'rmnyp,ysp->rsmnp', True, True)
    del T2
    G = (G1 + G2) * 2.0
    a = -Gam
    B = KQ * -2.0                                                                               # B^(a r)_m
    return Q, a, B, c, G


_CONV = {}


def conv_factor(sl):
    """per component of a tensor with slot pattern sl in F~ (contravariant slots in the dual basis): the factor to the
    pre-signed frame value of cpf.fvals (contravariant slots on cpl.frame's coframe = (-1)^PF times the dual basis,
    then the sign of i^(sum PF))"""
    if sl not in _CONV:
        r = len(sl)
        f = np.zeros((5,) * r)
        for J in itertools.product(range(5), repeat=r):
            e = sum(PF[j] for j in J)
            s = -1.0 if (e % 4) in (2, 3) else 1.0
            for t, j in zip(sl, J):
                if t == 'u' and PF[j]:
                    s = -s
            f[J] = s
        _CONV[sl] = f
    return _CONV[sl]


def point_vals(WS, ops):
    """{(z, w): (Pv, av, Bv, QY)} in cpf.compact_vals' convention for every nonempty word (letters w + (z,))"""
    P, a, B, c, G = ops
    Pv = smask(P, conv_factor('uu')[None]); av = smask(a, conv_factor('u')[None]); Bv = smask(B, conv_factor('uud')[None])
    cv = smask(c, conv_factor('ud')[None]); Gv = smask(G, conv_factor('uudd')[None])
    QY = cpf.wtein('wCMp,klCM->wklp', cv, cpf.WTS['Wk']) * 2.0 + cpf.wtein('wCDMNp,klCDMN->wklp', Gv, cpf.WTS['WG'])
    out = {}
    for i, w in enumerate(WS.words):
        if not w:
            continue
        out[(w[-1], tuple(w[:-1]))] = (Pv[i], av[i], Bv[i], QY[i])
    return out


def point_words(C, V0, Fm, mmax, timing=None):
    WS = WordSet(mmax + 1)
    B0 = Background0(C, V0, Fm)
    t0 = time.process_time()
    h, Dh, DDh = word_inputs(C, V0, Fm, B0, WS, timing)
    t1 = time.process_time()
    ops = algebra(WS, h, Dh, DDh, B0, V0.nc)
    vals = point_vals(WS, ops)
    if timing is not None:
        timing['inputs'] = t1 - t0; timing['algebra'] = time.process_time() - t1
    return vals


def side_F(bg, boxes, side, mmax=2, N=None, want_FD=True, timing=None, centres=False, Fpre=None):
    t0 = time.process_time()
    N = N if N is not None else max(5, mmax + 3)
    if Fpre is None:
        F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, boxes, side, N)
    else:
        F, Ut, Vt, Xt, rho = Fpre
    tj = time.process_time()
    C = CH.Chart(F, Ut, Xt, N, side=side)
    V0 = cpl.P0(C, rho)
    nc = V0.nc
    Fm, cof, g, nX2 = cpl.frame(C, V0)
    R90 = cpf.recovery(C, V0, Fm, cof, nX2, rho)
    tr = time.process_time()
    tw = {}
    vals = point_words(C, V0, Fm, mmax, tw)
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


def cell_F(bg, boxes, mmax=2, N=None, batch=8, want_FD=True, timing=None, centres=False):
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
            o = side_F(bg, boxes[ids], side, mmax, N, want_FD, timing, centres)
            for k, v in o.items():
                if k not in res:
                    res[k] = np.full(n, np.nan)
                res[k][ids] = v
    return res
