"""RIG-LIE2: the chart engine's words at arbitrary points (t, sigma, x) in thin balls (the background's point jets), the
letters' proved lower bounds there, k3's proved lower bound and its float/upper orientation, and D^kappa membership.

Lower bounds (proved, at a point p): a word in T alone is mode 0, so its norm does not depend on the phase of the S^3
fibre, and the engine's thin ball gives a lower end of it; every letter at p is at least the largest such norm among its
words (other words set to 0); k3 is nondecreasing in every letter, so k3's lower end at these letters is a lower bound of
k3 at p, hence of K3 = sup over D^kappa of k3 whenever p lies in D^kappa (bnbk3's ball filter on the degenerate cell
{p}: 'sure').  The letters' upper bounds at p (every word, the triangle bound over each real word's complex expansion)
give an upper end of k3 at p for orientation.
API: evaluate(seed, P, mode) with P an (n, 3) array of points; mode 'T' (T-words only: cheap) or 'full'.
usage: nodeval.py SEED DOM FILE.npy|t,s,x;t,s,x... [T|full] [OUT.json]"""
import sys, os, time, json, itertools, numpy as np
import cells as CL, che as CH, ball as BL, letters as LT, k3b as KB, bjet as BJ
from ball import Ball, U, ETA


def jets_at(bg, P, N):
    """point jets at the points P (n, 3): dict k -> BJet with coefficients of shape (K, n); U, X balls (n,)"""
    Fs, Us, Xs = {}, [], []
    for (t, s, x) in P:
        F, (Ug, Vg, Xg) = CL.cell_jets(bg, [(t, t)], [(s, s)], [(x, x)], N, point=True)
        for k, v in F.items():
            Fs.setdefault(k, []).append(v.c.reshape((v.c.shape[0], -1)))
        Us.append(Ug.reshape(-1)); Xs.append(Xg.reshape(-1))
    cat = lambda L: Ball(np.concatenate([b.mid for b in L], axis=-1), np.concatenate([b.rad for b in L], axis=-1))
    F = {k: CH.BJet(cat(v), N) for k, v in Fs.items()}
    return F, cat(Us), cat(Xs)


def side_words(C, mode):
    """{(kind, zc, wc): (lo, hi)} of the canonical words this chart side needs (T-words only for mode 'T')"""
    W = LT.Words(C)
    vals = {}
    def nval(kind, z, w):
        T_ = W.get(kind, z, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            if Fv is None:
                z0 = np.zeros(C.Xval.mid.shape); return z0, z0
            xl = np.maximum(C.Xval.lower(), 0.0); xu = np.maximum(C.Xval.upper(), 0.0)
            lo = Fv.c[0].abslo() * (np.sqrt(xl) * (1 - 4 * U)) ** abs(q) * (1 - (2 * abs(q) + 8) * U)
            hi = Fv.c[0].absup() * np.sqrt(xu) ** abs(q) * (1 + (2 * abs(q) + 8) * U) + ETA
            return np.maximum(lo, 0.0), hi
        S = C.norm2(T_)
        if S is None:
            z0 = np.zeros(C.Xval.mid.shape); return z0, z0
        lo = np.sqrt(np.maximum(S.c[0].lower(), 0.0)) * (1 - 4 * U)
        hi = np.sqrt(np.maximum(S.c[0].upper(), 0.0)) * (1 + 4 * U) + ETA
        return lo, hi
    if mode == 'T':
        for m in range(4):
            vals[('R', 0, (0,) * m)] = nval('R', 0, (0,) * m)
        for m in range(3):
            w = (0,) * m
            vals[('H', 0, w)] = nval('H', 0, w)
            vals[('P', 0, w)] = nval('P', 0, w)
            vals[('G1', 0, w)] = nval('G1', 0, w)
            vals[('G2', 0, w)] = nval('G2', 0, w)
            vals[('G3', 0, w)] = nval('G3', 0, w) if w else vals[('G2', 0, w)]
        return vals
    reps = LT.needed(3, range(5))
    for m in range(4):
        for (z, w) in sorted(set(CH.canon(0, w) for w in itertools.product(range(5), repeat=m))):
            vals[('R', z, w)] = nval('R', z, w)
    W.drop(('R',))
    for kind in ('H', 'P', 'G1'):
        for m in range(3):
            for (z, w) in reps[m]:
                vals[(kind, z, w)] = nval(kind, z, w)
    for m in range(1, 3):
        for (z, w) in reps[m]:
            vals[('G3', z, w)] = nval('G3', z, w)
    W.drop(('G1', 'G3', 'P', 'H'))
    for m in range(3):
        for (z, w) in reps[m]:
            vals[('G2', z, w)] = nval('G2', z, w)
            if not w:
                vals[('G3', z, w)] = vals[('G2', z, w)]
    return vals


def evaluate(seed, P, mode='T', bg=None, N=5):
    P = np.asarray(P, float).reshape(-1, 3)
    bg = bg or CL.Background(seed)
    F, Uv, Xv = jets_at(bg, P, N)
    n = len(P)
    lo_all, hi_all = {}, {}
    for side in ('A', 'B'):
        sel = np.nonzero(P[:, 2] <= 0)[0] if side == 'A' else np.nonzero(P[:, 2] > 0)[0]
        if len(sel) == 0:
            continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Uv[sel], Xv[sel], N, side=side)
        vals = side_words(C, mode)
        for key, (lo, hi) in vals.items():
            lo_all.setdefault((side,) + key, np.zeros(n))[sel] = lo
            hi_all.setdefault((side,) + key, np.zeros(n))[sel] = hi
    sideof = np.where(P[:, 2] <= 0, 'A', 'B')

    def valf_of(D, Tonly):
        def valf(kind, z, w):
            if Tonly and not (z == 0 and all(c == 0 for c in w)):
                return np.zeros(n)
            out = np.zeros(n)
            for side in ('A', 'B'):
                zc, wc = CH.canon(z, w, swap=(side == 'B'))
                a = D.get((side, kind, zc, wc))
                if a is None:
                    if Tonly or mode == 'T' or not np.any(sideof == side):
                        continue
                    raise KeyError((side, kind, zc, wc))
                m = sideof == side
                out[m] = a[m]
            return out
        return valf
    low = LT.real_bounds(valf_of(lo_all, True), n)
    # real_bounds inflates by (1 + 1e-12) (meant for upper bounds); the T-only sums are exact (one term, coefficient 1),
    # so (1 - 2e-12) restores a lower bound
    low = {k: ([a * (1 - 2e-12) for a in v] if k in ('L', 'LR', 'H') else v) for k, v in low.items()}
    upp = LT.real_bounds(valf_of(hi_all, mode == 'T'), n) if mode == 'full' else None
    return dict(P=P, low=low, upp=upp, lo=lo_all, hi=hi_all)


