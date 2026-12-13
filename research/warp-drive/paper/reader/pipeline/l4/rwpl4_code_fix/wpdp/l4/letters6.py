"""WP-L4: the letters of def:tl5-hfg-graded (87:5204) with words of order six, so that Lambda_4 and Lambda^R_4 are formed
beside Lambda_1..3, Lambda^R_0..3 and H'_0..2 (letters.py, RIG-LIE, md5 acf54306, unchanged and still imported).

    Lambda_4   = max(Lambda_3, max over |B| = 3, Z in {T, K13, K14, K23, K24} of |L^B pi^Z|, |L^B G'[pi^Z]|,
                     |L^B D G'[pi^Z]|, |D L^B G'[pi^Z]|)
    Lambda^R_4 = max over |B| = 4 of |L^B R^|

Words of length three on pi^Z = L_Z g-hat (one derivative of g-hat) and its Gamma' family carry 1 + 3 + (0, 1, 2, 2)
derivatives of g-hat (P, G1, G2, G3), and L^B R^ with |B| = 4 carries 2 + 4: at most six, so the background's jets must be
of order N = 6.  At N = 6 the words of G2, G3 and R^ end as order-0 jets and those of P and G1 keep orders 2 and 1; in
every case the order-0 coefficient of the word's jet is its value enclosure over the cell, and that is what is normed.

The words are built exactly as letters.py builds them (che.Chart.lie / cov / gprime / riemann_up / raise2, the same
calls in the same order on the same tensors), so each tensor and each norm is the same number letters.py would give for
the same jets; what differs is the ORDER in which the tree of words is walked.  letters.py keeps every word of a kind in
a cache until the kind is done; here the tree of the needed words (every suffix of a target word: (z, w) needs (z, w[1:])
since L^(w0 w1 ...) X = L_(Z_w0) L^(w1 ...) X) is walked depth first and a tensor is dropped as soon as its subtree is
done, so at most one tensor per depth is alive (plus its cached component derivatives).  That is what keeps the memory
of order-six words near that of order five.

Real words: as letters.py, by the triangle inequality over the complex expansion (che.expand_abs), valid at every point
of the S^3 fibre.  For |B| <= 2 (and H') the sums are letters.py's own loops, so the old letters come out bitwise equal.
For the new levels (|B| = 3 on the Gamma' family, |B| = 4 on R^) there are 1,715 and 2,401 real words with up to 256
complex terms each, and the sums are formed as one product of a nonnegative coefficient matrix with the nonnegative word
values: every term is >= 0, so whatever order BLAS adds them in, the relative error of a row is at most
gamma_n = n u / (1 - n u) with n the number of columns (< 700), below 1e-12; the factor (1 + 4e-12) applied to the
maximum covers it (letters.py uses 1 + 1e-12 for its loops of at most 256 terms)."""
import sys, os, time, itertools, numpy as np
import cells as CL, cells3 as C3, che as CH, tmk as TK, ball as BL
from ball import Ball, U, ETA
import letters as LT

KINDS = LT.KINDS                    # ('P', 'G1', 'G2', 'G3')
SAFE4 = 1 + 4e-12                   # see the docstring (matrix sums of the new levels)


def plan(words):
    """maximum word lengths per kind: (R, H, P/G) -- R words up to length MR-1 etc.
    'full'  : letters.py's letters (R |w| <= 3, H' |w| <= 2, P/G1/G2/G3 |w| <= 2)
    'full6' : the same plus Lambda_4 (|w| = 3 on P/G1/G2/G3) and Lambda^R_4 (R |w| = 4)
    'only4' : only the words of the two new letters' real-word sums (targets_only4: the complex words of full length and the
              shorter ones K12 and K34 reduce to; other prefixes are built but not normed)"""
    if words == 'full':
        return dict(R=range(0, 4), H=range(0, 3), B=range(0, 3))
    if words == 'full6':
        return dict(R=range(0, 5), H=range(0, 3), B=range(0, 4))
    if words == 'only4':
        return dict(R=range(4, 5), H=range(0, 0), B=range(3, 4))
    raise ValueError(words)


def targets_R(ms):
    out = set()
    for m in ms:
        out |= set(CH.canon(0, w) for w in itertools.product(range(5), repeat=m))
    return out


def targets_Z(ms):
    out = set()
    for m in ms:
        for z in range(5):
            for w in itertools.product(range(5), repeat=m):
                out.add(CH.canon(z, w))
    return out


def targets_only4(swap):
    """the complex words 'only4' must norm on a chart side (swap: side B): every column of the real-word matrices of the
    two new levels.  A real word of length 3 (length 4 on R^) expands into complex words of length 3 AND shorter ones,
    since K12 and K34 act on a word of definite charge by multiplying it (che.expand_abs), so the words of full length
    alone (targets_Z(range(3, 4)), targets_R(range(4, 5))) are not enough."""
    tR = set(real_matrix(4, ['T'], swap, None)[1]) | targets_R(range(4, 5))
    tB = set(real_matrix(3, CH.ZR, swap, None)[1]) | targets_Z(range(3, 4))
    return tR, tB


