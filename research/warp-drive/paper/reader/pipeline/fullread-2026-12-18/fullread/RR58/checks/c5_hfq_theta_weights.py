#!/usr/bin/env python3.13
"""RR58 check 5 (finding RR58m1): the weights of the nonlinear factor Phi' in the step at a point of
lem:tl5-hfq-theta (87-ten-l5.md:6269-6273), against the weights the absorption constant k3(mu) carries
(87-ten-l5.md:6074: mu^((|C|-|J|)/2) ||Q_CJ||).

Phi = D^2 Psi_B has order o = |B| + 2 and a_Phi = mu^(-(o+2)/2). In a term multiplied by a coupling Q_BJ,
J != B, the factor Phi' of largest order has order o' <= |J| - b + 2 (b background letters), so
a_Phi' = mu^(-(o'+2)/2) <= mu^((b + |B| - |J|)/2) a_Phi. The text records only a_Phi' <= mu^(b/2) a_Phi,
which is true but lacks mu^((|B|-|J|)/2); with it alone the coupled terms are bounded by a constant in which
||Q_BJ|| carries no weight, which is not k3(mu) when mu < 1."""
import sympy as sp

mu = sp.symbols('mu', positive=True)
B, Jl, b = sp.symbols('B J b', nonnegative=True, integer=True)
o = B + 2
a_phi = mu**(-(o + 2)/sp.Integer(2))
o_prime = Jl - b + 2
a_phiP = mu**(-(o_prime + 2)/sp.Integer(2))
ratio = sp.powsimp(sp.simplify(a_phiP/a_phi))
print('a_Phi\'/a_Phi =', ratio)
assert sp.simplify(ratio - mu**((b + B - Jl)/sp.Integer(2))) == 0

# numerical illustration: mu = 1/100, |B| = 2, |J| = 0, b = 0 (the term H D^2 Psi_J with J empty)
val_needed = (sp.Rational(1, 100))**((0 + 2 - 0)/sp.Integer(2))
print('factor the coupling needs at mu = 1/100, |B| - |J| = 2:', val_needed,
      '; factor the text records (b = 0): 1')
assert val_needed == sp.Rational(1, 100)
# consequence: the unweighted bound would give sup over couplings of ||Q_BJ|| (c(|J|) + 1), while k3(mu) has
# mu^((|B|-|J|)/2) ||Q_BJ|| (c(|J|)(mu) + 1); the two agree only at mu = 1.
print('c5_hfq_theta_weights: done')
