"""All eight residual components f_ab at all 16,128 points of G, for the printed approximant of each kind, by a
GENERIC five-dimensional Ricci computation (Christoffel symbols from the metric jets), independent of the closed forms
eq:tl5-components / eq:tl5-derivatives / eq:tl5-chain of the edition.

Coordinates (t, sigma, x, phi1, phi2).  du = U(t) dt with U = a h_xi cosh(xi), xi = xi_a + (t+1) h_xi; dv = (21/40) dsigma.
g = -4 Om2 du dv + e2z (dx - b du)^2 + e2A dphi1^2 + e2B dphi2^2   (eq:tl5-metric).
Frame (def:tl5-residual): l = d_v, nhat = (d_u + b d_x)/(2 Om2), e_x = e^-zeta d_x, e_1 = e^-A d_phi1, e_2 = e^-B d_phi2;
f_ab = rho Ric(e_a, e_b), rho = R^4/sqrt(72).
Float64, vectorised.  Compares with the table of sec:tab-d-points.
"""
import pickle, sys, re
import numpy as np

C = pickle.load(open(sys.argv[1], "rb"))
TAB = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md"

# ---- grid
tq = np.array([(2 * p - 23) / 24 for p in range(24)])
d0 = 1 - np.cos(np.pi / 32)
dk = [d0 * 1.5 ** k for k in range(10)] + [0.25]
xs = np.array([-1 + (dk[k] + dk[k + 1]) / 2 for k in range(10)] + [-0.75 + (2 * r + 1) * 3 / 32 for r in range(8)]
              + [1 - (dk[k + 1] + dk[k]) / 2 for k in range(9, -1, -1)])
assert np.all(np.diff(xs) > 0) and len(xs) == 28

def chebmat(n, pts):
    """B[a][p, i] = T_i^(a)(pts[p]), a = 0, 1, 2."""
    m = len(pts)
    T = np.zeros((m, n + 1)); D = np.zeros((m, n + 1)); DD = np.zeros((m, n + 1))
    T[:, 0] = 1; T[:, 1] = pts; D[:, 1] = 1
    for k in range(1, n):
        T[:, k + 1] = 2 * pts * T[:, k] - T[:, k - 1]
        D[:, k + 1] = 2 * T[:, k] + 2 * pts * D[:, k] - D[:, k - 1]
        DD[:, k + 1] = 4 * D[:, k] + 2 * pts * DD[:, k] - DD[:, k - 1]
    return [T, D, DD]

Bt = chebmat(24, tq); Bs = chebmat(30, tq); Bx = chebmat(15, xs)
# monomial index of jets: 0:1 1:t 2:s 3:x 4:tt 5:ts 6:tx 7:ss 8:sx 9:xx ; Taylor coefficients f_alpha = d^alpha f / alpha!
MULTI = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
FACT = [1, 1, 1, 1, 2, 1, 1, 2, 1, 2]
SHAPE = (24, 24, 28)

def field_jet(kind, F):
    co = np.array(C[kind][F], dtype=np.float64) * 1e-18
    J = np.zeros((10,) + SHAPE)
    for idx, (a, b, c) in enumerate(MULTI):
        J[idx] = np.einsum('ijk,pi,qj,rk->pqr', co, Bt[a], Bs[b], Bx[c], optimize=True) / FACT[idx]
    return J

def jmul(A, B):
    Cc = np.zeros(np.broadcast_shapes(A.shape, B.shape))
    Cc[0] = A[0] * B[0]
    for i in (1, 2, 3):
        Cc[i] = A[0] * B[i] + A[i] * B[0]
    sq = {1: 4, 2: 7, 3: 9}
    mix = {(1, 2): 5, (1, 3): 6, (2, 3): 8}
    for i, ii in sq.items():
        Cc[ii] = A[0] * B[ii] + A[ii] * B[0] + A[i] * B[i]
    for (i, j), ij in mix.items():
        Cc[ij] = A[0] * B[ij] + A[ij] * B[0] + A[i] * B[j] + A[j] * B[i]
    return Cc

def jfun(A, f0, f1, f2):
    """f(A) for f with f(a0)=f0, f'(a0)=f1, f''(a0)=f2 (arrays)."""
    nu = A.copy(); nu[0] = 0
    nu2 = jmul(nu, nu)
    out = f1 * nu + 0.5 * f2 * nu2
    out[0] = f0
    return out

def jexp(A):
    e = np.exp(A[0]); return jfun(A, e, e, e)

def jrecip(A):
    a = A[0]; return jfun(A, 1 / a, -1 / a ** 2, 2 / a ** 3)

