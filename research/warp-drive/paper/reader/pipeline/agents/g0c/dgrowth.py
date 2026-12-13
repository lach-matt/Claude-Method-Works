"""G0c (computed): growth of the Lie derivatives of the deformation tensors pi^Z along the commutation fields, on the
provisional approximants of G0/G0b.  Exact: L_T^s pi^Z (T = d_v + c(d_u + b d_x); jets in (u, v, x), pi^E at fixed
phases; L_T has no phi-component, so it acts within a fixed phase).  Proxy for the rotations: d_theta^s of the frame
components, d_theta = -2 sqrt(1-x^2) d_x (E_13 at phi = 0).  usage: dgrowth.py APPROX.npz TAG NJ nt ns nx"""
import sys, time, numpy as np
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA, geom as Gm, lemmaF as LF, lvl3b
from jets import Jet

src, tag, NJ = sys.argv[1], sys.argv[2], int(sys.argv[3])
nt, ns, nx = [int(a) for a in sys.argv[4:7]]
t0 = time.time()
Z = np.load(src); ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
tg, sg, xg = EA.nodes(nt), EA.nodes(ns), EA.gauss(nx)
F, U, V, X = S.approx_from_cheb({k: Z[k] for k in Z.files}, ch, tg, sg, xg, NJ)
Xj = Jet.var(2, X, NJ)
gj, bj, E2Wj = Gm.metric_jets(F, Xj, NJ)
cj = LF.c_jet(U, NJ)
print('[%s] jets order %d on %d nodes: %.0f s' % (tag, NJ, U.size, time.time() - t0), flush=True)
npts = U.size

def gget(A, a, b):
    return A.get((min(a, b), max(a, b)))

def lie_T(A, Tc):
    """(L_T A)_{mn} = T^r d_r A_mn + A_rn d_m T^r + A_mr d_n T^r, T^r for r in (0, 1, 2) (T^1 = 1 constant)"""
    out = {}
    order = next(iter(A.values())).N
    for m in range(5):
        for n in range(m, 5):
            acc = None
            amn = gget(A, m, n)
            if amn is not None:
                for r in range(3):
                    t = amn.d(r) * (Tc[r].trunc(order - 1) if r != 1 else 1.0)
                    acc = t if acc is None else acc + t
            for (a, b) in ((m, n), (n, m)):
                if a > 2:
                    continue
                for r in (0, 2):
                    arb = gget(A, r, b)
                    if arb is None:
                        continue
                    t = arb.trunc(order - 1) * Tc[r].d(a).trunc(order - 1)
                    acc = t if acc is None else acc + t
            if acc is not None:
                out[(m, n)] = acc
    return out

def framenorm(A, E):
    M = np.zeros((npts, 5, 5))
    for (m, n), J in A.items():
        v0 = J.val.ravel(); M[:, m, n] = v0; M[:, n, m] = v0
    f = np.einsum('pab,pAa,pBb->pAB', M, E, E)
    return np.sqrt(np.sum(f ** 2, axis=(1, 2)))

# frame (values) and frame jets
G0v = np.zeros((npts, 5, 5))
for (m, n), J in gj.items():
    G0v[:, m, n] = G0v[:, n, m] = J.val.ravel()
E, nX = Gm.frame(G0v, cj.val.ravel(), bj.val.ravel(), E2Wj.val.ravel())
nXj = (cj * E2Wj).sqrt() * 2
inv = nXj.recip()
Ej = {0: {0: cj * inv, 1: inv, 2: cj * bj * inv}, 1: {0: -1 * cj * inv, 1: inv, 2: -1 * cj * bj * inv},
      2: {2: gj[(2, 2)].sqrt().recip()}, 3: {3: gj[(3, 3)].sqrt().recip()}, 4: {4: gj[(4, 4)].sqrt().recip()}}

def frame_jets(A):
    out = {}
    order = next(iter(A.values())).N
    for Aa in range(5):
        for Bb in range(Aa, 5):
            acc = None
            for mu, ea in Ej[Aa].items():
                for nu, eb in Ej[Bb].items():
                    amn = gget(A, mu, nu)
                    if amn is None:
                        continue
                    t = ea.trunc(order) * eb.trunc(order) * amn
                    acc = t if acc is None else acc + t
            if acc is not None:
                out[(Aa, Bb)] = acc
    return out

def dtheta(J, w):
    return J.d(2) * w.trunc(J.N - 1)

def fnorm_comp(C):
    s = np.zeros(npts)
    for (a, b), J in C.items():
        s += J.val.ravel() ** 2 * (1 if a == b else 2)
    return np.sqrt(s)

one = Jet.const(np.ones(U.shape), NJ)
Tc = {0: cj, 1: one, 2: cj * bj}
fields = {'T': lvl3b.pi_jets(gj, [cj, one, cj * bj, None, None], None, NJ)}
h = np.pi / 2
for name in ('13', '14', '23', '24'):
    for ip, (p1, p2) in enumerate(((0.0, 0.0), (np.pi / 4, np.pi / 4))):
        Zc = [None, None] + lvl3b.E_comp_jets(name, Xj, p1, p2, NJ)
        d3 = [None, None] + lvl3b.E_comp_jets(name, Xj, p1 + h, p2, NJ)
        d4 = [None, None] + lvl3b.E_comp_jets(name, Xj, p1, p2 + h, NJ)
        fields['E%s_%d' % (name, ip)] = lvl3b.pi_jets(gj, Zc, {3: d3, 4: d4}, NJ)
print('[%s] pi jets %.0f s' % (tag, time.time() - t0), flush=True)
wth = -2 * (1 - Xj * Xj).sqrt()
S_MAX = NJ - 1
gT = {k: np.zeros((S_MAX + 1, npts)) for k in fields}
gK = {k: np.zeros((S_MAX + 1, npts)) for k in fields}
for k, A in fields.items():
    B = A
    for s in range(S_MAX + 1):
        gT[k][s] = framenorm(B, E)
        if s < S_MAX:
            B = lie_T(B, Tc)
    C = frame_jets(A)
    for s in range(S_MAX + 1):
        gK[k][s] = fnorm_comp(C)
        if s < S_MAX:
            C = {kk: dtheta(J, wth) for kk, J in C.items()}
    print('[%s] %s done %.0f s' % (tag, k, time.time() - t0), flush=True)
# quadrature over the four E fields, max over the two phases; and T separately
def quadE(g):
    q = [np.sqrt(sum(g['E%s_%d' % (n, ip)] ** 2 for n in ('13', '14', '23', '24'))) for ip in (0, 1)]
    return np.maximum(q[0], q[1])
out = dict(gT_T=gT['T'], gK_T=gK['T'], gT_E=quadE(gT), gK_E=quadE(gK), U=U, V=V, X=X, tg=tg, sg=sg, xg=xg)
np.savez('growth_%s.npz' % tag, **out)
def summ(name, g):
    print('[%s] %s: s, max, median(|.| > 1e-12 nodes) and max ratio:' % (tag, name))
    for s in range(S_MAX + 1):
        r = g[s] / np.maximum(g[s - 1], 1e-300) if s else np.ones(npts)
        print('   s=%d  max %.3e  median %.3e   ratio at argmax %.2f  median ratio %.2f' % (s, g[s].max(), np.median(g[s]), r[np.argmax(g[s])], np.median(r)))
for nm in ('gT_T', 'gT_E', 'gK_T', 'gK_E'):
    summ(nm, out[nm])
print('[%s] total %.0f s' % (tag, time.time() - t0))
