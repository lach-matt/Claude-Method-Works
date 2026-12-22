"""Second reader, RR33-m1: an independent, fully nonlinear check of the sign of the momentum charge.

Method (independent of RR33/checks/*.py, which linearise symbolically):
  * build the Myers-Perry metric in Kerr-Schild form exactly as the edition defines it (Ch. 30, Definition
    "Myers-Perry in Kerr-Schild form"), numerically, at FINITE parameters;
  * pull it back by P_p(y) = Lambda_w y + (0, c), Lambda_w = exp(sum w_k B_k), B_k the matrix of Z_k = x^k d_t + t d_k;
  * take the data (g, K) on {y0 = 0} with K_ij = (1/(2N))(d_t g_ij - D_i b_j - D_j b_i) exactly (no linearisation),
    first derivatives by complex-step differentiation (exact to rounding);
  * integrate the flux b_X of the chapter over a large sphere S_R by a product Gauss rule on S^3.
Then the ADM 4-momentum of the boosted hole must satisfy P/E = velocity of the hole.  The hole sits at x = 0, i.e. at
y with spatial part of Lambda_w y + (0,c) equal to 0; its velocity in y is -tanh|w| w/|w|.  So
  Q_(e_l)/Q_(e0) -> -tanh|w| w_l/|w|   iff   momentum = +Q_(e_l)/16pi (energy = Q_(e0)/16pi > 0);
  Q_(e'_l)/Q_(e0) -> position of the hole at y0 = 0;
  Q_(e_ab)/16pi   -> the angular momentum about the Killing field W_ab x; for A = a W_12 it should be -(pi m/4) a,
                     i.e. the hole turns along x1 d2 - x2 d1 = -W_12 x (frame dragging check printed too).
Control: the same run with the sign of K flipped (K = -nabla n convention) must give the opposite ratio, so the check
can fail.
"""
import sys
import numpy as np

m = 1.0


def mp_G(x, A):
    """Myers-Perry Kerr-Schild metric G_{mu nu}(x) (t-independent), x: (...,4) complex array allowed."""
    A = np.asarray(A, dtype=float)
    s = -0.5 * np.trace(A @ A)
    p = A[0, 1] * A[2, 3] - A[0, 2] * A[1, 3] + A[0, 3] * A[1, 2]
    x2 = np.sum(x * x, axis=-1)
    Ax = x @ A.T
    Ax2 = np.sum(Ax * Ax, axis=-1)
    disc = (x2 - s) ** 2 - 4 * (p ** 2 - s * x2 + Ax2)
    r2 = 0.5 * (x2 - s + np.sqrt(disc))
    r = np.sqrt(r2)
    Pi = r2 ** 2 + s * r2 + p ** 2
    I = np.eye(4)
    A2 = A @ A
    # M = (r^2 + s) I + A^2 ; coefficient vector of l_A = M (r I + A) x / Pi
    rIx = r[..., None] * x + Ax                      # (rI + A) x
    Mv = (r2 + s)[..., None] * rIx + rIx @ A2.T      # M (rI + A) x
    lvec = Mv / Pi[..., None]
    Mx = (r2 + s)[..., None] * x + x @ A2.T          # M x
    MMx = (r2 + s)[..., None] * Mx + Mx @ A2.T       # M^2 x
    FA = 1 + np.sum(x * (MMx @ A2.T), axis=-1) / Pi ** 2   # x^T A^2 M^2 x / Pi^2 (A^2, M commute)
    H = m * r2 / (Pi * FA)
    k = np.concatenate([np.ones(x.shape[:-1] + (1,), dtype=x.dtype), lvec], axis=-1)
    eta = np.diag([-1.0, 1, 1, 1, 1])
    return eta + H[..., None, None] * k[..., :, None] * k[..., None, :]


def boost(w):
    w = np.asarray(w, float)
    B = np.zeros((5, 5))
    for kk in range(4):
        B[0, kk + 1] += w[kk]
        B[kk + 1, 0] += w[kk]
    # matrix exponential by series (B small)
    L = np.eye(5)
    term = np.eye(5)
    for n in range(1, 40):
        term = term @ B / n
        L = L + term
    return L


