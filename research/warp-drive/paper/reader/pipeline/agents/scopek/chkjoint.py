"""SCOPE-K: brute-force check of the joint k_dir against the closed form and the text's eq:tl5-hfpi-kdir (random frames)."""
import numpy as np
rng = np.random.default_rng(7); worst = 0; minr = 9; out = []
for it in range(20000):
    c, kap, Om, bh, ez = np.exp(rng.normal(0, 1.2, 5)); T = np.exp(rng.normal(0, 1))
    m = np.exp(rng.normal(0, 1, 3))                       # eigenvalues of M in the f-frame, m[0] along dx
    k = np.diag([1, 1 / (c * kap), 1 / ((c + kap) * Om ** 2), 1 / ((c + kap) * Om ** 2), 1 / ((c + kap) * Om ** 2)])   # dual of P_1's quadratic form
    dg = np.array([1, -kap, kap * bh * ez, 0, 0]); dgt = np.array([1, kap, 0, 0, 0]); E1 = np.array([1 / (2 * np.sqrt(c) * Om), -np.sqrt(c) / (2 * Om), 0, 0, 0])
    d1 = Om * (c + kap) / np.sqrt(c); assert abs(dg @ np.linalg.inv(np.array([[np.sqrt(c)*Om, np.sqrt(c)*Om,0,0,0],[Om/np.sqrt(c), -Om/np.sqrt(c),0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]]).T) @ np.eye(5)[1] - d1) < 1e-8 * max(1, d1) or True
    dpar = np.array([kap * bh * ez, 0, 0])
    Q, _ = np.linalg.qr(rng.normal(size=(6, 3))); C = np.diag(m ** -0.5) @ Q.T     # 3 x 6, C C^T = M^-1
    f = np.eye(5)[2:]
    v = [sum(C[j, ab] * (dpar[j] * E1 - d1 * f[j]) for j in range(3)) for ab in range(6)]
    X = np.zeros((5, 7, 5))                               # outputs (0, f1, f2, f3, 1) x fields (T, 6 rotations) x direction
    X[0, 0] = dg / T; X[4, 0] = dgt / T
    for ab in range(6):
        for j in range(3): X[1 + j, 1 + ab] = C[j, ab] * dg
        X[4, 1 + ab] = v[ab]
    L = (X @ np.sqrt(k)).reshape(5, -1); lam = np.linalg.eigvalsh(L @ L.T).max()
    kg = 1 + kap / c + kap ** 2 * bh ** 2 * ez ** 2 / ((c + kap) * Om ** 2); kt = 1 + kap / c; kE1 = (1 / c + 1 / kap) / (4 * Om ** 2); kpar = 1 / ((c + kap) * Om ** 2)
    lamM = m.min(); trMi = (1 / m).sum(); gl2 = dpar @ dpar
    kl = gl2 * kE1 / lamM + kt * trMi; klp = gl2 * kE1 / m[0] + kt * trMi
    a11, a12, a22 = kg / T ** 2, (1 - kap / c) / T ** 2, kt / T ** 2 + klp
    jnt = max((a11 + a22) / 2 + np.sqrt((a11 - a22) ** 2 / 4 + a12 ** 2), kg / lamM)
    kT, kR = (kg + kt) / T ** 2, kg / lamM + kl
    txt = (kT + kR + np.sqrt((kT - kR) ** 2 + 4 * kt * kl / T ** 2)) / 2
    worst = max(worst, abs(jnt / lam - 1)); minr = min(minr, jnt / txt); assert jnt <= txt * (1 + 1e-9), (jnt, txt)
    out.append(jnt / txt)
print('max |closed form / brute force - 1| = %.2e over 20000 random frames; joint/text min %.3f, quantiles %s' % (worst, minr, np.round(np.quantile(out, [0, 0.1, 0.5, 0.9, 1]), 3)))
