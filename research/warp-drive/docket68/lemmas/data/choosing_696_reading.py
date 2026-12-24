"""choosing_696_reading.py -- item 696: who can read a README that rides on what is shared (questions 1 and 6).

The work of an agent, run once by another model than the board's, at M's word, and kept as it was run.  Only the
layout was changed: the program's own tree is the same, statement for statement.  The board has not run it again.
"""
import numpy as np, itertools
rng = np.random.default_rng(7)

def haar(d):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))

def rho(psi, keep, nq):
    t = psi.reshape([2] * nq)
    rest = [i for i in range(nq) if i not in keep]
    m = np.transpose(t, list(keep) + rest).reshape(2 ** len(keep), -1)
    return m @ m.conj().T

def S(r):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-13]
    return float(-(w * np.log2(w)).sum())
P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]

def op1(psi, o, q, nq):
    t = np.moveaxis(psi.reshape([2] * nq), q, 0)
    t = np.tensordot(o, t, 1)
    return np.moveaxis(t, 0, q).reshape(-1)

def run(ns, s1, s2, dense=0, K=2, quant=False, trials=6):
    c = K if not dense else K // 2
    box = list(range(c, ns))
    e1 = box[:s1]
    e2 = box[s1:s1 + s2]
    pairs = [(q, 1) for q in e1] + [(q, 2) for q in e2]
    if dense:
        pairs += [(q, dense) for q in range(c)]
    nq = ns + len(pairs) + (K if quant else 0)
    D = {1: [], 2: []}
    psi = np.zeros(2 ** nq, complex)
    psi[0] = 1
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)

    def cnot(psi, a, b):
        t = psi.reshape([2] * nq).copy()
        idx = [slice(None)] * nq
        idx[a] = 1
        sub = t[tuple(idx)]
        bb = b - 1 if b > a else b
        t[tuple(idx)] = np.flip(sub, axis=bb)
        return t.reshape(-1)
    for i, (q, j) in enumerate(pairs):
        p = ns + i
        D[j].append(p)
        psi = cnot(op1(psi, H, q, nq), q, p)
    M = []
    if quant:
        for i in range(K):
            p = ns + len(pairs) + i
            M.append(p)
            psi = cnot(op1(psi, H, p, nq), p, i)
    n = ns // 2
    rad = list(range(n))
    rem = list(range(n, ns))
    out = []
    for _ in range(trials):
        U = haar(2 ** ns)

        def scr(v):
            return (U @ v.reshape(2 ** ns, -1)).reshape(-1)
        if quant:
            f = scr(psi)
            I = lambda X: S(rho(f, M, nq)) + S(rho(f, X, nq)) - S(rho(f, M + X, nq))
            out.append([I(rem + D[1]), I(rem + D[2]), I(rem), I(rad), I(rad + D[1]), I(rad + D[2])])
        else:
            sts = []
            for m in itertools.product(range(2 if not dense else 4), repeat=c):
                v = psi
                for q, b in enumerate(m):
                    v = op1(v, P[b], q, nq)
                sts.append(scr(v))

            def chi(X):
                rs = [rho(v, X, nq) for v in sts]
                return S(sum(rs) / len(rs)) - np.mean([S(r) for r in rs])
            out.append([chi(rem + D[1]), chi(rem + D[2]), chi(rem), chi(rad), chi(rad + D[1]), chi(rad + D[2])])
    return (np.mean(out, 0), np.std(out, 0))
print('cols: remD1 remD2 rem_alone(Dk) rad(A) rad+D1 rad+D2')
for ns in (6, 8):
    for s1, s2 in [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 2), (3, 1), (4, 2) if ns == 8 else (2, 1)]:
        m, sd = run(ns, s1, s2, trials=4)
        print('plain chi ns', ns, 's1,s2', s1, s2, np.round(m, 3), 'sd', np.round(sd[:3], 3))
for s1, s2 in [(0, 0), (2, 0), (0, 2), (0, 4)]:
    m, sd = run(8, s1, s2, dense=1, trials=4)
    print('dense(D1) chi ns 8 box s1,s2', s1, s2, np.round(m, 4))
for s1, s2 in [(0, 0), (2, 0), (4, 0), (2, 2), (5, 0)]:
    m, sd = run(8, s1, s2, quant=True, trials=3)
    print('quantum I(M:.) ns 8 s1,s2', s1, s2, np.round(m, 3))
