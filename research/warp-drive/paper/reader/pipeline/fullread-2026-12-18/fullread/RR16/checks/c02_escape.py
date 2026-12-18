# Lemma vi-a-5-2 (escape function) and the horizon roots, symbolic.
import sympy as sp
r, xi, C, m, z0 = sp.symbols('r xi C m z0', real=True)
f = 1 - m/r**2
Gs = f*xi**2 + C/r**2 - 1/f
Csig = r**2*(1/f - f*xi**2)
F = (r**2 - 2*m)*xi
HF = sp.diff(F, r)*sp.diff(Gs, xi) - sp.diff(F, xi)*sp.diff(Gs, r)
target = 2*r*(xi**2*(r**2-m)**2 + (r**2-2*m)**2)/(r**2-m)**2
print('escape', sp.simplify(HF.subs(C, Csig) - target))
# intermediate: first term 2 xi^2 r^-2((r^2-m)a' - r a), second 2 r (r^2-2m)(r^2-m)^-2 a
a = sp.Function('a')(r)
Fa = a*xi
HFa = (sp.diff(Fa, r)*sp.diff(Gs, xi) - sp.diff(Fa, xi)*sp.diff(Gs, r)).subs(C, Csig)
claim = 2*xi**2/r**2*((r**2-m)*sp.diff(a,r) - r*a) + 2*r*(r**2-2*m)/(r**2-m)**2*a
print('escape general a', sp.simplify(HFa - claim))
# horizon: roots of f xi^2 - 2 z0 xi + C/r^2 = 0
for zz in (1,-1):
    reg = (zz - sp.sqrt(1 - f*C/r**2))/f
    print('root', sp.simplify(f*reg**2 - 2*zz*reg + C/r**2), sp.limit(reg.subs(r, sp.sqrt(m)+sp.Symbol('e',positive=True)), sp.Symbol('e',positive=True), 0))
