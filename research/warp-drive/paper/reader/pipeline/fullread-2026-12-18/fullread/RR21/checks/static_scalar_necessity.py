"""RR21 check: the converse direction used in Step 3 of thm iii-f3-3-1 / thm s15-ki (S0).

A static scalar-type tensor of degree l in the gauge f_a = H_T = 0,
    h = (f_tt dt^2 + 2 f_tr dt dr + f_rr dr^2) S + 2 r^2 H_L S gamma,
on five-dimensional Tangherlini, with D Ric(h) = 0, must have f_tr = 0 (Z = 0), F^a_a = -2F, and (X, Y) on the flow
eq iii-f3-3-1, X := r(-f_tt/f - 2 H_L), Y := r(f f_rr - 2 H_L).
S = S(chi) is a harmonic with S'' + 2 cot(chi) S' = -kappa S, kappa = l(l + 2) symbolic (l >= 2 used only where noted).
Run: python3 static_scalar_necessity.py
"""
import os
import sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tangherlini import t, r, chi, th, ph, m0, x, f, gi, dRic, sym2  # noqa: E402

kap = sp.Symbol('kappa', positive=True)
Sf = sp.Function('S')(chi)
ftt, ftr, frr, HL = [sp.Function(nm)(r) for nm in ('ftt', 'ftr', 'frr', 'HL')]
Xf, Yf = sp.Function('X')(r), sp.Function('Y')(r)
s0, s1, ct = sp.symbols('s0 s1 ct')   # S, S', cot(chi)

h = sym2(5, {(0, 0): ftt * Sf, (0, 1): ftr * Sf, (1, 1): frr * Sf,
             (2, 2): 2 * r**2 * HL * Sf, (3, 3): 2 * r**2 * HL * Sf * sp.sin(chi)**2,
             (4, 4): 2 * r**2 * HL * Sf * sp.sin(chi)**2 * sp.sin(th)**2})
R = dRic(h, [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (3, 3)])


def red(ex):
    ex = ex.doit()
    ex = ex.subs(sp.Derivative(Sf, (chi, 3)),
                 sp.diff(-kap * Sf - 2 * sp.cot(chi) * sp.Derivative(Sf, chi), chi))
    ex = ex.subs(sp.Derivative(Sf, (chi, 2)), -kap * Sf - 2 * sp.cot(chi) * sp.Derivative(Sf, chi))
    ex = ex.subs(sp.Derivative(Sf, (chi, 2)), -kap * Sf - 2 * sp.cot(chi) * sp.Derivative(Sf, chi))
    ex = ex.subs(sp.Derivative(Sf, chi), s1).subs(Sf, s0)
    ex = sp.expand(sp.simplify(ex))
    ex = ex.subs(sp.cos(chi), ct * sp.sin(chi))
    ex = sp.expand(sp.simplify(ex))
    ex = sp.expand(ex.subs({sp.cot(chi): ct, sp.tan(chi): 1 / ct}))
    return ex


E = {k: red(v) for k, v in R.items()}
coef = {}
for k in [(0, 0), (0, 1), (1, 1)]:
    assert not E[k].has(chi), k
    assert sp.simplify(E[k].coeff(s1)) == 0, k
    coef[k] = sp.simplify(E[k].coeff(s0))
for k in [(0, 2), (1, 2)]:
    assert not E[k].has(chi), k
    assert sp.simplify(E[k].coeff(s0)) == 0, k
    coef[k] = sp.simplify(E[k].coeff(s1))
# angular: Ric_ij = A S gamma_ij + B D_i D_j S; D_chi D_chi S = S'', D_th D_th S = sin chi cos chi S'
th_red = sp.expand(sp.simplify(E[(3, 3)] / sp.sin(chi)**2))
th_red = sp.expand(sp.simplify(th_red.subs(sp.cos(chi), ct * sp.sin(chi)).subs({sp.cot(chi): ct, sp.tan(chi): 1 / ct})))
assert not th_red.has(chi)
A_ang = sp.simplify(th_red.coeff(s0))
B_ang = sp.simplify(th_red.coeff(s1) / ct)
assert not B_ang.has(ct)
chichi = sp.expand(A_ang * s0 + B_ang * (-kap * s0 - 2 * ct * s1))
assert sp.simplify(E[(2, 2)] - chichi) == 0
print('PASS separation: tt, tr, rr proportional to S; t-chi, r-chi to S\'; angular = A S gamma + B DDS')

# 1. trace-free part B = 0  <=>  F^a_a + 2F = -f_tt/f + f f_rr + 2 H_L = 0
ratio = sp.simplify(B_ang / (-ftt / f + f * frr + 2 * HL))
assert ratio.free_symbols <= {r, m0} and ratio != 0, ratio
print('PASS trace-free angular equation is (%s) (F^a_a + 2F)' % ratio)
# 2. t-odd: tr and t-chi involve f_tr only
for k in [(0, 1), (0, 2)]:
    assert not any(coef[k].has(fn) for fn in (ftt, frr, HL)), k
