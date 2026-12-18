"""RR47 check: lem:racz-split-formulas (a)-(d) of Chapter 53, by sympy.
Metric g = -q^2 f dvh^2 + 2 q dvh dR + R^2 dOmega_3^2 restricted to the (vh, R) plane plus one sphere
direction treated through the warped form (K(d_A,d_B) = R n(R) gamhat_AB)."""
import sympy as sp

vh, R = sp.symbols('vh R', real=True)
psi = sp.Function('psi')(vh, R)
f = sp.Function('f')(vh, R)
q = sp.exp(psi)
X = [vh, R]
g = sp.Matrix([[-q**2 * f, q], [q, 0]])
gi = g.inv()
print('g^{vv}, g^{vR}, g^{RR} =', [sp.simplify(gi[0, 0]), sp.simplify(gi[0, 1]), sp.simplify(gi[1, 1])])
T = sp.Matrix([1, 1])
G = sp.simplify((T.T * g * T)[0])
print('G = g(T,T) =', sp.factor(G), ' expected q(2-qf):', sp.simplify(G - q * (2 - q * f)) == 0)
dtau = sp.Matrix([1, -1])
nn = sp.simplify((dtau.T * gi * dtau)[0])
print('g^-1(dtau,dtau) + N^-2 = 0 with N=(2/q-f)^(-1/2):', sp.simplify(nn + (2 / q - f)) == 0)
N = (2 / q - f)**sp.Rational(-1, 2)
nflat = -N * dtau
nup = sp.simplify(gi * nflat)
print('n^vh - N/q:', sp.simplify(nup[0] - N / q), ' n^R - N(qf-1)/q:', sp.simplify(nup[1] - N * (q * f - 1) / q))
# Christoffels of the 2D block
Gam = [[[0] * 2 for _ in range(2)] for _ in range(2)]
for a in range(2):
    for b in range(2):
        for c in range(2):
            Gam[a][b][c] = sp.simplify(sum(gi[a, d] * (sp.diff(g[d, c], X[b]) + sp.diff(g[d, b], X[c])
                                                       - sp.diff(g[b, c], X[d])) for d in range(2)) / 2)
# nabla_T T
nabTT = [sum(Gam[a][b][c] * T[b] * T[c] for b in range(2) for c in range(2)) for a in range(2)]
gTTn = sp.simplify(sum(g[a, b] * nabTT[a] * nup[b] for a in range(2) for b in range(2)))
qf = q * f
psR, psV = sp.diff(psi, R), sp.diff(psi, vh)
fR, fV = sp.diff(f, R), sp.diff(f, vh)
Nk = (q**2 * f**2 * psR + sp.Rational(1, 2) * q**2 * f * fR - 3 * q * f * psR - sp.Rational(1, 2) * q * fV
      - sp.Rational(3, 2) * q * fR - psV + psR)
print('g(nabla_T T, n) - N N_kappa:', sp.simplify(gTTn - N * Nk))
kappa = -gTTn / G      # K(T,T)/G = g(nabla_T n, T)/G = -g(n, nabla_T T)/G
kst = -Nk / (q * (2 - q * f) * sp.sqrt(2 / q - f))
print('kappa - stated:', sp.simplify(kappa - kst))
# (c) xi = e^{-psi} d_vh
xi = sp.Matrix([1 / q, 0])
gxin = sp.simplify((xi.T * g * nup)[0])
Ns = sp.simplify(-gxin)
print('N_s - N/q:', sp.simplify(Ns - N / q))
Ys = sp.simplify(xi - Ns * nup)
print('Y_s components (should be prop. to (1,1)):', [sp.simplify(Ys[0]), sp.simplify(Ys[1])],
      ' Y^R - (1-qf)/G:', sp.simplify(Ys[1] - (1 - q * f) / G), ' Y^vh - Y^R:', sp.simplify(Ys[0] - Ys[1]))
print('N_s^2 G - 1:', sp.simplify(Ns**2 * G - 1), ' N_s^2 - G Y^2 - f:', sp.simplify(Ns**2 - G * Ys[1]**2 - f))
# (d) vacuum: f = 1 - mu/R^2, psi = psi(vh)
mu = sp.symbols('mu', positive=True)
p1 = sp.Function('p1')(vh)
Nk_vac = Nk.subs({psi: p1}).doit()
Nk_vac = Nk_vac.subs(f, 1 - mu / R**2).doit()
qv = sp.exp(p1)
fv = 1 - mu / R**2
fpr = 2 * mu / R**3
st = (qv * fpr / 2) * (qv * fv - 3) - sp.diff(p1, vh)
print('vacuum N_kappa - stated:', sp.simplify(Nk_vac - st))
