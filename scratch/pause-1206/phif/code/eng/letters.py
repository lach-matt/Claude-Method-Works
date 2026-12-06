"""RIG-LIE: per-cell upper bounds of the letters Lambda_1..3, Lambda^R_0..3 and H'_0..2 (N = 4: jets of order 5) with the
chart engine (che.py), in TMK (order TK.K) or Ball arithmetic, from cells3's enclosures of the background's jets.

Words: the complex single-mode words in {T, Z++, Z+-, Z-+, Z--} are computed once per orbit of the reflections
(che.canon); a real word in Gamma = {T, K12, K34, K13, K14, K23, K24} is bounded by the triangle inequality over its
complex expansion, sum |coef| |Cartan factors| |complex word| (valid at every point of the S^3 fibre: every phase).
K12, K34 act on a single-mode tensor of mode m by i m1, i m2 (they are Killing, pi^K12 = pi^K34 = 0).
Letters per cell (upper bounds over the cell, and over the fibre):
    Lambda_k   = max over |B| <= k-1, Z in {T, K13, K14, K23, K24}, of |L^B pi^Z|, |L^B G'[pi^Z]|, |L^B D G'[pi^Z]|, |D L^B G'[pi^Z]|
    Lambda^R_k = max over |B| = k of |L^B R^|
    H'_m       = max over words K of length m+1 of |(L^(K_1..K_m) pi^(K_(m+1)))^{##}(E^1, E^1)|"""
import sys, os, time, itertools, numpy as np
import cells as CL, cells3 as C3, che as CH, tmk as TK, ball as BL
from ball import Ball, U, ETA

KINDS = ('P', 'G1', 'G2', 'G3')


def to_ball_jets(F):
    return {k: CH.BJet(v.c.to_ball(), v.N) for k, v in F.items()}


def upper_of(v):
    return v.upper() if hasattr(v, 'upper') else np.asarray(v)


class Words:
    """tensors of canonical complex words on one chart side, built on demand"""

    def __init__(self, C):
        self.C = C
        self.Zf = [C.T] + [C.field_Z(*CH.SGN[k]) for k in range(4)]
        self.dZ = [C.dvec(Y) for Y in self.Zf]
        self.t = {}

    def get(self, kind, z, w):
        key = (kind, z, w)
        if key in self.t:
            return self.t[key]
        C = self.C
        if kind == 'R':
            T_ = C.riemann_up() if not w else C.lie(self.Zf[w[0]], self.get('R', z, w[1:]), self.dZ[w[0]])
        elif kind == 'P':
            T_ = C.lie(self.Zf[z], C.g, self.dZ[z]) if not w else C.lie(self.Zf[w[0]], self.get('P', z, w[1:]), self.dZ[w[0]])
        elif kind == 'H':
            T_ = C.raise2(self.get('P', z, ())) if not w else C.lie(self.Zf[w[0]], self.get('H', z, w[1:]), self.dZ[w[0]])
        elif kind == 'G1':
            T_ = C.gprime(self.get('P', z, ())) if not w else C.lie(self.Zf[w[0]], self.get('G1', z, w[1:]), self.dZ[w[0]])
        elif kind == 'G2':
            T_ = C.cov(self.get('G1', z, ())) if not w else C.lie(self.Zf[w[0]], self.get('G2', z, w[1:]), self.dZ[w[0]])
        elif kind == 'G3':
            T_ = self.get('G2', z, ()) if not w else C.cov(self.get('G1', z, w))
        self.t[key] = T_
        return T_

    def drop(self, kinds):
        for k in list(self.t):
            if k[0] in kinds:
                del self.t[k]


def needed(maxlen, zs):
    out = {}
    for m in range(maxlen + 1):
        reps = set()
        for z in zs:
            for w in itertools.product(range(5), repeat=m):
                reps.add(CH.canon(z, w))
        out[m] = sorted(reps)
    return out


