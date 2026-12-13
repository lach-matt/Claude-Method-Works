#!/usr/bin/env python3
"""RR34 check 3 (mpmath, 40 digits): the constant kappa of lem:after-shell-distance and
rem:after-shell-distance-values (61-after-shell.md, lines 285-322).

kappa(q; p1, p2)^2 = least eigenvalue of the Schur complement S = G11 - G12 G22^-1 G21 of the Gram matrix of
(s^q cos log s, s^q sin log s, s^p1, s^p2) in L^2((1/2, 1), ds/s); kappa(a, l0) := kappa(l0 - a; l0 - 2, l0 - 3).
Stated: kappa(5/2, 7/2) ~ 7.655e-4, kappa(7/2, 7/2) ~ 1.737e-3.
Also: the minimum over psi of the distance of s^q cos(log s + psi) from the span equals sqrt(lambda_min(S))
(checked by a direct scan over psi).
"""
import mpmath as mp

mp.mp.dps = 40


def gram(funcs):
    n = len(funcs)
    G = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            v = mp.quad(lambda s: funcs[i](s) * funcs[j](s) / s, [mp.mpf(1) / 2, 1])
            G[i, j] = G[j, i] = v
    return G


def kappa(q, p1, p2):
    f = [lambda s: s**q * mp.cos(mp.log(s)), lambda s: s**q * mp.sin(mp.log(s)),
         lambda s: s**p1, lambda s: s**p2]
    G = gram(f)
    G11 = mp.matrix([[G[0, 0], G[0, 1]], [G[1, 0], G[1, 1]]])
    G12 = mp.matrix([[G[0, 2], G[0, 3]], [G[1, 2], G[1, 3]]])
    G22 = mp.matrix([[G[2, 2], G[2, 3]], [G[3, 2], G[3, 3]]])
    S = G11 - G12 * mp.inverse(G22) * G12.T
    ev = mp.eigsy(S)[0]
    lam = min(ev[0], ev[1])
    # direct scan: squared distance v^T S v with v = (cos psi, -sin psi)
    Q = lambda p: mp.cos(p)**2 * S[0, 0] - 2 * mp.cos(p) * mp.sin(p) * S[0, 1] + mp.sin(p)**2 * S[1, 1]
    grid = [mp.pi * k / 2000 for k in range(2000)]
    p0 = min(grid, key=Q)
    lo, hi = p0 - mp.pi / 2000, p0 + mp.pi / 2000      # ternary search refinement around the grid minimum
    for _ in range(200):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if Q(m1) < Q(m2):
            hi = m2
        else:
            lo = m1
    best = Q((lo + hi) / 2)
    return mp.sqrt(lam), mp.sqrt(best), G


for (a, l0) in ((mp.mpf(5) / 2, mp.mpf(7) / 2), (mp.mpf(7) / 2, mp.mpf(7) / 2)):
    k, kscan, G = kappa(l0 - a, l0 - 2, l0 - 3)
    print(f"kappa({a}, {l0}) = {mp.nstr(k, 12)}   (scan over psi: {mp.nstr(kscan, 12)}),"
          f" det Gram = {mp.nstr(mp.det(G), 6)}")
    assert k > 0 and abs(k - kscan) < mp.mpf('1e-8')
k1 = kappa(1, mp.mpf(3) / 2, mp.mpf(1) / 2)[0]
k2 = kappa(0, mp.mpf(3) / 2, mp.mpf(1) / 2)[0]
assert abs(k1 - mp.mpf('7.655e-4')) < mp.mpf('5e-8'), k1
assert abs(k2 - mp.mpf('1.737e-3')) < mp.mpf('5e-7'), k2
print("stated values 7.655e-4 and 1.737e-3 reproduced to the digits given: OK")