def k3_bounds(res, seed, dom):
    SB, NU = KB.case_consts(seed, dom)
    lw = res['low']
    KB.k3(lw['L'][0], lw['L'][1], lw['L'][2], lw['LR'], lw['H'], SB, NU)
    klo = KB.k3.lower
    kup = None
    if res['upp'] is not None:
        up = res['upp']
        kup = KB.k3(up['L'][0], up['L'][1], up['L'][2], up['LR'], up['H'], SB, NU)[0]
    return klo, kup


_FLAGS = {}


def in_dkappa(seed, dom, P):
    """bnbk3's ball filter on the degenerate cells {p}: (may, sure)"""
    key = (seed, dom)
    if key not in _FLAGS:
        argv = sys.argv
        sys.argv = ['bnbk3.py', str(seed), dom, 'tmk', '1', '8', '16', '16', '0.01', '0', '--coarse', 'none']
        g = {}
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bnbk3.py')).read()
        exec(compile(src[:src.index('CNAMES = ')], 'bnbk3_head', 'exec'), g)
        sys.argv = argv
        _FLAGS[key] = g
    g = _FLAGS[key]
    P = np.asarray(P, float).reshape(-1, 3)
    boxes = np.stack([P, P], axis=2)
    may, sure = g['flags'](boxes)
    sure = sure & (P[:, 0] <= g['t_end']) & (P[:, 0] >= g['T_START'])
    return may, sure


def letters_table(res, i, which='low'):
    d = res[which]
    return dict(L=[float(d['L'][k][i]) for k in range(3)], LR=[float(d['LR'][k][i]) for k in range(4)],
                H=[float(d['H'][k][i]) for k in range(3)])


if __name__ == '__main__':
    seed, dom, spec = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    mode = sys.argv[4] if len(sys.argv) > 4 else 'T'
    outf = sys.argv[5] if len(sys.argv) > 5 else None
    P = np.load(spec) if spec.endswith('.npy') else np.array([[float(a) for a in p.split(',')] for p in spec.split(';')])
    T0 = time.time()
    res = evaluate(seed, P, mode)
    klo, kup = k3_bounds(res, seed, dom)
    may, sure = in_dkappa(seed, dom, P)
    out = []
    for i in range(len(P)):
        r = dict(p=P[i].tolist(), in_Dkappa=bool(sure[i]), may_meet=bool(may[i]), k3_lower=float(klo[i]),
                 k3_upper=(float(kup[i]) if kup is not None else None), low=letters_table(res, i, 'low'))
        if res['upp'] is not None:
            r['upp'] = letters_table(res, i, 'upp')
        out.append(r)
        print(json.dumps(r), flush=True)
    print('time %.1fs for %d points (%s)' % (time.time() - T0, len(P), mode), flush=True)
    if outf:
        json.dump(out, open(outf, 'w'), indent=1)
