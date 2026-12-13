"""R-WP-CPF: do cpfself's gram and vertex controls kill the wrong formulas that matter?
(a) R-WP-CPL M1's old off-diagonal radius (2 sum|m_ki| r_kj, not symmetrised) on cpfself's gram member;
(b) the same old formula on R-WP-CPL's 2x2 model Y = [[1, 0], [a delta, 1/2]], a = 0.5 (true max lambda 1.309);
(c) the vertex bound with the TMK remainder rad left out of hi, on a member with rad > 0."""
import sys, os
sys.path.insert(0, sys.argv[1])
import numpy as np
import cpf, cpl, tmk as TK
from tmk import TMK
TK.set_order(3)

class OldGram(cpf.GramAcc):
    def add(self, M):
        Y = cpl.tein('kip,pij->kjp', M, self.Q)
        y1 = Y[:, 0]
        s = cpl.tsum(y1 * y1, 0)
        self.a = s if self.a is None else self.a + s
        m = Y.c[0]; r = Y.spread(); am = np.abs(m)
        self.Gm += np.einsum('kip,kjp->ijp', m, m)
        g1 = np.einsum('kip,kjp->ijp', am, r)
        self.Gr1 += 2.0 * g1                      # R-WP-CPL M1's old radius
        self.Gr3 += np.einsum('kip,kjp->ijp', r, r)
        self.Gaa += np.einsum('kip,kjp->ijp', am, am)
        self.rows += M.shape[0]

def gbound(cls, c, rad):
    M = TMK(c, rad)
    g = cls(c.shape[2], 1); g.centre(c[0]); g.fix(); g.add(M)
    return float(g.bound()[0])

# (a) cpfself's member
c = np.zeros((TK.kc(), 1, 2, 1)); c[0, 0, 0, 0] = 1.0
rad = np.zeros((1, 2, 1)); rad[0, 1, 0] = 0.5
print('(a) cpfself gram member [[1, 0 +- 0.5]], true 1.25: fixed %.6f  old-M1 %.6f' % (gbound(cpf.GramAcc, c, rad), gbound(OldGram, c, rad)))
# (b) R-WP-CPL's model
pos = TK._tables(3)[1]
a = 0.5
c = np.zeros((TK.kc(), 2, 2, 1)); c[0, 0, 0, 0] = 1.0; c[0, 1, 1, 0] = 0.5; c[pos[(1, 0, 0)], 1, 0, 0] = a
rad = np.zeros((2, 2, 1))
G = np.array([[1 + a * a, a / 2], [a / 2, 0.25]])
true = np.linalg.eigvalsh(G)[-1]
print('(b) R-WP-CPL model, true %.6f: fixed %.6f  old-M1 %.6f' % (true, gbound(cpf.GramAcc, c, rad), gbound(OldGram, c, rad)))
# (c) vertex bound with a remainder
c = np.zeros((TK.kc(), 2, 2, 1))
c[0, 0, 0, 0] = 1.0; c[0, 1, 1, 0] = 1.0
c[pos[(1, 0, 0)], 0, 0, 0] = 0.5; c[pos[(1, 0, 0)], 1, 1, 0] = -0.3
c[pos[(0, 2, 0)], 0, 0, 0] = 0.25
c[pos[(0, 0, 1)], 0, 1, 0] = 0.1; c[pos[(0, 0, 1)], 1, 0, 0] = 0.1
rad = np.zeros((2, 2, 1)); rad[0, 0, 0] = 0.05
g = np.linspace(-1, 1, 41)
d0, d1, d2 = np.meshgrid(g, g, g, indexing='ij')
A = np.empty(d0.shape + (2, 2))
A[..., 0, 0] = 1 + 0.5 * d0 + 0.25 * d1 ** 2 + 0.05; A[..., 1, 1] = 1 - 0.3 * d0; A[..., 0, 1] = A[..., 1, 0] = 0.1 * d2
smax = np.linalg.norm(A.reshape(-1, 2, 2), 2, axis=(1, 2)).max()
va = cpf.VertexAcc(2, 1); va.add(TMK(c, rad)); b = float(va.bound()[0])
va2 = cpf.VertexAcc(2, 1); va2.add(TMK(c, np.zeros_like(rad))); b2 = float(va2.bound()[0])
print('(c) vertex member with rad 0.05 on (0,0), sampled max of a member %.6f: bound %.6f; rad left out of hi %.6f' % (smax, b, b2))