def tree(targets):
    """roots (z, ()) and children lists of the tree of every suffix of the target words"""
    need = set()
    for (z, w) in targets:
        for i in range(len(w) + 1):
            need.add((z, w[i:]))
    kids = {}
    for (z, w) in need:
        if w:
            kids.setdefault((z, w[1:]), []).append((z, w))
    for k in kids:
        kids[k].sort()
    roots = sorted(n for n in need if not n[1])
    return roots, kids


class Evaluator:
    """one chart side: the norms (upper bounds per cell) of the target words, walking each kind's word tree depth first"""

    def __init__(self, C):
        self.C = C
        self.Zf = [C.T] + [C.field_Z(*CH.SGN[k]) for k in range(4)]
        self.dZ = [C.dvec(Y) for Y in self.Zf]
        self.peak = 0

    def nval(self, kind, T_):
        C = self.C
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            if Fv is None:
                return np.zeros(C.Xval.shape)
            xu = np.maximum(LT.upper_of(C.Xval), 0.0)
            return Fv.c[0].absup() * np.sqrt(xu) ** abs(q) * (1 + (2 * abs(q) + 8) * U) + ETA
        S = C.norm2(T_)
        if S is None:
            return np.zeros(C.Xval.shape)
        return np.sqrt(np.maximum(S.c[0].upper(), 0.0)) * (1 + 4 * U) + ETA

    def walk(self, root_of, targets, at_node):
        """depth-first over the tree of the targets; root_of(z) builds the tensor of (z, ()); at_node(node, tensor)
        records whatever the node is wanted for.  A child is L_(Z_w0) of its parent: C.lie(Zf[w0], parent, dZ[w0])."""
        if not targets:
            return
        roots, kids = tree(targets)
        C = self.C

        def rec(node, T_, depth):
            self.peak = max(self.peak, depth)
            at_node(node, T_)
            for ch in kids.get(node, ()):
                Tc = C.lie(self.Zf[ch[1][0]], T_, self.dZ[ch[1][0]])
                rec(ch, Tc, depth + 1)
                del Tc
        for r in roots:
            T0 = root_of(r[0])
            rec(r, T0, 0)
            del T0

    def side_values(self, words, timing):
        """{(kind, zc, wc): upper bound array} (chart-side canonical labels), as letters.side_values for 'full'"""
        C = self.C
        pl = plan(words)
        vals = {}
        t0 = time.time()
        # R^ and its Lie derivatives (z = 0 always)
        tR = targets_R(pl['R'])
        if words == 'only4':
            tR, tB4 = targets_only4(C.side == 'B')
        def atR(node, T_):
            if node in tR:
                vals[('R',) + node] = self.nval('R', T_)
        self.walk(lambda z: C.riemann_up(), tR, atR)
        C._Ru = None
        timing['R'] = time.time() - t0; t0 = time.time()
        # H' (|w| <= 2): (L^w pi^z)^## (E1, E1)
        tH = targets_Z(pl['H'])
        def atH(node, T_):
            if node in tH:
                vals[('H',) + node] = self.nval('H', T_)
        self.walk(lambda z: C.raise2(C.lie(self.Zf[z], C.g, self.dZ[z])), tH, atH)
        timing['H'] = time.time() - t0; t0 = time.time()
        tB = targets_Z(pl['B']) if words != 'only4' else tB4
        # pi^Z and its Lie derivatives
        def atP(node, T_):
            if node in tB:
                vals[('P',) + node] = self.nval('P', T_)
        self.walk(lambda z: C.lie(self.Zf[z], C.g, self.dZ[z]), tB, atP)
        timing['P'] = time.time() - t0; t0 = time.time()
        # Gamma'[pi^Z] = G1, its Lie derivatives, and G3 = D L^w G1 for w nonempty
        def atG1(node, T_):
            if node in tB:
                vals[('G1',) + node] = self.nval('G1', T_)
                if node[1]:
                    G3 = C.cov(T_)
                    vals[('G3',) + node] = self.nval('G3', G3)
                    del G3
        self.walk(lambda z: C.gprime(C.lie(self.Zf[z], C.g, self.dZ[z])), tB, atG1)
        timing['G13'] = time.time() - t0; t0 = time.time()
        # D Gamma'[pi^Z] = G2 and its Lie derivatives; G3 of the empty word is G2 of it
        def atG2(node, T_):
            if node in tB:
                vals[('G2',) + node] = self.nval('G2', T_)
                if not node[1]:
                    vals[('G3',) + node] = vals[('G2',) + node]
        self.walk(lambda z: C.cov(C.gprime(C.lie(self.Zf[z], C.g, self.dZ[z]))), tB, atG2)
        timing['G2'] = time.time() - t0
        return vals


# ---------------------------------------------------------------- real words
_MAT = {}


