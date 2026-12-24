"""choosing_696_partner.py -- item 696: when one side can single out what it shares with one other
(questions 3, 4 and 5).

The work of an agent, run once by another model than the board's, at M's word, and kept as it was run.  Only the
layout was changed: the program's own tree is the same, statement for statement.  The board has not run it again.
"""
import numpy as np
rng = np.random.default_rng(3)

def haar(d):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))

def S(r):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-13]
    return float(-(w * np.log2(w)).sum())

def red(psi, dims, keep):
    t = psi.reshape(dims)
    rest = [i for i in range(len(dims)) if i not in keep]
    m = np.transpose(t, list(keep) + rest).reshape(int(np.prod([dims[k] for k in keep])), -1)
    return m @ m.conj().T

def MI(psi, dims, X, Y):
    return S(red(psi, dims, X)) + S(red(psi, dims, Y)) - S(red(psi, dims, X + Y))
d1, d2 = (4, 3)

def ent(d):
    c = rng.random(d) + 0.2
    c /= np.linalg.norm(c)
    return np.diag(c)
T = np.einsum('ab,cd->acbd', ent(d1), ent(d2)).reshape(d1 * d2, d1 * d2)
W = haar(d1 * d2)
M = W @ T
dims = [d1, d2, d1, d2]
print("scrambled: I(A1':D1),I(A1':D2),I(A2':D2)", [round(MI(M.reshape(-1), dims, a, b), 4) for a, b in [([0], [2]),
    ([0], [3]), ([1], [3])]], 'I(D1:D2)', round(MI(M.reshape(-1), dims, [2], [3]), 6))
V = T @ np.linalg.pinv(M)
print('V unitary err', np.abs(V @ V.conj().T - np.eye(12)).max())
f = (V @ M).reshape(-1)
print('after V: I(A1:D1),I(A1:D2),I(A2:D2)', [round(MI(f, dims, a, b), 4) for a, b in [([0], [2]), ([0], [3]), ([1],
    [3])]], '2S(D1)', round(2 * S(red(f, dims, [2])), 4))
g = np.zeros(8)
g[0] = g[7] = 2 ** (-0.5)
dg = [2, 2, 2]
print('GHZ I(D1:D2)', MI(g, dg, [1], [2]), 'I(A:D1)', MI(g, dg, [0], [1]), 'I(A:D1D2)', MI(g, dg, [0], [1, 2]))
rAD = red(g, dg, [0, 1])
pt = rAD.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
print('GHZ rho_AD1 PT min eig', np.linalg.eigvalsh(pt).min())
EA = [1, 2, 3, 4, 5]
D1 = {1: 1, 2: 2, 3: 3}
D2 = {2: 1, 4: 2, 5: 3}
psi = np.zeros((5, 4, 4), complex)
amp1 = {1: 0.5, 2: 0.4, 3: 0.3}
amp2 = {2: 0.45, 4: 0.35, 5: 0.4}
for E, a in amp1.items():
    psi[EA.index(E), D1[E], 0] = a
for E, a in amp2.items():
    psi[EA.index(E), 0, D2[E]] = a * np.exp(1j * E)
psi /= np.linalg.norm(psi)
dm = [5, 4, 4]
v = psi.reshape(-1)
HA = np.diag(EA)
H1 = np.diag([0, 1, 2, 3.0])
H2 = np.diag([0, 1, 2, 2.5])
K = np.kron(np.kron(HA, np.eye(4)), np.eye(4)) - np.kron(np.kron(np.eye(5), H1),
    np.eye(4)) - 2 * np.kron(np.kron(np.eye(5), np.eye(4)), H2)
print('constraint residual', np.linalg.norm(K @ v))
print('before: I(A:D1),I(A:D2)', round(MI(v, dm, [0], [1]), 4), round(MI(v, dm, [0], [2]), 4))
r1, r2 = (red(v, dm, [1]), red(v, dm, [2]))
tot1 = np.zeros((4, 4), complex)
tot2 = tot1.copy()
for name, levels in [('D1-only {1,3}', [1, 3]), ('D2-only {4,5}', [4, 5]), ('common {2}', [2]), ('mixed {1,2}', [1,
    2])]:
    P = np.diag([1.0 if E in levels else 0 for E in EA])
    w = (P @ psi.reshape(5, -1)).reshape(-1)
    p = np.vdot(w, w).real
    w /= np.sqrt(p)
    print(name, 'p=%.4f' % p, 'S(A)=%.4f' % S(red(w, dm, [0])), 'I(A:D1)=%.4f I(A:D2)=%.4f' % (MI(w, dm, [0], [1]),
        MI(w, dm, [0], [2])), 'S(D1)=%.4f S(D2)=%.4f' % (S(red(w, dm, [1])), S(red(w, dm, [2]))))
for levels in ([1, 3], [4, 5], [2]):
    P = np.diag([1.0 if E in levels else 0 for E in EA])
    a = 0
    b = 0
    for Q in (P, np.eye(5) - P):
        w = (Q @ psi.reshape(5, -1)).reshape(-1)
        a = a + red(w, dm, [1])
        b = b + red(w, dm, [2])
    print('no-signalling dev', levels, np.abs(a - r1).max(), np.abs(b - r2).max())
c = np.array([0.5, 0.4, 0.3])
q = c ** 2 / (c ** 2).sum()
print('D1 branch full ebits', -(q * np.log2(q)).sum())
q = np.array([0.25, 0.09]) / 0.34
print('levels{1,3} ebits', -(q * np.log2(q)).sum())