def side_values(C, swap, timing, words='full'):
    """{(kind, zc, wc): upper bound array} for every canonical word needed (chart-side canonical labels).
    words='full': all words of the letters; 'cheap': the words of Lambda_1, Lambda^R_0 and H'_0 only (|B| = 0)"""
    MR, MH, MB = (4, 3, 3) if words == 'full' else (1, 1, 1)
    W = Words(C)
    vals = {}
    t0 = time.time()
    def nval(kind, z, w):
        T_ = W.get(kind, z, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            if Fv is None:
                return np.zeros(C.Xval.shape)
            xu = np.maximum(upper_of(C.Xval), 0.0)
            return Fv.c[0].absup() * np.sqrt(xu) ** abs(q) * (1 + (2 * abs(q) + 8) * U) + ETA
        S = C.norm2(T_)
        if S is None:
            return np.zeros(C.Xval.shape)
        return np.sqrt(np.maximum(S.c[0].upper(), 0.0)) * (1 + 4 * U) + ETA
    reps = needed(3, range(5))
    # curvature words first (Lambda^R_0..3), then H' (m <= 2), then the Gamma' family and pi (|B| <= 2)
    for m in range(MR):
        for (z, w) in sorted(set(CH.canon(0, w) for w in itertools.product(range(5), repeat=m))):
            vals[('R', z, w)] = nval('R', z, w)
    W.drop(('R',)); timing['R'] = time.time() - t0; t0 = time.time()
    for m in range(MH):
        for (z, w) in reps[m]:
            vals[('H', z, w)] = nval('H', z, w)
    W.drop(('H',)); timing['H'] = time.time() - t0; t0 = time.time()
    for m in range(MB):
        for (z, w) in reps[m]:
            vals[('P', z, w)] = nval('P', z, w)
    timing['P'] = time.time() - t0; t0 = time.time()
    for m in range(MB):
        for (z, w) in reps[m]:
            vals[('G1', z, w)] = nval('G1', z, w)
            if w:
                vals[('G3', z, w)] = nval('G3', z, w)
                # G3 of this word is no longer needed as a tensor
                W.t.pop(('G3', z, w), None)
    timing['G13'] = time.time() - t0; t0 = time.time()
    W.drop(('G1', 'G3', 'P', 'H'))
    for m in range(MB):
        for (z, w) in reps[m]:
            vals[('G2', z, w)] = nval('G2', z, w)
            if not w:
                vals[('G3', z, w)] = vals[('G2', z, w)]
    timing['G2'] = time.time() - t0
    return vals


def real_bounds(valf, nc, words='full'):
    """letters per cell from the complex-word values valf(kind, z, w) (original labels); words='cheap': Lambda_1,
    Lambda^R_0 and H'_0 only (the others returned as +inf)"""
    out = {}
    lev = {}
    MB = 3 if words == 'full' else 1
    for kind in KINDS:
        for m in range(MB):
            best = np.zeros(nc)
            for word in itertools.product(CH.RL, repeat=m):
                for zr in CH.ZR:
                    acc = np.zeros(nc)
                    for (c, z, w) in CH.expand_abs(word, zr):
                        acc = acc + c * valf(kind, z, w)
                    best = np.maximum(best, acc)
            lev[(kind, m)] = best * (1 + 1e-12)
    L1 = np.maximum.reduce([lev[(k, 0)] for k in KINDS])
    if MB == 1:
        L2 = L3 = np.full(nc, np.inf)
    else:
        L2 = np.maximum(L1, np.maximum.reduce([lev[(k, 1)] for k in KINDS]))
        L3 = np.maximum(L2, np.maximum.reduce([lev[(k, 2)] for k in KINDS]))
    out['L'] = [L1, L2, L3]
    out['lev'] = lev
    LR = []
    for m in range(4 if MB == 3 else 1):
        best = np.zeros(nc)
        for word in itertools.product(CH.RL, repeat=m):
            acc = np.zeros(nc)
            for (c, z, w) in CH.expand_abs(word, 'T'):
                acc = acc + c * valf('R', z, w)
            best = np.maximum(best, acc)
        LR.append(best * (1 + 1e-12))
    LR += [np.full(nc, np.inf)] * (4 - len(LR))
    out['LR'] = LR
    H = []
    for m in range(MB):
        best = np.zeros(nc)
        for word in itertools.product(CH.RL, repeat=m):
            for zr in CH.ZR:
                acc = np.zeros(nc)
                for (c, z, w) in CH.expand_abs(word, zr):
                    acc = acc + c * valf('H', z, w)
                best = np.maximum(best, acc)
        H.append(best * (1 + 1e-12))
    H += [np.full(nc, np.inf)] * (3 - len(H))
    out['H'] = H
    return out


def cell_letters(bg, cells, N=5, mode='tmk', Fpre=None, words='full'):
    """cells (nc, 3, 2) in (t, sigma, x), each inside x <= 0 or x >= 0.  Returns (letters dict, timing)"""
    nc = len(cells)
    timing = {}
    t0 = time.time()
    if Fpre is None:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    else:
        F, (Ut, Vt, Xt) = Fpre
    timing['jets'] = time.time() - t0
    if mode == 'ball':
        F = to_ball_jets(F); Ut = Ut.to_ball(); Xt = Xt.to_ball()
    sideA = cells[:, 2, 1] <= 0
    sideB = cells[:, 2, 0] >= 0
    assert np.all(sideA | sideB), 'a cell straddles x = 0'
    full = {}
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0:
            continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], N, side=side)
        tm = {}
        vals = side_values(C, side == 'B', tm, words)
        timing['side' + side] = tm
        swap = side == 'B'
        def valf(kind, z, w, vals=vals, swap=swap):
            zc, wc = CH.canon(z, w, swap=swap)
            return vals[(kind, zc, wc)]
        res = real_bounds(valf, len(sel), words)
        full[side] = (sel, res)
    out = {'L': [np.zeros(nc) for _ in range(3)], 'LR': [np.zeros(nc) for _ in range(4)], 'H': [np.zeros(nc) for _ in range(3)],
           'lev': {}}
    for side, (sel, res) in full.items():
        for key in ('L', 'LR', 'H'):
            for i in range(len(out[key])):
                out[key][i][sel] = res[key][i]
        for kk, v in res['lev'].items():
            out['lev'].setdefault(kk, np.zeros(nc))[sel] = v
    timing['total'] = time.time() - t0
    return out, timing


if __name__ == '__main__':
    # quick timing: python3 letters.py SEED K MODE NC  (NC random level-0-sized cells of D_A's box)
    seed, Kk, mode, ncell = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    TK.set_order(Kk)
    bg = CL.Background(seed)
    rng = np.random.default_rng(5)
    h = np.array([2.0 ** -4, 2.0 ** -3, 2.0 ** -3])
    lo = np.column_stack([CL.snap(rng.uniform(-1, 0.8, ncell)), CL.snap(rng.uniform(-1, 0.75, ncell)), CL.snap(rng.integers(0, 8, ncell) * 0.25 - 1)])
    cells = np.stack([lo, lo + 2 * h], axis=2)
    T0 = time.time()
    out, tm = cell_letters(bg, cells, 5, mode)
    print('timing', tm)
    for i in range(min(ncell, 6)):
        print(cells[i].tolist(), 'L', [round(float(a[i]), 4) for a in out['L']], 'LR', [round(float(a[i]), 3) for a in out['LR']], 'H', [round(float(a[i]), 4) for a in out['H']])
