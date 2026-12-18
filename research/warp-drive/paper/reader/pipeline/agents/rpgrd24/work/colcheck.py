"""R-P-GRD24 reader: numerical checks of lem:tl5-hfpi-dir and lem:tl5-hfpi-column (my own script).

Frame F = (E0, E1, f1, f2, f3), k-orthonormal. Each derivative D Phi_Z(F_A) is a vector in R^m; the quadratic forms
act on the direction slot only, so m = 1 gives the extreme ratios (identical blocks).
Checks:
 (1) |D_dg Phi|^2 <= k_gamma P1, attained (generalized eigenvalue = k_gamma), and the bounds along dg~ and alpha E1 + l;
 (2) the column identity (a) on random data (scalars), including the trace identity with H summed over all (M, N);
 (3) Sum_ab |v_ab|^2 <= k_v, and the operator norm bound (b) |X_gamma x| <= k_X |x|;
 (4) (c): max of |X_gamma x|^2 / Sum_Z P1[Phi_Z] (generalized eigenvalue) <= k_dir, k_dir closed form against the
     bisection of SCOPE-D's evaluator (levelD.py lines 250-254) and against the minimum over t found by brute force.
"""
import numpy as np, scipy.linalg as sl
rng = np.random.default_rng(20261204)

def geom():
    c = float(np.exp(rng.uniform(np.log(1e-3), np.log(0.5))))
    kp = float(np.exp(rng.uniform(np.log(1e-3), np.log(1.0))))
    O = float(np.exp(rng.uniform(-3, 3)))
    b = float(rng.normal() * np.exp(rng.uniform(-3, 3))) if rng.random() < 0.8 else 0.0
    ez = float(np.exp(rng.uniform(-3, 3)))
    R = float(np.exp(rng.uniform(-2, 2))); P = float(rng.uniform(-2, 2)); Q = float(rng.uniform(-2, 2))
    ev = R ** 2 * np.array([np.exp(-2 * (P + Q)), np.exp(2 * P), np.exp(2 * Q)])
    U = sl.qr(rng.normal(size=(3, 3)))[0]
    M = U @ np.diag(ev) @ U.T
    # C (3 x 6) with C C^T = M^-1: C = M^(-1/2) W with W (3 x 6) having orthonormal rows
    W = sl.qr(rng.normal(size=(6, 6)))[0][:3, :]
    Mi = np.linalg.inv(M); Mih = sl.sqrtm(Mi).real
    C = Mih @ W
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    return dict(c=c, kp=kp, O=O, b=b, ez=ez, R=R, P=P, Q=Q, M=M, C=C, n=n, lamM=ev.min(),
                trMi=float(np.sum(1 / ev)))

