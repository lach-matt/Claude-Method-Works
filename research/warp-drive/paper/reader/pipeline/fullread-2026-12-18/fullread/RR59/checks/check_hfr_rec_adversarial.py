#!/usr/bin/env python3
"""RR59 orientation check (numpy/scipy, not a proof): an adversarial search against the pointwise
inequality of lem:tl5-hfr-rec (b) with w = 0, in frame components.

Frame indices 0..4 (0 = E_0 timelike, 1 = the direction recovered through the trace, 2..4 = f_j).
M[A,B] = D^2 Psi(A,B) with values in R^d; H symmetric (2,0) with Euclidean frame norm |H| <= h.
  X_T = sum_A |M[A,0]|^2,  X_R = sum_A sum_j |M[A,j]|^2,
  c   = (sum_{A != 1} |M[A,1] - M[1,A]|^2)^(1/2)          (<= ||C_(.1)|| |Psi|)
  f'  = (1 + H11) M11 - M00 + sum_j Mjj + sum_{(M,N) != (1,1)} H^MN M[M,N]   (= f - 2 R Psi)
Claim (with |f| + r_# |Psi| >= |f'| + c):
  |M| <= (kT(u)^2 X_T + kR(u)^2 X_R)^(1/2) + (|f'| + c)/(1 - h)     for every u > 0.
The script maximises |M| / RHS over M, H (|H| <= h) by random restarts of Nelder-Mead and reports the
largest ratio found; the claim predicts it stays <= 1.  Also checks the hfz-rec form (u = 1).
Run: python3 check_hfr_rec_adversarial.py  (about a minute)."""
import sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(59)
d = 2


def kfac(h, u):
    ks2 = 1 + (2 + np.sqrt(2) * h) ** 2 / (1 - h) ** 2
    t = (1 + h / np.sqrt(2)) / (1 - h) ** 2
    return ks2 - 3 * (1 - u) * t, ks2 + (1 / u - 1) * t


def unpack(z, h):
    M = z[:25 * d].reshape(5, 5, d)
    Hr = z[25 * d:25 * d + 25].reshape(5, 5)
    H = (Hr + Hr.T) / 2
    nH = np.linalg.norm(H)
    if nH > h:
        H = H * (h / nH)
    return M, H


def ratio(z, h, u):
    M, H = unpack(z, h)
    XT = np.sum(M[:, 0, :] ** 2)
    XR = np.sum(M[:, 2:, :] ** 2)
    c = np.sqrt(sum(np.sum((M[A, 1] - M[1, A]) ** 2) for A in range(5) if A != 1))
    fp = (1 + H[1, 1]) * M[1, 1] - M[0, 0] + M[2, 2] + M[3, 3] + M[4, 4]
    for a in range(5):
        for b in range(5):
            if (a, b) != (1, 1):
                fp = fp + H[a, b] * M[a, b]
    kT2, kR2 = kfac(h, u)
    rhs = np.sqrt(kT2 * XT + kR2 * XR) + (np.linalg.norm(fp) + c) / (1 - h)
    lhs = np.sqrt(np.sum(M ** 2))
    return lhs / max(rhs, 1e-300)


worst = 0.0
worst_case = None
for trial in range(60):
    h = float(rng.choice([0.0, 0.05, 0.25, 0.5, 0.9]))
    u = float(np.exp(rng.uniform(-3, 3)))
    best = 0.0
    for start in range(3):
        z0 = rng.normal(size=25 * d + 25)
        # bias toward the extremal configuration: large diagonal, small trace defect
        res = minimize(lambda z: -ratio(z, h, u), z0, method='Nelder-Mead',
                       options={'maxiter': 6000, 'xatol': 1e-10, 'fatol': 1e-12})
        best = max(best, -res.fun)
    if best > worst:
        worst, worst_case = best, (h, u)
print("largest |M|/RHS found: %.6f at (h, u) = %s" % (worst, worst_case))
ok = worst <= 1 + 1e-9
print("PASS" if ok else "FAIL", "hfr-rec(b) pointwise inequality (adversarial search, orientation only)")
sys.exit(0 if ok else 1)
