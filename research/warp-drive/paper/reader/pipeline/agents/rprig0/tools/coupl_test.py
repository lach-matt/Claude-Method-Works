#!/usr/bin/env python3
"""Independent test of lem:tl5-hfxi-couplings (a), (b) on a toy model of eq:tl5-hf-system with the substitution of
def:tl5-hf-coupling: an alphabet of A letters, random linear maps for the second-order operators p_K of the words K and
for the recovery map R_p = R^V + R^D + R^Y + R^L, jets written in their components (xi_+, xi_-, xi_par, xi_0).
Builds the maps A_IJ and Q_IJ by the substitution itself, computes their norms, and compares with the recursion
eq:tl5-hfxi-recursion formed with the stacked and per-word norms of def:tl5-hfxi-terms.
"""
import itertools, math, sys
import numpy as np

A = int(sys.argv[1]) if len(sys.argv) > 1 else 2
N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 20
dk = {"+": 2, "-": 2, "par": 3, "0": 2}       # component dimensions
dD = dk["+"] + dk["-"] + dk["par"]; dY = dk["0"]; dJ = dD + dY
d2 = 4; dL = 3                                  # second derivatives, and the type of L Psi
comps = ["+", "-", "par", "0"]
off = {"+": 0, "-": dk["+"], "par": dk["+"] + dk["-"], "0": dD}


def words(n):
    return [w for j in range(n + 1) for w in itertools.product(range(A), repeat=j)]