def consts(g):
    c, kp, O, b, ez = g['c'], g['kp'], g['O'], g['b'], g['ez']
    O2 = O * O; T = 2 * np.sqrt(c) * O
    d0 = O * (c - kp) / np.sqrt(c); d1 = O * (c + kp) / np.sqrt(c)
    dpar = kp * b * ez * g['n']                      # components of dg^par in the frame (f_j)
    dg = np.concatenate([[d0, d1], dpar])            # frame components of dg
    dgt = np.array([d1, d0, 0, 0, 0])                # dg~ = dg^1 E0 + dg^0 E1
    kg = 1 + kp / c + kp ** 2 * b ** 2 * ez ** 2 / ((c + kp) * O2)
    kgt = 1 + kp / c
    kE1 = (1 / c + 1 / kp) / (4 * O2)
    kpar = 1 / ((c + kp) * O2)
    k1 = 3 * max(1, kp / c, kp ** 2 * b ** 2 * ez ** 2 / ((c + kp) * O2))
    lamM, trMi = g['lamM'], g['trMi']
    kv = np.dot(dpar, dpar) / lamM + d1 ** 2 * trMi
    kl = np.dot(dpar, dpar) / lamM * kE1 + kgt * trMi
    kT = (kg + kgt) / T ** 2; kR = kg / lamM + kl
    kdir = (kT + kR + np.sqrt((kT - kR) ** 2 + 4 * kgt * kl / T ** 2)) / 2
    m11 = (np.dot(dg, dg) + np.dot(dgt, dgt)) / T ** 2; m22 = np.dot(dg, dg) / lamM + kv
    m12 = np.sqrt(np.dot(dgt, dgt)) * np.sqrt(kv) / T
    kX = np.sqrt(np.linalg.eigvalsh(np.array([[m11, m12], [m12, m22]])).max())
    # SCOPE-D's bisection (levelD.py 250-254), the same quantities
    A0 = kg / T ** 2; a = kgt / T ** 2; B0 = kg / lamM; bb = kl
    lo, hi = 0.0, 1.0
    for _ in range(80):
        m = 0.5 * (lo + hi); up = (A0 + a / m) > (B0 + bb / (1 - m))
        lo, hi = (m, hi) if up else (lo, m)
    m = 0.5 * (lo + hi); kdir_bis = max(A0 + a / m, B0 + bb / (1 - m))
    ts = np.exp(np.linspace(-30, 30, 200001))
    kdir_bf = np.min(np.maximum(kT + ts * a, kR + kl / ts))
    return dict(T=T, d0=d0, d1=d1, dpar=dpar, dg=dg, dgt=dgt, kg=kg, kgt=kgt, kE1=kE1, kpar=kpar, k1=k1, kv=kv, kl=kl,
                kdir=kdir, kdir_bis=kdir_bis, kdir_bf=kdir_bf, kX=kX)

def P1mat(g):
    """P1 as a 5x5 quadratic form in (x(E0), x(E1), x(f1), x(f2), x(f3))."""
    c, kp, O2 = g['c'], g['kp'], g['O'] ** 2
    Pm = np.zeros((5, 5))
    wp = np.array([1, 1, 0, 0, 0.]); wm = np.array([1, -1, 0, 0, 0.])
    Pm += c * O2 * np.outer(wp, wp) + kp * O2 * np.outer(wm, wm)
    Pm[2:, 2:] += (c + kp) * O2 * np.eye(3)
    return Pm

def Xmap(g, k):
    """the linear map x -> X_gamma x, x = (x_T(F_A), x_ab(F_A)) in R^35 (Z = T, then the six K_ab), image R^5."""
    T, dg, dgt = k['T'], k['dg'], k['dgt']; C = g['C']
    L = np.zeros((5, 35))
    L[0, 0:5] = dg / T                                     # (X x)_0 = |T|^-1 x_T(dg)
    for j in range(3):                                     # (X x)_j = sum_ab c^ab_j x_ab(dg), stored at rows 2..4
        for ab in range(6):
            L[2 + j, 5 + 5 * ab: 10 + 5 * ab] += C[j, ab] * dg
    L[1, 0:5] = dgt / T                                    # (X x)_1 = |T|^-1 x_T(dg~) + sum_ab x_ab(v_ab)
    for ab in range(6):
        vab = np.zeros(5)
        vab[1] = np.dot(C[:, ab], k['dpar'])               # sum_j c^ab_j dg^j  (E1 component)
        vab[2:] = -k['d1'] * C[:, ab]                      # - dg^1 sum_j c^ab_j f_j
        L[1, 5 + 5 * ab: 10 + 5 * ab] += vab
    return L

