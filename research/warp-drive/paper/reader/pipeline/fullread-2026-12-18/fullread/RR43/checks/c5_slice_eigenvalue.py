# RR43 check c5: the form of the two-dust background on ker dtau (tau = v - R, chart (v, R)).
# g0 = -e^{2psi} f dv^2 + 2 e^psi dv dR + R^2 dOmega^2, f = 1 - mu/R^2. On ker dtau, dv = dR, so the radial
# coefficient is G = e^psi (2 - e^psi f), the angular part R^2 dOmega^2 is Euclidean-orthonormal-equivalent.
# G = 1 - (1 - e^psi)^2 + e^{2 psi} mu/R^2, so G < 1 wherever e^psi sqrt(mu) < (1 - e^psi) R: the least eigenvalue
# relative to the Euclidean inner product is min(1, G), not 1 as on the one-family background (lem:eigen).
import sympy as sp
E, mu, R = sp.symbols('E mu R', positive=True)   # E = e^psi in (0, 1]
f = 1 - mu/R**2
G = E*(2 - E*f)
print('identity G = 1-(1-E)^2+E^2 mu/R^2:', sp.simplify(G - (1 - (1-E)**2 + E**2*mu/R**2)) == 0)
print('G >= E (as the chapter states):', sp.simplify(G - E - E*(1 - E*f)) == 0, '(1 - E f >= 0 since E, f <= 1)')
v = G.subs({E: sp.Rational(9, 10), mu: 1, R: 10})
print('sample E = 0.9, mu = 1, R = 10: G =', v, '=', float(v), '< 1:', v < 1)
assert v < 1
print('PASS')
