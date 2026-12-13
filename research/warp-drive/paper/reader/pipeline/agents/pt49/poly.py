import sympy as sp
i, k, h, e, v = sp.symbols('iota kappa h e v')
M = sp.Matrix([
 [h*(k - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*k],
 [2*e*(i+1), h*(k+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*k*(h+v)],
 [-2*e, -2*(e*v+h), h*(k-1-i**2+2*i) - 2*v*(i-3)]])
P = sp.expand(M.det())
Pv = P.subs({v: sp.Rational(1,2)})
Pv = sp.expand(Pv)
import pickle
pickle.dump((P,Pv), open('P.pkl','wb'))
print(sp.Poly(Pv, i).degree())
print(sp.factor(Pv.subs(i,2).subs(k,3)))
# C polynomial l=0
M0 = M[:2,:2].subs(k,0)
P0 = sp.factor(sp.expand(M0.det()).subs(v,sp.Rational(1,2)))
print(P0)