worst = dict(kg_att=0, kg_ratio=0, kgt=0, kal=0, kv=0, kX=0, kdir=0, bis=0, bf=0, ident=0, joint_rel=1, k1=[9, 0])
for it in range(4000):
    g = geom(); k = consts(g); Pm = P1mat(g)
    Pmi_h = np.linalg.inv(sl.sqrtm(Pm).real)
    # (1) directional constants: generalized eigenvalues
    lam = lambda vec: float(np.linalg.eigvalsh(Pmi_h @ np.outer(vec, vec) @ Pmi_h).max())
    r = lam(k['dg']) / k['kg']; worst['kg_ratio'] = max(worst['kg_ratio'], r); worst['kg_att'] = max(worst['kg_att'], abs(r - 1))
    worst['kgt'] = max(worst['kgt'], lam(k['dgt']) / k['kgt'])
    al = rng.normal(); l = rng.normal(size=3)
    vec = np.concatenate([[0, al], l]); worst['kal'] = max(worst['kal'], lam(vec) / (al ** 2 * k['kE1'] + l @ l * k['kpar']))
    worst['k1'][0] = min(worst['k1'][0], k['kg'] / k['k1']); worst['k1'][1] = max(worst['k1'][1], k['kg'] / k['k1'])
    # (3) sum |v_ab|^2 <= k_v, and the operator norm
    C = g['C']; sv = sum(np.dot(C[:, ab], k['dpar']) ** 2 + k['d1'] ** 2 * np.dot(C[:, ab], C[:, ab]) for ab in range(6))
    worst['kv'] = max(worst['kv'], sv / k['kv'])
    L = Xmap(g, k)
    worst['kX'] = max(worst['kX'], np.linalg.norm(L, 2) / k['kX'])
    # (4) the joint generalized eigenvalue against k_dir
    Pbig = sl.block_diag(*([Pm] * 7)); Pbh = np.linalg.inv(sl.sqrtm(Pbig).real)
    lj = float(np.linalg.eigvalsh(Pbh @ L.T @ L @ Pbh).max())
    worst['kdir'] = max(worst['kdir'], lj / k['kdir']); worst['joint_rel'] = min(worst['joint_rel'], lj / k['kdir'])
    worst['bis'] = max(worst['bis'], abs(k['kdir_bis'] / k['kdir'] - 1)); worst['bf'] = max(worst['bf'], abs(k['kdir_bf'] / k['kdir'] - 1))
    # (2) the column identity on random scalar data
    H = rng.normal(size=(5, 5)); H = (H + H.T) / 2 * 0.05
    Cc = rng.normal(size=5); Cc[1] = 0                     # C_(A1) Psi, A != 1
    f, RP = rng.normal(), rng.normal()                     # frak f and 2 R Psi
    yT = rng.normal(size=5); yK = rng.normal(size=(6, 5))  # y_T(F_A), y_ab(F_A)
    X = np.zeros((5, 5))
    for A in range(5):
        X[A, 0] = yT[A] / k['T']
        for j in range(3):
            X[A, 2 + j] = C[j] @ yK[:, A]
    for A in range(5):
        if A != 1:
            X[A, 1] = X[1, A] + Cc[A]
    # (1 + H^11) X11 = f - RP + X00 - sum_j Xjj - sum_{(M,N) != (1,1)} H^MN X_MN
    rest = sum(H[M, N] * X[M, N] for M in range(5) for N in range(5) if (M, N) != (1, 1))
    X[1, 1] = (f - RP + X[0, 0] - sum(X[2 + j, 2 + j] for j in range(3)) - rest) / (1 + H[1, 1])
    lhs = sum(k['dg'][A] * X[A, 1] for A in range(5))
    vabs = [np.concatenate([[0, np.dot(C[:, ab], k['dpar'])], -k['d1'] * C[:, ab]]) for ab in range(6)]
    HX = sum(H[M, N] * X[M, N] for M in range(5) for N in range(5))
    rhs = (yT @ k['dgt']) / k['T'] + sum(yK[ab] @ vabs[ab] for ab in range(6)) + sum(k['dg'][A] * Cc[A] for A in range(5) if A != 1) \
        + k['d1'] * (f - RP - HX)
    worst['ident'] = max(worst['ident'], abs(lhs - rhs) / (1 + abs(lhs)))
    # columns 0 and j
    l0 = sum(k['dg'][A] * X[A, 0] for A in range(5)); r0 = (yT @ k['dg']) / k['T']
    worst['ident'] = max(worst['ident'], abs(l0 - r0) / (1 + abs(l0)))
for kk, vv in worst.items():
    print(kk, vv)