def jcosh(A):
    return jfun(A, np.cosh(A[0]), np.sinh(A[0]), np.cosh(A[0]))

def jconst(c):
    J = np.zeros((10,) + SHAPE); J[0] = c; return J

def jscale(A, c):
    return A * c

def residuals(kind):
    R, m, n, W, s = (field_jet(kind, F) for F in "RmnW s".replace(" ", ""))
    tj = jconst(tq[:, None, None] * np.ones(SHAPE)); tj[1] = 1
    xj = jconst(xs[None, None, :] * np.ones(SHAPE)); xj[3] = 1
    one = jconst(1.0)
    a = 1 / 500; xa = -np.arcsinh(1500); xb = -np.arcsinh(50); h = (xb - xa) / 2
    xi = jscale(tj + one, h) + jconst(xa)
    U = jscale(jcosh(xi), a * h)
    V = 21 / 40
    opx = one + xj; omx = one - xj
    S = jscale(jmul(opx, m) + jmul(omx, n), 1 / 3)
    P = jscale(jscale(jmul(opx, m), 2) - jmul(omx, n), 1 / 3)
    Q = jscale(jscale(jmul(omx, n), 2) - jmul(opx, m), 1 / 3)
    R2 = jmul(R, R)
    w = jmul(opx, omx)
    e2z = jmul(jmul(R2, jexp(jscale(S, -2))), jrecip(jscale(w, 4)))
    e2A = jscale(jmul(jmul(R2, opx), jexp(jscale(P, 2))), 0.5)
    e2B = jscale(jmul(jmul(R2, omx), jexp(jscale(Q, 2))), 0.5)
    Om2 = jexp(jscale(W, 2))
    b = jmul(w, s)
    # metric jets g[mu][nu]
    Z = jconst(0.0)
    g = [[Z for _ in range(5)] for _ in range(5)]
    g[0][1] = g[1][0] = jscale(jmul(Om2, U), -2 * V)
    g[0][0] = jmul(jmul(e2z, jmul(b, b)), jmul(U, U))
    g[0][2] = g[2][0] = jscale(jmul(jmul(e2z, b), U), -1)
    g[2][2] = e2z
    g[3][3] = e2A
    g[4][4] = e2B
    N = int(np.prod(SHAPE))
    G0 = np.zeros((N, 5, 5)); G1 = np.zeros((N, 3, 5, 5)); G2 = np.zeros((N, 3, 3, 5, 5))
    sq = {0: 4, 1: 7, 2: 9}; mix = {(0, 1): 5, (0, 2): 6, (1, 2): 8}
    for mu in range(5):
        for nu in range(5):
            J = g[mu][nu].reshape(10, N)
            G0[:, mu, nu] = J[0]
            for d in range(3):
                G1[:, d, mu, nu] = J[1 + d]
                G2[:, d, d, mu, nu] = 2 * J[sq[d]]
            for (d, e), idx in mix.items():
                G2[:, d, e, mu, nu] = J[idx]; G2[:, e, d, mu, nu] = J[idx]
    Gi = np.linalg.inv(G0)
    # dg_{c d e} with derivative index padded to 5 (d/dphi = 0)
    dg = np.zeros((N, 5, 5, 5)); dg[:, :3] = G1            # dg[n, e, a, b] = d_e g_ab
    ddg = np.zeros((N, 5, 5, 5, 5)); ddg[:, :3, :3] = G2   # ddg[n, e, f, a, b] = d_e d_f g_ab
    # Christoffel of the first kind: Gam1[n, d, b, c] = 1/2 (d_b g_dc + d_c g_db - d_d g_bc)
    Gam1 = 0.5 * (np.einsum('nbdc->ndbc', dg) + np.einsum('ncdb->ndbc', dg) - dg)
    Gam = np.einsum('nad,ndbc->nabc', Gi, Gam1)
    # d_e Gam1[d,b,c] = 1/2 (d_e d_b g_dc + d_e d_c g_db - d_e d_d g_bc)
    dGam1 = 0.5 * (np.einsum('nebdc->nedbc', ddg) + np.einsum('necdb->nedbc', ddg) - ddg)
    dGi = -np.einsum('nap,nepq,nqd->nead', Gi, dg, Gi)
    dGam = np.einsum('nead,ndbc->neabc', dGi, Gam1) + np.einsum('nad,nedbc->neabc', Gi, dGam1)  # d_e Gam^a_bc
    # Ric_bc = d_a Gam^a_bc - d_c Gam^a_ba + Gam^a_ad Gam^d_bc - Gam^a_cd Gam^d_ba
    Ric = (np.einsum('naabc->nbc', dGam) - np.einsum('ncaba->nbc', dGam)
           + np.einsum('naad,ndbc->nbc', Gam, Gam) - np.einsum('nacd,ndba->nbc', Gam, Gam))
    # frame
    R0 = R[0].reshape(N); Om = Om2[0].reshape(N); U0 = U[0].reshape(N); b0 = b[0].reshape(N)
    ez = np.sqrt(e2z[0].reshape(N)); eA = e2A[0].reshape(N); eB = e2B[0].reshape(N)
    rho = R0 ** 4 / np.sqrt(72)
    l = np.zeros((N, 5)); l[:, 1] = 1 / V
    Y = np.zeros((N, 5)); Y[:, 0] = 1 / U0; Y[:, 2] = b0
    ex = np.zeros((N, 5)); ex[:, 2] = 1
    def ric(Xa, Xb): return np.einsum('na,nab,nb->n', Xa, Ric, Xb)
    out = {
        'll': rho * ric(l, l),
        'ln': rho * ric(l, Y) / (2 * Om),
        'nn': rho * ric(Y, Y) / (4 * Om ** 2),
        'lx': rho * ric(l, ex) / ez,
        'nx': rho * ric(Y, ex) / (2 * Om) / ez,
        'xx': rho * ric(ex, ex) / ez ** 2,
        '11': rho * Ric[:, 3, 3] / eA,
        '22': rho * Ric[:, 4, 4] / eB,
    }
    # sanity: off-frame components that must vanish
    van = max(np.abs(Ric[:, 0, 3]).max(), np.abs(Ric[:, 1, 4]).max(), np.abs(Ric[:, 3, 4]).max(), np.abs(Ric[:, 2, 3]).max())
    return {k: v.reshape(SHAPE) for k, v in out.items()}, van

