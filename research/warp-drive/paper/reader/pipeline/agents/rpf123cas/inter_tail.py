def ev(e):
    return sp.simplify(e.subs(pt))
# Riemann R^m_{n r s} at pt (R(d_r,d_s)d_n = R^m_{nrs} d_m)
Riem = [[[[dGam[m][s][nn][r] - dGam[m][r][nn][s] + sum(Gam[m][r][l] * Gam[l][s][nn] - Gam[m][s][l] * Gam[l][r][nn] for l in range(5))
           for s in range(5)] for r in range(5)] for nn in range(5)] for m in range(5)]
def Rvec(Z, Xv, Yv):  # R(Z,X)Y as column
    return sp.Matrix([sum(Riem[m][nn][r][s] * Z[r] * Xv[s] * Yv[nn] for nn in range(5) for r in range(5) for s in range(5)) for m in range(5)])
def gdot(V, Wv):
    return (V.T * g0 * Wv)[0, 0]
E2 = E2W.subs(pt)
th3 = lambda V: -gdot(V, e4) / (2 * E2)
th4 = lambda V: -gdot(V, e3) / (2 * E2)
a = [dW[A] + zeta[A] for A in range(3)]
ab = [dW[A] - zeta[A] for A in range(3)]
res = []
for A in range(3):
    # e4 component of R(e4,dA)e4
    res.append(('R(e4,A)e4', A, th4(Rvec(e4, dA[A], e4)) - ev(sum(chim[A, B] * a[B] for B in range(3)) + sp.diff(a[A], v) - 2 * sp.diff(Wf, Y[A], v))))
    con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], dA[A], e4), dA[D]) for C in range(3) for D in range(3))
    res.append(('tr R(C,A)e4', A, con - ev(div2(chi, A) - sp.diff(trchi, Y[A]) + a[A] * trchi - sum(chim[A, B] * a[B] for B in range(3)))))
    res.append(('R(e3,A)e3', A, th3(Rvec(e3, dA[A], e3)) - ev(sum(chibm[A, B] * ab[B] for B in range(3)) + e3d(ab[A]) + sum(sp.diff(b[B], Y[A]) * ab[B] for B in range(3)) - 2 * sp.diff(e3d(Wf), Y[A]))))
    con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], dA[A], e3), dA[D]) for C in range(3) for D in range(3))
    res.append(('tr R(C,A)e3', A, con - ev(div2(chib, A) - sp.diff(trchib, Y[A]) + ab[A] * trchib - sum(chibm[A, B] * ab[B] for B in range(3)))))
def cova(w, Aa, Bb):
    return sp.diff(w[Bb], Y[Aa]) - sum(Chr[C][Aa][Bb] * w[C] for C in range(3))
for A in range(3):
    for B in range(3):
        cb = sum(chim[B, C] * chib[A, C] for C in range(3))
        res.append(('th4 R(e4,A)B', (A, B), th4(Rvec(e4, dA[A], dA[B])) - ev(sp.exp(-2 * Wf) / 2 * (sp.diff(chib[A, B], v) - cb) - cova(a, A, B) - 2 * dW[A] * a[B] + a[B] * ab[A])))
        cb2 = sum(chibm[B, C] * chi[A, C] for C in range(3))
        res.append(('th3 R(e3,A)B', (A, B), th3(Rvec(e3, dA[A], dA[B])) - ev(sp.exp(-2 * Wf) / 2 * (L3chi[A, B] - cb2) - cova(ab, A, B) - 2 * dW[A] * ab[B] + ab[B] * a[A])))
        con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], dA[A], dA[B]), dA[D]) for C in range(3) for D in range(3))
        res.append(('tr R(C,A)B', (A, B), con - ev(RicLeaf(A, B) + sp.exp(-2 * Wf) / 2 * (trchi * chib[A, B] + trchib * chi[A, B] - sum(chim[A, C] * chib[C, B] + chibm[A, C] * chi[C, B] for C in range(3))))))
# Ric(e3,e4) pieces
zu = [sum(gin[A, B] * zeta[B] for B in range(3)) for A in range(3)]
abu = [sum(gin[A, B] * ab[B] for B in range(3)) for A in range(3)]
res.append(('th4 R(e4,e3)e4', 0, th4(Rvec(e4, e3, e4)) - ev(2 * E2W * sum(abu[B] * a[B] for B in range(3)) - 2 * e3d(sp.diff(Wf, v)) - 4 * E2W * sum(zu[B] * a[B] for B in range(3)))))
divab = sum(gin[A, B] * cova(ab, A, B) for A in range(3) for B in range(3))
dWab = sum(gin[A, B] * dW[A] * ab[B] for A in range(3) for B in range(3))
aab = sum(gin[A, B] * a[A] * ab[B] for A in range(3) for B in range(3))
con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], e3, e4), dA[D]) for C in range(3) for D in range(3))
res.append(('tr R(C,e3)e4', 0, con - ev(2 * E2W * (divab + 2 * dWab) - e3d(trchi) - pair(chim, chibm) - 2 * E2W * aab)))
for r in res:
    print(r[0], r[1], sp.simplify(r[2]))
