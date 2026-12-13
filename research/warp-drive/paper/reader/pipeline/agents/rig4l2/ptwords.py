"""RIG-LIE2: every canonical complex word of the ten letters at points (t, sigma, x), in thin balls (point jets of
order 5), with the raw quantities the mean-value form needs:
    norm words (R, P, G1, G2, G3):  S = |A|_k^2 at the point: lower and upper ends;
    H words:                        |F| (the contracted component function) lower/upper, its charge q, X = (1+x)/2.
lo/hi of the word's value as letters.py / nodeval.py form them (hi = sqrt(S_up)(1 + 4U) + ETA, ...).
API: point_words(bg, P) -> dict (side, kind, zc, wc) -> dict(lo, hi, Slo, Sup | Flo, Fup, q, X) arrays over P
(entries for points on the other chart side are 0).  Each point is on chart side A if x <= 0, else B."""
import itertools, numpy as np
import cells as CL, che as CH, letters as LT
from ball import U, ETA
from nodeval import jets_at


def side_raw(C):
    W = LT.Words(C)
    vals = {}
    n = C.Xval.mid.shape[0]
    def nval(kind, z, w):
        T_ = W.get(kind, z, w)
        if kind == 'H':
            Fv, q = C.contract_vec(T_, C.E1)
            if Fv is None:
                z0 = np.zeros(n); return dict(lo=z0, hi=z0, Flo=z0, Fup=z0, q=0, X=C.Xval.mid.copy())
            xl = np.maximum(C.Xval.lower(), 0.0); xu = np.maximum(C.Xval.upper(), 0.0)
            Flo, Fup = Fv.c[0].abslo(), Fv.c[0].absup()
            lo = Flo * (np.sqrt(xl) * (1 - 4 * U)) ** abs(q) * (1 - (2 * abs(q) + 8) * U)
            hi = Fup * np.sqrt(xu) ** abs(q) * (1 + (2 * abs(q) + 8) * U) + ETA
            return dict(lo=np.maximum(lo, 0.0), hi=hi, Flo=Flo, Fup=Fup, q=int(q), X=C.Xval.mid.copy())
        S = C.norm2(T_)
        if S is None:
            z0 = np.zeros(n); return dict(lo=z0, hi=z0, Slo=z0, Sup=z0)
        Slo, Sup = S.c[0].lower(), S.c[0].upper()
        return dict(lo=np.sqrt(np.maximum(Slo, 0.0)) * (1 - 4 * U), hi=np.sqrt(np.maximum(Sup, 0.0)) * (1 + 4 * U) + ETA,
                    Slo=Slo, Sup=Sup)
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


def point_words(bg, P, N=5):
    P = np.asarray(P, float).reshape(-1, 3)
    F, Uv, Xv = jets_at(bg, P, N)
    out = {}
    for side in ('A', 'B'):
        sel = np.nonzero(P[:, 2] <= 0)[0] if side == 'A' else np.nonzero(P[:, 2] > 0)[0]
        if len(sel) == 0:
            continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Uv[sel], Xv[sel], N, side=side)
        for key, d in side_raw(C).items():
            out[(side,) + key] = dict(sel=sel, **d)
    return out