def table(kind):
    lines = open(TAB, encoding="utf-8").read().split("\n")
    a = 10333 if kind == "first" else 10912
    T = np.zeros(SHAPE, dtype=int)
    cnt = 0
    for L in lines[a:a + 600]:
        mm = re.match(r"^\s*(\d+)\s+(\d+):\s+(.*)$", L)
        if mm:
            p, q = int(mm.group(1)), int(mm.group(2)); vals = [int(z) for z in mm.group(3).split()]
            assert len(vals) == 28
            T[p, q] = vals; cnt += 1
            if cnt == 576: break
    assert cnt == 576
    return T

if __name__ == "__main__":
    import json
    res = {}
    for kind, u in (("first", 1e-5), ("second", 1e-7)):
        f, van = residuals(kind)
        M = np.max(np.stack([np.abs(v) for v in f.values()]), axis=0)
        T = table(kind)
        print("== %s kind ==  (max |Ric| on components that must vanish: %.2e)" % (kind, van))
        idx = np.unravel_index(np.argmax(M), SHAPE)
        print("  max over G of max_ab |f_ab| = %.9e at (p,q,r) = %s, component %s" %
              (M[idx], idx, max(f, key=lambda k: abs(f[k][idx]))))
        print("  f_ll there = %.12e" % f['ll'][idx])
        others = max(abs(f[k][idx]) for k in f if k != 'll')
        print("  other seven components there: max |.| = %.4e" % others)
        M2 = M.copy(); M2[idx] = 0
        idx2 = np.unravel_index(np.argmax(M2), SHAPE)
        print("  second largest point: %.9e at %s (%s)" % (M2[idx2], idx2, max(f, key=lambda k: abs(f[k][idx2]))))
        # compare with the table: computed <= entry*u everywhere?
        viol = M > T * u
        print("  points where computed max_ab|f_ab| exceeds the table entry * u: %d" % viol.sum())
        print("  table: max entry %d at %s; max of the others %d" % (T.max(), np.unravel_index(np.argmax(T), SHAPE),
              np.sort(T.ravel())[-2]))
        ceil_entry = np.ceil(M / u - 1e-9).astype(int)
        slack = T - ceil_entry
        print("  table entry - ceil(computed/u): min %d, max %d" % (slack.min(), slack.max()))
        # per component maxima over G
        for k in f:
            ii = np.unravel_index(np.argmax(np.abs(f[k])), SHAPE)
            print("    %s: max |f| = %.5e at %s" % (k, abs(f[k][ii]), ii))
        np.save("f_%s.npy" % kind, np.stack([f[k] for k in ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']]))
