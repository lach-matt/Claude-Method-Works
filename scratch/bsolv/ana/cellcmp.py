# The rule's cell (0,0) of (1, D_A) (S-RULE's production-parameter pilot, irule/PROD/seg_00/G_0_0.txt, values 2^320 G)
# against the qd reference (s1A_r, element (1,1) Chebyshev series, all four double parts, ball arithmetic) at a subset
# of the rule's nodes. Fields: R, m, n, W, s (G = (F - F_seed)/(v - 1/2)^4).
import sys, numpy as np, flint, time
from flint import arb, arb_mat, fmpq
import mpmath as mp
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import approx
flint.ctx.prec = 256; mp.mp.dps = 60
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
PXI, PV, M, NC, NR = 26, 39, 184, 32, 30
AS, BS, KS = [0, 13, 26], [0, 20, 39], [0, 46, 92, 138, 184]
# the rule's values at the selected nodes
want = {(a, b, k) for a in AS for b in BS for k in KS}
rule = {}
with open(S + '/irule/PROD/seg_00/G_0_0.txt') as f:
    for line in f:
        q = line.split()
        F, a, b, k = int(q[0]), int(q[1]), int(q[2]), int(q[3])
        if (a, b, k) in want: rule[(F, a, b, k)] = int(q[4])
# node coordinates (exact formulas; the rule's are these rounded to 2^-320)
xi0 = mp.asinh(mp.mpf(-4500)); xie = mp.mpf(-3421) / 500
xi1 = xi0 + (xie - xi0) / NC
v0, v1 = mp.mpf(1) / 2, mp.mpf(1) / 2 + (mp.mpf(7171) / 2000 - mp.mpf(1) / 2) / NR
tl = [-mp.cos(mp.pi * j / PXI) for j in range(PXI + 1)]
tr = [mp.cos(2 * mp.pi * (PV - j) / (2 * PV + 1)) for j in range(PV + 1)]
XI = {a: xi0 + (xi1 - xi0) / 2 * (tl[a] + 1) for a in AS}
V = {b: v0 + (v1 - v0) / 2 * (tr[b] + 1) for b in BS}
X = {k: mp.cos(mp.pi * k / M) for k in KS}
# reference element (1,1): xi-box [-9.169, -7.891], v-box [0.4145, 2.1231]
mx, hx = (mp.mpf('-9.169') + mp.mpf('-7.891')) / 2, (mp.mpf('-7.891') - mp.mpf('-9.169')) / 2
mv, hv = (mp.mpf('0.4145') + mp.mpf('2.1231')) / 2, (mp.mpf('2.1231') - mp.mpf('0.4145')) / 2
C = approx.read_coef(S + '/bsolv/s1A_r/s1A.coef')[0]          # (5, Nt+1, Ns+1, NX, 4)
_, nt1, ns1, nx1, _ = C.shape
def cheb(n, t):
    T = [mp.mpf(1), t]
    for i in range(2, n): T.append(2 * t * T[-1] - T[-2])
    return T[:n]
def A(t): return arb(mp.nstr(t, 70))
Tt = {a: [A(q) for q in cheb(nt1, (XI[a] - mx) / hx)] for a in AS}
Ts = {b: [A(q) for q in cheb(ns1, (V[b] - mv) / hv)] for b in BS}
Xm = arb_mat([[A(q) for q in cheb(nx1, X[k])] for k in KS]).transpose()     # (nx1, len(KS))
out = []
for F in range(5):
    t0 = time.time()
    P = C[F]
    rows = []
    for i in range(nt1):
        for j in range(ns1):
            r = P[i, j]
            rows.append([arb(float(r[l, 0])) + arb(float(r[l, 1])) + arb(float(r[l, 2])) + arb(float(r[l, 3])) for l in range(nx1)])
    Y = arb_mat(rows) * Xm                                       # (nt1*ns1, len(KS))
    worst = (0, None)
    for a in AS:
        for b in BS:
            for kk, k in enumerate(KS):
                s = arb(0)
                for i in range(nt1):
                    si = arb(0)
                    for j in range(ns1): si += Ts[b][j] * Y[i * ns1 + j, kk]
                    s += Tt[a][i] * si
                g = mp.mpf(rule[(F, a, b, k)]) / mp.mpf(2) ** 320
                d = abs(mp.mpf(s.mid().str(60, radius=False)) - g)
                rel = d / max(abs(g), mp.mpf('1e-300'))
                if d > worst[0]: worst = (d, (a, b, k, float(g), float(rel)))
    out.append((F, worst))
    print('field %s: max |rule - reference| = %.3e at (a, b, k, G, rel) = %s  [%.0f s]' % ('RmnWs'[F], float(worst[0]), worst[1], time.time() - t0), flush=True)