def run(seed):
    rng = np.random.default_rng(seed)
    W = words(N)
    idx = {w: i for i, w in enumerate(W)}
    nvar = len(W) * dJ + len(W) * dL            # jets of all words, then the tensors L^J g
    def jcol(w): return idx[w] * dJ
    def gcol(w): return len(W) * dJ + idx[w] * dL
    RV = [rng.normal(size=(d2, dD)) for _ in range(A)]
    RD = rng.normal(size=(d2, dD)); RY = rng.normal(size=(d2, dY)); RL = rng.normal(size=(d2, dL))
    p2, p1, p0 = {}, {}, {}
    for m in range(N):
        for K in itertools.product(range(A), repeat=m + 1):
            s = 1.0 / (1 + m)
            p2[K] = s * rng.normal(size=(dL, d2)); p1[K] = s * rng.normal(size=(dL, dD)); p0[K] = s * rng.normal(size=(dL, dY))
    Lmap = {}
    for w in W:                                  # by increasing length
        M = np.zeros((dL, nvar))
        M[:, gcol(w):gcol(w) + dL] = np.eye(dL)
        j = len(w)
        for k in range(1, j + 1):
            for r in range(k):
                for S in itertools.combinations(range(1, k), r):
                    K = tuple(w[s - 1] for s in S) + (w[k - 1],)
                    J = tuple(w[i - 1] for i in range(1, k) if i not in S) + tuple(w[k:])
                    T = np.zeros((d2, nvar))
                    for Z in range(A):
                        ZJ = (Z,) + J
                        T[:, jcol(ZJ):jcol(ZJ) + dD] += RV[Z]
                    T[:, jcol(J):jcol(J) + dD] += RD
                    T[:, jcol(J) + dD:jcol(J) + dJ] += RY
                    T += RL @ Lmap[J]
                    term = p2[K] @ T
                    term[:, jcol(J):jcol(J) + dD] += p1[K]
                    term[:, jcol(J) + dD:jcol(J) + dJ] += p0[K]
                    M -= term
        Lmap[w] = M
    # actual norms
    byl = {j: [w for w in W if len(w) == j] for j in range(N + 1)}
    def cols(ws, c):
        return [jcol(w) + off[c] + i for w in ws for i in range(dk[c])]
    def opn(X):
        return np.linalg.norm(X, 2) if X.size else 0.0
    C = {}; q = {}
    for j in range(N + 1):
        rows = np.vstack([Lmap[w] for w in byl[j]])
        for jj in range(j + 1):
            for c in comps:
                C[(j, jj, c)] = opn(rows[:, cols(byl[jj], c)])
            gc = [gcol(w) + i for w in byl[jj] for i in range(dL)]
            q[(j, jj)] = opn(rows[:, gc])
    Aw = {}; Qw = {}
    for w in W:
        j = len(w)
        for jj in range(j + 1):
            Aw[(w, jj)] = sum(opn(Lmap[w][:, jcol(v):jcol(v) + dJ]) for v in byl[jj])
            Qw[(w, jj)] = sum(opn(Lmap[w][:, gcol(v):gcol(v) + dL]) for v in byl[jj])
    # the inputs of def:tl5-hfxi-terms
    Mm, Fm, Hm, Mp, Fp, Hp = {}, {}, {}, {}, {}, {}
    for m in range(N):
        Ks = list(itertools.product(range(A), repeat=m + 1))
        for c in comps:
            if c == "0":
                Mm[(m, c)] = 0.0
            else:
                sl = slice(off[c], off[c] + dk[c])
                Mm[(m, c)] = opn(np.vstack([np.hstack([p2[K] @ RV[Z][:, sl] for Z in range(A)]) for K in Ks]))
            if c == "0":
                F = np.vstack([p2[K] @ RY + p0[K] for K in Ks])
            else:
                sl = slice(off[c], off[c] + dk[c])
                F = np.vstack([(p2[K] @ RD + p1[K])[:, sl] for K in Ks])
            Fm[(m, c)] = opn(F)
        Hm[m] = opn(np.vstack([p2[K] @ RL for K in Ks]))
        Mp[m] = max(sum(opn(p2[K] @ RV[Z]) for Z in range(A)) for K in Ks)
        Fp[m] = max(opn(np.hstack([p2[K] @ RD + p1[K], p2[K] @ RY + p0[K]])) for K in Ks)
        Hp[m] = max(opn(p2[K] @ RL) for K in Ks)
    # recursion eq:tl5-hfxi-recursion
    CX, qX, AX, QX = {}, {}, {}, {}
    for j in range(N + 1):
        for jj in range(N + 1):
            for c in comps:
                CX[(j, jj, c)] = 0.0
            AX[(j, jj)] = 0.0
            qX[(j, jj)] = 1.0 if jj == j else 0.0
            QX[(j, jj)] = 1.0 if jj == j else 0.0
    for j in range(1, N + 1):
        for jj in range(j + 1):
            for c in comps:
                CX[(j, jj, c)] = sum(math.comb(j, m + 1) * ((jj == j - m) * Mm[(m, c)] + (jj == j - 1 - m) * Fm[(m, c)]
                                     + Hm[m] * CX[(j - 1 - m, jj, c)]) for m in range(j))
            AX[(j, jj)] = sum(math.comb(j, m + 1) * ((jj == j - m) * Mp[m] + (jj == j - 1 - m) * Fp[m]
                              + Hp[m] * AX[(j - 1 - m, jj)]) for m in range(j))
            if jj < j:
                qX[(j, jj)] = sum(math.comb(j, m + 1) * Hm[m] * qX[(j - 1 - m, jj)] for m in range(j))
                QX[(j, jj)] = sum(math.comb(j, m + 1) * Hp[m] * QX[(j - 1 - m, jj)] for m in range(j))
    worst = 0.0
    for key, v in C.items():
        worst = max(worst, v / CX[key] if CX[key] > 0 else (0 if v < 1e-12 else 9e9))
    for key, v in q.items():
        worst = max(worst, v / qX[key] if qX[key] > 0 else (0 if v < 1e-12 else 9e9))
    for (w, jj), v in Aw.items():
        X = AX[(len(w), jj)]
        worst = max(worst, v / X if X > 0 else (0 if v < 1e-12 else 9e9))
    for (w, jj), v in Qw.items():
        X = QX[(len(w), jj)]
        worst = max(worst, v / X if X > 0 else (0 if v < 1e-12 else 9e9))
    # the same-level count: with C(j,1) replaced by 1 at m = 0, is the bound still valid?
    alt = max(C[(j, j, c)] / Mm[(0, c)] for j in range(1, N + 1) for c in ("+", "-", "par"))
    return worst, alt


res = [run(s) for s in range(seeds)]
print("A=%d N=%d seeds=%d: max actual/bound = %.12f; max C_jj/M_0 (count 1 would need <= 1) = %.3f"
      % (A, N, seeds, max(r[0] for r in res), max(r[1] for r in res)))