def data(y, A, w, c, ksign=+1):
    """Data (g, dg, b, db, dtg, g00) of P_p^* G on {y0=0} at spatial points y (...,4)."""
    L = boost(w)
    Y = np.concatenate([np.zeros(y.shape[:-1] + (1,)), y], axis=-1)
    X = Y @ L.T + np.concatenate([[0.0], c])
    x = X[..., 1:]
    G = mp_G(x.astype(complex), A).real
    # dG/dx^k by complex step (G is t-independent)
    hstep = 1e-30
    dG = np.zeros(x.shape[:-1] + (4, 5, 5))
    for kk in range(4):
        xc = x.astype(complex)
        xc[..., kk] += 1j * hstep
        dG[..., kk, :, :] = mp_G(xc, A).imag / hstep
    # pulled back metric and its y-derivatives: gp = L^T G L ; d_{y^mu} gp = L^T (sum_k L^k_mu dG_k) L
    gp = np.einsum('am,...ab,bn->...mn', L, G, L)
    dgp = np.zeros(y.shape[:-1] + (5, 5, 5))  # [mu, alpha, beta] derivative index first
    for mu in range(5):
        dx = sum(L[kk + 1, mu] * dG[..., kk, :, :] for kk in range(4))
        dgp[..., mu, :, :] = np.einsum('am,...ab,bn->...mn', L, dx, L)
    g = gp[..., 1:, 1:]
    b = gp[..., 0, 1:]
    g00 = gp[..., 0, 0]
    dg = dgp[..., 1:, 1:, 1:]          # d_k g_ij  [k, i, j]
    db = dgp[..., 1:, 0, 1:]           # d_k b_j   [k, j]
    dtg = dgp[..., 0, 1:, 1:]          # d_t g_ij
    ginv = np.linalg.inv(g)
    N = np.sqrt(-g00 + np.einsum('...i,...ij,...j->...', b, ginv, b))
    # Christoffel Gamma^l_ij of g
    Gam_low = 0.5 * (np.einsum('...ilj->...lij', dg) + np.einsum('...jli->...lij', dg) - dg)  # [l,i,j]: Gamma_{l ij}
    # careful: Gamma_{l ij} = 1/2 (d_i g_lj + d_j g_li - d_l g_ij); dg[k,i,j] = d_k g_ij
    Gam_low = 0.5 * (np.einsum('...ilj->...lij', dg) + np.einsum('...jli->...lij', dg) - dg)
    Gam = np.einsum('...kl,...lij->...kij', ginv, Gam_low)
    Db = np.einsum('...ij->...ij', db) - np.einsum('...kij,...k->...ij', Gam, b)  # D_i b_j, db[i, j] = d_i b_j
    K = ksign * (dtg - Db - np.swapaxes(Db, -1, -2)) / (2 * N[..., None, None])
    return g, dg, K


def gauss_sphere(nchi, nth, nph):
    a, wa = np.polynomial.legendre.leggauss(nchi)
    chi = (a + 1) * np.pi / 2
    wchi = wa * np.pi / 2 * np.sin(chi) ** 2
    b_, wb = np.polynomial.legendre.leggauss(nth)
    th = (b_ + 1) * np.pi / 2
    wth = wb * np.pi / 2 * np.sin(th)
    ph = np.arange(nph) * 2 * np.pi / nph
    wph = np.full(nph, 2 * np.pi / nph)
    C, T, F = np.meshgrid(chi, th, ph, indexing='ij')
    Wt = (wchi[:, None, None] * wth[None, :, None] * wph[None, None, :]).ravel()
    om = np.stack([np.cos(C), np.sin(C) * np.cos(T), np.sin(C) * np.sin(T) * np.cos(F),
                   np.sin(C) * np.sin(T) * np.sin(F)], axis=-1).reshape(-1, 4)
    return om, Wt


def Wab(a, b):
    M = np.zeros((4, 4))
    M[a, b] = 1
    M[b, a] = -1
    return M