d1 = sp.Symbol('d1')
e02 = sp.expand(coef[(0, 2)].subs(sp.Derivative(ftr, r), d1))
e01 = sp.expand(coef[(0, 1)].subs(sp.Derivative(ftr, r), d1))
print('t-chi:', sp.factor(e02))
print('t-r  :', sp.factor(e01))
assert not e02.has(sp.Derivative(ftr, (r, 2)))
sol = sp.solve(e02, d1)
if sol:
    alg = sp.factor(sp.simplify(e01.subs(d1, sol[0])))
else:
    alg = sp.factor(e02)
print('after eliminating f_tr\':', alg)
cf = sp.simplify(alg / ftr)
assert not cf.has(ftr)
print('PASS t-odd equations force f_tr = 0 wherever %s != 0' % sp.factor(cf))

# 3. remaining equations in X, Y
sub = {HL: -(Xf + Yf) / (6 * r)}
sub[ftt] = -f * (Xf / r + 2 * sub[HL])
sub[frr] = (Yf / r + 2 * sub[HL]) / f
assert sp.simplify((-ftt / f + f * frr + 2 * HL).subs(sub)) == 0


def S_(ex):
    ex = ex.subs(ftr, 0).doit()
    for fn in (ftt, frr, HL):
        ex = ex.subs(sp.Derivative(fn, (r, 2)), sp.diff(sub[fn], r, 2))
        ex = ex.subs(sp.Derivative(fn, r), sp.diff(sub[fn], r))
    return sp.simplify(ex.subs(sub))


Xp, Yp, Xpp, Ypp = sp.symbols('Xp Yp Xpp Ypp')
rest = {'tt': coef[(0, 0)], 'rr': coef[(1, 1)], 'rchi': coef[(1, 2)], 'trace': A_ang}
first = {}
for k, v in rest.items():
    w = S_(v)
    w = w.subs({sp.Derivative(Xf, (r, 2)): Xpp, sp.Derivative(Yf, (r, 2)): Ypp})
    w = w.subs({sp.Derivative(Xf, r): Xp, sp.Derivative(Yf, r): Yp})
    first[k] = sp.expand(sp.simplify(w))
fo = [k for k, v in first.items() if not v.has(Xpp) and not v.has(Ypp)]
print('first-order equations among tt, rr, r-chi, trace:', fo)
so = [k for k in first if k not in fo]
# eliminate X'', Y'' among the second-order equations: each consequence is first order
for i in range(len(so)):
    for j in range(len(so)):
        for kk in range(len(so)):
            if len({i, j, kk}) < 3 or i > j:
                continue
            s2 = sp.solve([first[so[i]], first[so[j]]], [Xpp, Ypp], dict=True)
            if len(s2) == 1 and Xpp in s2[0] and Ypp in s2[0]:
                name = 'elim(%s,%s->%s)' % (so[i], so[j], so[kk])
                first[name] = sp.expand(sp.simplify(sp.numer(sp.together(first[so[kk]].subs(s2[0])))))
                assert not first[name].has(Xpp) and not first[name].has(Ypp)
                fo.append(name)
print('first-order equations after elimination:', fo)
FX = (m0 * (m0 - 2 * r**2) * Xf + (kap * r**2 * (r**2 - m0) + 4 * m0 * r**2 - 3 * r**4) * Yf) / (m0 * r * (r**2 - m0))
FY = m0 * (Xf - Yf) / (r * (r**2 - m0))
found = None
for i in range(len(fo)):
    for j in range(i + 1, len(fo)):
        s_ = sp.solve([first[fo[i]], first[fo[j]]], [Xp, Yp], dict=True)
        if len(s_) == 1 and Xp in s_[0] and Yp in s_[0]:
            found = (fo[i], fo[j], s_[0])
            break
    if found:
        break
assert found is not None
assert sp.simplify(found[2][Xp] - FX) == 0 and sp.simplify(found[2][Yp] - FY) == 0, found
FXp = sp.diff(FX, r).subs({sp.Derivative(Xf, r): FX, sp.Derivative(Yf, r): FY})
FYp = sp.diff(FY, r).subs({sp.Derivative(Xf, r): FX, sp.Derivative(Yf, r): FY})
for k, v in first.items():
    w = v.subs({Xpp: FXp, Ypp: FYp}).subs({Xp: FX, Yp: FY})
    assert sp.simplify(w) == 0, k
print('PASS with f_tr = 0 and F^a_a = -2F, the %s and %s equations are solved uniquely by the flow eq iii-f3-3-1,'
      ' and every equation holds on it (symbolic kappa)' % (found[0], found[1]))
