"""SCOPE-D spot checks (computed): (1) the column of dg of the recovery, with column 1 through the trace; (2) sum |v_ab|^2;
(3) the directional constants against P_1; (4) the per-family bound of |L_g(u)|^2 with the weights theta."""
import numpy as np
rng = np.random.default_rng(7)
worst = {}
def upd(k, v): worst[k] = max(worst.get(k, -np.inf), v)
for trial in range(3000):
    d = int(rng.integers(1, 4))                         # each 'entry' is a vector of R^d (a symmetric 2-tensor's components)
    T = np.exp(rng.normal(0, 1)); G = rng.normal(size=(3, 6)) * np.exp(rng.normal(0, 1, (3, 1)))
    M = G @ G.T; Cm = np.linalg.solve(M, G)              # c^ab_j = sum_l (M^-1)_jl G_(l,ab)
    lamM = np.linalg.eigvalsh(M).min(); trMi = np.trace(np.linalg.inv(M))
    D2 = rng.normal(size=(5, 5, d))                      # D2[A, B]: second derivative in frame directions (A outer)
    # the recovery data: y_T(F_A) = |T| D2[A,0]; y_ab with sum_ab c^ab_j y_ab(F_A) = D2[A,j]
    yT = T * D2[:, 0, :]
    yR = np.einsum('kj,Ajd->Akd', np.linalg.pinv(Cm), D2[:, 2:, :])         # (A, ab, d)
    assert np.allclose(np.einsum('jk,Akd->Ajd', Cm, yR), D2[:, 2:, :])
    F = D2[1, 1] - D2[0, 0] + D2[2, 2] + D2[3, 3] + D2[4, 4]                 # the trace remainder (f - 2R Psi - H.D2 Psi)
    Ccomm = D2[:, 1, :] - D2[1, :, :]                                        # commutator C_(A1) Psi, A != 1
    dg = rng.normal(size=5) * np.exp(rng.normal(0, 1, 5))
    lhs = np.einsum('A,Ad->d', dg, D2[:, 1, :])
    dgt = np.zeros(5); dgt[0] = dg[1]; dgt[1] = dg[0]                         # dg~ = dg^1 E0 + dg^0 E1
    v = np.zeros((6, 5)); v[:, 1] = Cm.T @ dg[2:]; v[:, 2:] = -dg[1] * Cm.T   # v_ab = sum_j c^ab_j (dg^j E1 - dg^1 f_j)
    rhs = (dgt @ yT) / T + np.einsum('kA,Akd->d', v, yR) + np.einsum('A,Ad->d', np.r_[dg[0], 0, dg[2:]], Ccomm) + dg[1] * F
    upd('col1_identity_err', np.max(np.abs(lhs - rhs)) / (1 + np.max(np.abs(lhs))))
    sv2 = (v ** 2).sum(); upd('sum_v2_err', abs(sv2 - (dg[2:] @ np.linalg.inv(M) @ dg[2:] + dg[1] ** 2 * trMi)) / sv2)
    upd('trMi_over_3_lamMi', trMi * lamM / 3); upd('lamMi_over_trMi', 1 / (lamM * trMi))
    # cols 0, j: sum_j |sum_ab c^ab_j y_ab(dg)|^2 <= lamM^-1 sum_ab |y_ab(dg)|^2
    yRg = np.einsum('A,Akd->kd', dg, yR); upd('colj_ratio', (np.einsum('jk,kd->jd', Cm, yRg) ** 2).sum() / ((yRg ** 2).sum() / lamM))
# (3) directional constants: P1 = c O2 |w+|^2 + k' O2 |w-|^2 + (c+k') O2 |nab|^2 ; D_dg = sqrt(c) O w+ - k' O/sqrt(c) w- + k' b D_dx
for trial in range(30000):
    c = rng.uniform(1e-3, 0.5); kp = 10 ** rng.uniform(-4, 0) * c * 3; O = np.exp(rng.normal(0, 1)); b = rng.normal() * np.exp(rng.normal(0, 1)); ez = np.exp(rng.normal(0, 1))
    d = int(rng.integers(1, 4)); wp, wm = rng.normal(size=d) * np.exp(rng.normal(0, 2)), rng.normal(size=d) * np.exp(rng.normal(0, 2))
    nab = rng.normal(size=(3, d)) * np.exp(rng.normal(0, 2)); ux = rng.normal(size=3); ux *= ez / np.linalg.norm(ux)   # dx: a leaf vector of norm e^zeta
    P1 = c * O ** 2 * wp @ wp + kp * O ** 2 * wm @ wm + (c + kp) * O ** 2 * (nab ** 2).sum()
    Dg = np.sqrt(c) * O * wp - kp * O / np.sqrt(c) * wm + kp * b * (ux @ nab)
    kg = 1 + kp / c + kp ** 2 * b ** 2 * ez ** 2 / ((c + kp) * O ** 2); k1 = 3 * max(1, kp / c, kp ** 2 * b ** 2 * ez ** 2 / ((c + kp) * O ** 2))
    upd('Dg_over_kgP1', (Dg @ Dg) / (kg * P1)); upd('kg_over_k1', kg / k1)
    Dgt = np.sqrt(c) * O * wp + kp * O / np.sqrt(c) * wm; upd('Dgt_over_P1', (Dgt @ Dgt) / ((1 + kp / c) * P1))
    al = rng.normal(); l = rng.normal(size=3) * np.exp(rng.normal(0, 1))
    Dv = al * (wp - wm) / 2 + l @ nab                                        # D_(al E1 + l) Psi, D_E1 Psi = (w+ - w-)/2
    upd('Dv_over_bound', (Dv @ Dv) / ((al ** 2 * (1 / c + 1 / kp) / (4 * O ** 2) + (l @ l) / ((c + kp) * O ** 2)) * P1))
for k, v in worst.items(): print('%-20s %.3g' % (k, v))