def charges(R, A, w, c, ksign=+1, n=(28, 28, 56)):
    om, Wt = gauss_sphere(*n)
    assert abs(Wt.sum() - 2 * np.pi ** 2) < 1e-10
    y = R * om
    g, dg, K = data(y, A, w, c, ksign)
    nu = om
    dS = Wt * R ** 3
    h = g - np.eye(4)
    divh = np.einsum('...jij->...i', dg)          # d_j h_ij  (dg[k,i,j], k=j)
    dtrh = np.einsum('...ijj->...i', dg)          # d_i tr h
    trh = np.einsum('...ii->...', h)
    trK = np.einsum('...ii->...', K)
    out = {}

    def flux(Yv, Nf, dN):
        term = Nf[:, None] * (divh - dtrh) - (np.einsum('...j,...ij->...i', dN, h) - dN * trh[:, None])
        term = term - 2 * (np.einsum('...j,...ij->...i', Yv, K) - Yv * trK[:, None])
        return np.sum(np.einsum('...i,...i->...', term, nu) * dS)

    zeros = np.zeros((y.shape[0], 4))
    one = np.ones(y.shape[0])
    out['e0'] = flux(zeros, one, zeros)
    for l in range(4):
        Yv = zeros.copy()
        Yv[:, l] = 1
        out[f'e_{l+1}'] = flux(Yv, 0 * one, zeros)
    for (a, b) in [(0, 1), (2, 3), (0, 2)]:
        Yv = y @ Wab(a, b).T
        out[f'e_{a+1}{b+1}'] = flux(Yv, 0 * one, zeros)
    for l in range(4):
        dN = zeros.copy()
        dN[:, l] = 1
        out[f"e'_{l+1}"] = flux(zeros, y[:, l], dN)
    return out


if __name__ == '__main__':
    E = 3 * np.pi * m / 8
    print('E = 3 pi m/8 =', E, '  16 pi E = 6 pi^2 m =', 6 * np.pi ** 2 * m)
    for R in (60.0, 120.0):
        for wv in (0.3, -0.5):
            w = np.array([wv, 0, 0, 0.0])
            q = charges(R, np.zeros((4, 4)), w, np.zeros(4))
            qf = charges(R, np.zeros((4, 4)), w, np.zeros(4), ksign=-1)
            print(f'R={R:6.1f} w1={wv:+.2f}: Q_e0/16pi={q["e0"]/16/np.pi:.6f} (E cosh w={E*np.cosh(wv):.6f}); '
                  f'Q_e1/Q_e0={q["e_1"]/q["e0"]:+.6f}  hole velocity -tanh w={-np.tanh(wv):+.6f}; '
                  f'Q_e2..4={q["e_2"]:+.1e},{q["e_3"]:+.1e},{q["e_4"]:+.1e}; '
                  f'[control K->-K: Q_e1/Q_e0={qf["e_1"]/qf["e0"]:+.6f}]')
    # a boost in a general direction
    w = np.array([0.2, -0.1, 0.25, 0.05])
    q = charges(120.0, np.zeros((4, 4)), w, np.zeros(4))
    v = -np.tanh(np.linalg.norm(w)) * w / np.linalg.norm(w)
    print('general w:', w, ' (Q_el/Q_e0)_l =', np.round([q[f'e_{l+1}'] / q['e0'] for l in range(4)], 6),
          ' velocity =', np.round(v, 6))
    # translation: centre of mass
    c = np.array([3.0, -2.0, 0.5, 1.0])
    q = charges(120.0, np.zeros((4, 4)), np.zeros(4), c)
    print("translation c =", c, " Q_e'l/Q_e0 =", np.round([q[f"e'_{l+1}"] / q['e0'] for l in range(4)], 6))
    # rotation A = a W_12 (finite a), angular momentum charge, and frame dragging
    for a in (0.2, 0.4):
        A = a * Wab(0, 1)
        q = charges(120.0, A, np.zeros(4), np.zeros(4))
        print(f'A = {a} W_12: Q_e12/16pi = {q["e_12"]/16/np.pi:+.6f}  -(pi m/4) a = {-np.pi*m*a/4:+.6f};  '
              f'Q_e34 = {q["e_34"]:+.1e}, Q_e13 = {q["e_13"]:+.1e}; Q_e0/16pi = {q["e0"]/16/np.pi:.6f}')
        # frame dragging: shift b = G_{0i}; on the x1 axis, b_2 = G_02 at x = (R,0,0,0)
        Gm = mp_G(np.array([[120.0, 0, 0, 0]]), A)[0]
        print(f'   shift at x=(120,0,0,0): b_1={Gm[0,1]:+.3e}, b_2={Gm[0,2]:+.3e} '
              f'(b_2 < 0 there means g_(t psi) < 0, psi the angle of x1 d2 - x2 d1)')
