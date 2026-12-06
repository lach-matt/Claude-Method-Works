"""micro-benchmarks: truncated coefficient products and einsums on TMK-shaped arrays (CPU time)"""
import sys, time, itertools
import numpy as np
K = int(sys.argv[1]) if len(sys.argv) > 1 else 3
idx = [a for d in range(K + 1) for a in sorted((a for a in itertools.product(range(d + 1), repeat=3) if sum(a) == d), reverse=True)]
pos = {a: i for i, a in enumerate(idx)}
KC = len(idx)
deg = np.array([sum(a) for a in idx])
pairs = sorted((pos[tuple(x + y for x, y in zip(a, b))], i, j) for i, a in enumerate(idx) for j, b in enumerate(idx) if sum(a) + sum(b) <= K)
PQ = np.array([p[0] for p in pairs]); PI = np.array([p[1] for p in pairs]); PJ = np.array([p[2] for p in pairs])
starts = np.searchsorted(PQ, np.arange(KC))
byq = [(PI[PQ == q], PJ[PQ == q]) for q in range(KC)]
mi = [int(np.sum(deg <= K - deg[i])) for i in range(KC)]
Ti = [np.array([pos[tuple(x + y for x, y in zip(idx[i], idx[j]))] for j in range(mi[i])]) for i in range(KC)]
print('K', K, 'KC', KC, 'pairs', len(PQ))
rng = np.random.default_rng(1)


def tm(f, rep=3):
    best = 1e9
    for _ in range(rep):
        c0 = time.process_time(); r = f(); best = min(best, time.process_time() - c0)
    return best, r


def mulA(a, b):     # gather all pairs, multiply, reduceat
    return np.add.reduceat(a[PI] * b[PJ], starts, axis=0)


def mulB(a, b):     # per i, contiguous b slice, scatter add
    out = a[0] * b
    for i in range(1, KC):
        m = mi[i]
        out[Ti[i]] += a[i] * b[:m]
    return out


def mulC(a, b):     # per q
    out = np.empty_like(a)
    for q in range(KC):
        I, J = byq[q]
        out[q] = np.einsum('p...,p...->...', a[I], b[J])
    return out


def chunked(f, a, b, ch):
    N = a.shape[1]
    out = np.empty_like(a)
    for s in range(0, N, ch):
        out[:, s:s + ch] = f(a[:, s:s + ch], b[:, s:s + ch])
    return out


for N in (512 * 25, 512 * 125, 512 * 625):
    a = rng.normal(size=(KC, N)); b = rng.normal(size=(KC, N))
    ref = mulC(a, b)
    for nm, f in (('A', lambda: mulA(a, b)), ('B', lambda: mulB(a, b)), ('C', lambda: mulC(a, b)),
                  ('A ch2048', lambda: chunked(mulA, a, b, 2048)), ('B ch2048', lambda: chunked(mulB, a, b, 2048)),
                  ('A ch8192', lambda: chunked(mulA, a, b, 8192)), ('B ch8192', lambda: chunked(mulB, a, b, 8192))):
        t, r = tm(f)
        print('mul N=%7d %-9s %.4fs  %.2f ns/elem  err %.1e' % (N, nm, t, 1e9 * t / N, np.abs(r - ref).max()))

# einsum 'prs,psmn->prmn' with n cells
n = 512
for spec, sa, sb in (('prs,psmn->prmn', (n, 5, 5), (n, 5, 5, 5)), ('pcrs,psmn->pcrmn', (n, 5, 5, 5), (n, 5, 5, 5)),
                     ('pabcd,pAa->pAbcd', (n, 5, 5, 5, 5), (n, 5, 5))):
    a = rng.normal(size=(KC,) + sa); b = rng.normal(size=(KC,) + sb)
    A, B = spec.split('->')[0].split(','); out = spec.split('->')[1]
    # E2: per q, gather pairs, cached path
    s2 = 'P%s,P%s->%s' % (A, B, out)
    paths = {}
    def E2():
        res = []
        for q in range(KC):
            I, J = byq[q]
            x, y = a[I], b[J]
            key = (len(I),)
            if key not in paths:
                paths[key] = np.einsum_path(s2, x, y, optimize='greedy')[0]
            res.append(np.einsum(s2, x, y, optimize=paths[key]))
        return np.stack(res)
    def E2n():
        return np.stack([np.einsum(s2, a[byq[q][0]], b[byq[q][1]]) for q in range(KC)])
    def E2o():
        return np.stack([np.einsum(s2, a[byq[q][0]], b[byq[q][1]], optimize=True) for q in range(KC)])
    s1 = '%s,j%s->j%s' % (A, B, out)
    p1 = {}
    def E1():
        o = None
        for i in range(KC):
            m = mi[i]
            if m not in p1:
                p1[m] = np.einsum_path(s1, a[i], b[:m], optimize='greedy')[0]
            X = np.einsum(s1, a[i], b[:m], optimize=p1[m])
            if o is None:
                o = X
            else:
                o[Ti[i]] += X
        return o
    def E1n():
        o = None
        for i in range(KC):
            X = np.einsum(s1, a[i], b[:mi[i]])
            if o is None:
                o = X
            else:
                o[Ti[i]] += X
        return o
    ref = E2n()
    for nm, f in (('E2 path', E2), ('E2 noopt', E2n), ('E2 opt', E2o), ('E1 path', E1), ('E1 noopt', E1n)):
        t, r = tm(f, 2)
        print('einsum %-18s %-9s %.4fs  %.2f ms/cell  err %.1e' % (spec, nm, t, 1e3 * t / n, np.abs(r - ref).max()))
