# R2-AC check for RR51-m1: the summed scalar-mode generator, written through the sphere potentials, removes the mixed
# part and the scalar-derived trace-free angular parts of (h, k) on the static slice, for ARBITRARY class potentials
# (no mode expansion used). sympy, exact. Negative controls: dropping a term or flipping a sign must fail.
import sympy as sp
R, th, mu = sp.symbols('R theta mu', positive=True)
p1, p2 = sp.symbols('p1 p2')
x = [R, th, p1, p2]; n = 4
f = 1 - mu/R**2
gam = sp.diag(1/f, R**2, R**2*sp.cos(th)**2, R**2*sp.sin(th)**2)
gi = gam.inv()
Gm = [[[sp.simplify(sum(gi[a, d]*(sp.diff(gam[d, b], x[c]) + sp.diff(gam[d, c], x[b]) - sp.diff(gam[b, c], x[d]))
                        for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
# unit-sphere operators on functions of theta (class functions)
gh = sp.diag(1, sp.cos(th)**2, sp.sin(th)**2); ghi = gh.inv(); y = [th, p1, p2]
Gh = [[[sp.simplify(sum(ghi[a, d]*(sp.diff(gh[d, b], y[c]) + sp.diff(gh[d, c], y[b]) - sp.diff(gh[b, c], y[d]))
                        for d in range(3))/2) for c in range(3)] for b in range(3)] for a in range(3)]
def hess_hat(u):
    return sp.Matrix(3, 3, lambda a, b: sp.diff(u, y[a], y[b]) - sum(Gh[c][a][b]*sp.diff(u, y[c]) for c in range(3)))
def lap_hat(u):
    H = hess_hat(u); return sp.simplify(sum(ghi[a, b]*H[a, b] for a in range(3) for b in range(3)))
def tf_op(u):   # (D^D^ - (1/3) gamma^ Lap^) u
    return sp.simplify(hess_hat(u) - gh*lap_hat(u)/3)
def tf_part(M):  # gamma^-trace-free part of a 3x3 angular block
    tr = sum(ghi[a, b]*M[a, b] for a in range(3) for b in range(3))
    return sp.simplify(M - gh*tr/3)
def lie_gamma(Xu):  # (L_X gamma)_ab for X^a = Xu[a]
    Xl = [sum(gam[a, b]*Xu[b] for b in range(n)) for a in range(n)]
    return sp.Matrix(n, n, lambda a, b: sp.diff(Xl[b], x[a]) + sp.diff(Xl[a], x[b])
                     - 2*sum(Gm[c][a][b]*Xl[c] for c in range(n)))
B = sp.Function('B')(R, th)     # potential of h_(R.) on each sphere: h_(R.) = dB
T = sp.Function('T')(R, th)     # potential of the (D^D^ - 1/3 g^ Lap^) part of h|_S3
Pk = sp.Function('Pk')(R, th)   # potential of the same part of k|_S3
def X_of(sgnB=1, keep_e=1, sgn_th=1):
    XR = -R*f*(sgnB*B/R - keep_e*R*sp.diff(T/R**2, R)/2)
    Xth = -sgn_th*sp.diff(T/R**2, th)/2
    return [XR, Xth, 0, 0]
def test(Xu):
    L = lie_gamma(Xu)
    mixed = sp.simplify(sp.diff(B, th) + L[0, 1])            # h_R theta + (L_X gamma)_R theta
    ang = L[1:, 1:]
    tfres = sp.simplify(tf_op(T) + tf_part(ang))             # tf part of h|_S3 + tf part of L_X gamma
    other = [sp.simplify(L[0, 2]), sp.simplify(L[0, 3])]
    return mixed, tfres == sp.zeros(3, 3), other
print('summed generator      :', test(X_of()))
print('control: no Re\'/2 term:', test(X_of(keep_e=0))[0:2])
print('control: sign of B    :', test(X_of(sgnB=-1))[0:2])
print('control: sign of theta:', test(X_of(sgn_th=-1))[0:2])
# k: the direction k_psi = D^2 psi - psi Ric(gamma), psi = -Pk, removes the (D^D^ - 1/3 g^ Lap^) part of k|_S3
psi = -Pk
D2 = sp.Matrix(n, n, lambda a, b: sp.diff(psi, x[a], x[b]) - sum(Gm[c][a][b]*sp.diff(psi, x[c]) for c in range(n)))
Ric = sp.zeros(n, n)
for b in range(n):
    for d in range(n):
        Ric[b, d] = sp.simplify(sum(sp.diff(Gm[a][b][d], x[a]) - sp.diff(Gm[a][b][a], x[d])
                                    + sum(Gm[a][a][e]*Gm[e][b][d] - Gm[a][d][e]*Gm[e][b][a] for e in range(n)) for a in range(n)))
kpsi = D2 - psi*Ric
def zero_mat(M):  # exact zero test: derivatives of Pk as independent symbols, then rewrite in exp and simplify
    d = sp.symbols('q0:4')
    rep = {sp.Derivative(Pk, (th, 2)): d[2], sp.Derivative(Pk, th, R): d[3], sp.Derivative(Pk, th): d[1]}
    out = []
    for v in M:
        w = sp.simplify(sp.expand(sp.simplify(v.subs(rep).subs(Pk, d[0]).rewrite(sp.exp))))
        out.append(w)
    return all(w == 0 for w in out), [w for w in out if w != 0][:1]
print('k_psi tf part + tf_op(Pk) == 0 :', zero_mat(tf_part(kpsi[1:, 1:]) + tf_op(Pk)))
print('control psi = +Pk             :', zero_mat(tf_part((-D2 + psi*Ric)[1:, 1:]) + tf_op(Pk))[0])
# mode bookkeeping: for B = R b(R) S, T = R^2 e(R) S, X^R = -R f(b - R e'/2) S = alpha~ S, X^th = -(e/2) d_th S = beta~ d_th S
b, e = sp.Function('b')(R), sp.Function('e')(R)
S = sp.legendre(2, sp.cos(2*th))
XR, Xth, _, _ = X_of()
sub = {B: R*b*S, T: R**2*e*S}
XRm = sp.simplify(XR.subs(sub).doit()); Xthm = sp.simplify(Xth.subs(sub).doit())
print('mode: X^R - alpha~ S  :', sp.simplify(XRm - (-R*f*(b - R*sp.diff(e, R)/2))*S))
print('mode: X^th - beta~ dS :', sp.simplify(Xthm - (-e/2)*sp.diff(S, th)))
print('Ric angular block / gamma^:', [sp.simplify(Ric[i, i]/gh[i-1, i-1]) for i in range(1, 4)], ' Ric_RR:', sp.simplify(Ric[0, 0]))