def real_matrix(m, zrs, swap, labels_of):
    """the coefficient matrix of the real words of length m (over che.RL) and real Z in zrs: rows (word, zr), columns
    the chart-side canonical complex labels (sorted); entry = sum of |coef| over the expansion terms mapping to it"""
    key = (m, tuple(zrs), swap)
    if key in _MAT:
        return _MAT[key]
    rows = []
    cols = {}
    for word in itertools.product(CH.RL, repeat=m):
        for zr in zrs:
            row = {}
            for (c, z, w) in CH.expand_abs(word, zr):
                lab = CH.canon(z, w, swap=swap)
                row[lab] = row.get(lab, 0.0) + c
            rows.append(row)
            for lab in row:
                cols.setdefault(lab, None)
    labs = sorted(cols)
    ix = {l: i for i, l in enumerate(labs)}
    M = np.zeros((len(rows), len(labs)))
    for r, row in enumerate(rows):
        for lab, c in row.items():
            M[r, ix[lab]] = c
    _MAT[key] = (M, labs)
    return _MAT[key]


def real_level(kind, m, zrs, vals, swap, nc):
    """max over the real words of length m of the triangle bound, as one matrix product (new levels only)"""
    M, labs = real_matrix(m, zrs, swap, None)
    V = np.stack([vals[(kind,) + lab] for lab in labs])          # (ncols, nc), every entry >= 0
    assert np.all(V >= 0) and np.all(M >= 0)
    with np.errstate(over='ignore', invalid='ignore'):
        acc = M @ V
    bad = ~np.isfinite(V).all(axis=0)
    out = acc.max(axis=0) * SAFE4
    out[bad] = np.inf
    return out


def real_bounds6(vals, swap, nc, words):
    """letters per cell.  'full' and 'full6': letters.py's real_bounds on the |B| <= 2 words (bitwise the same), then
    for 'full6' Lambda_4 = max(Lambda_3, lev3) and Lambda^R_4.  'only4': lev3 per kind, L4x = max over kinds of lev3
    (Lambda_4 = max(Lambda_3, L4x) is formed by whoever holds Lambda_3) and LR4."""
    def valf(kind, z, w):
        zc, wc = CH.canon(z, w, swap=swap)
        return vals[(kind, zc, wc)]
    out = {'lev': {}}
    if words in ('full', 'full6'):
        out = LT.real_bounds(valf, nc, 'full')
        out['L'] = list(out['L']); out['LR'] = list(out['LR'])
    if words in ('full6', 'only4'):
        lev3 = {k: real_level(k, 3, CH.ZR, vals, swap, nc) for k in KINDS}
        for k in KINDS:
            out['lev'][(k, 3)] = lev3[k]
        L4x = np.maximum.reduce([lev3[k] for k in KINDS])
        LR4 = real_level('R', 4, ['T'], vals, swap, nc)
        out['L4x'] = L4x
        out['LR4'] = LR4
        if words == 'full6':
            out['L'].append(np.maximum(out['L'][2], L4x))
            out['LR'].append(LR4)
    return out


def cell_letters6(bg, cells, N=6, mode='tmk', Fpre=None, words='full6'):
    """cells (nc, 3, 2) in (t, sigma, x), each inside x <= 0 or x >= 0.  Returns (letters dict, timing).
    words='full6' (N >= 6): 'L' = [L1..L4], 'LR' = [LR0..LR4], 'H' = [H0..H2], 'lev' per (kind, m <= 3), 'L4x', 'LR4';
    words='only4' (N >= 6): 'L4x', 'LR4' and 'lev' (kind, 3); words='full' (N >= 5): letters.py's dict."""
    if words in ('full6', 'only4'):
        assert N >= 6, 'order-six words need jets of order six'
    nc = len(cells)
    timing = {}
    t0 = time.time()
    if Fpre is None:
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
    else:
        F, (Ut, Vt, Xt) = Fpre
    timing['jets'] = time.time() - t0
    if mode == 'ball':
        F = LT.to_ball_jets(F); Ut = Ut.to_ball(); Xt = Xt.to_ball()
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
        ev = Evaluator(C)
        vals = ev.side_values(words, tm)
        timing['side' + side] = tm
        full[side] = (sel, real_bounds6(vals, side == 'B', len(sel), words))
        del C, ev, vals
    out = {'lev': {}}
    if words in ('full', 'full6'):
        nL, nR = (3, 4) if words == 'full' else (4, 5)
        out.update({'L': [np.zeros(nc) for _ in range(nL)], 'LR': [np.zeros(nc) for _ in range(nR)],
                    'H': [np.zeros(nc) for _ in range(3)]})
    if words in ('full6', 'only4'):
        out['L4x'] = np.zeros(nc); out['LR4'] = np.zeros(nc)
    for side, (sel, res) in full.items():
        for key in ('L', 'LR', 'H'):
            if key in out:
                for i in range(len(out[key])):
                    out[key][i][sel] = res[key][i]
        for key in ('L4x', 'LR4'):
            if key in out:
                out[key][sel] = res[key]
        for kk, v in res['lev'].items():
            out['lev'].setdefault(kk, np.zeros(nc))[sel] = v
    timing['total'] = time.time() - t0
    return out, timing
