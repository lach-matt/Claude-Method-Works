# Converse direction for Step 3 of thm. iii-f3-3-1 and thm. s15-ki (S0): for a static scalar-type tensor with
# f_a = H_T = 0, h = (f_tt dt^2 + 2 f_tr dt dr + f_rr dr^2) S + 2 r^2 H_L S gamma, D Ric(h) = 0 forces
# F^a_a = -2F, f_tr = 0 (Z = 0), and the flow eq. iii-f3-3-1 for X, Y.
import sympy as sp, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tangherlini import *

kap = sp.symbols('kappa', positive=True)
Sf = sp.Function('S')(chi)
ftt, ftr, frr, HL = [sp.Function(nm)(r) for nm in ('ftt', 'ftr', 'frr', 'HL')]
h = sym2(5, {(0, 0): ftt*Sf, (0, 1): ftr*Sf, (1, 1): frr*Sf,
             (2, 2): 2*r**2*HL*Sf, (3, 3): 2*r**2*HL*Sf*sp.sin(chi)**2,
             (4, 4): 2*r**2*HL*Sf*sp.sin(chi)**2*sp.sin(th)**2})
comps = [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (3, 3)]
R = dRic(h, comps)
s0, s1 = sp.symbols('s0 s1')
def red(e):
    e = e.doit().subs(sp.Derivative(Sf, (chi, 2)), -kap*Sf - 2*sp.cot(chi)*sp.diff(Sf, chi))
    e = e.subs(sp.Derivative(Sf, chi), s1).subs(Sf, s0)
    return sp.expand(sp.simplify(e))
E = {k: red(v) for k, v in R.items()}
# angular: chichi = a S + b (S'' - cot S') ; thth/sin^2 = a S + b (cot S' ... ) -- separate trace and trace-free parts
ang1 = E[(2, 2)]; ang2 = sp.expand(sp.simplify(E[(3, 3)]/sp.sin(chi)**2))
TF = sp.simplify(ang1 - ang2)          # proportional to the trace-free harmonic part
eqs = {
 'tt': sp.simplify(E[(0, 0)]/s0), 'tr': sp.simplify(E[(0, 1)]/s0), 'rr': sp.simplify(E[(1, 1)]/s0),
 'tchi': sp.simplify(E[(0, 2)]/s1), 'rchi': sp.simplify(E[(1, 2)]/s1),
 'TF': sp.simplify(TF), 'ang': sp.simplify(ang1),
}
for k, v in eqs.items():
    print(k, ':', sp.factor(v))
