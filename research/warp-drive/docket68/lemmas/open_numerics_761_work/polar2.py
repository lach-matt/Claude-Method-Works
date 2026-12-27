import sympy as sp, pickle, numpy as np
from sympy import *
D=pickle.load(open('polar.pkl','rb')); E={k:sp.sympify(v) for k,v in D.items()}
t,x,theta=sp.symbols('t x theta'); L=sp.Symbol('L'); c=sp.Symbol('c',positive=True); r=sp.Function('r')(x); Y=sp.Function('Y')(theta)
Yp=sp.diff(Y,theta); R,W=sp.symbols('R W'); names=['H1','H2','HL','HT','b']; Fs=[sp.Function(n)(t,x) for n in names]
u,v=sp.symbols('u v')
def bg(e): return e.subs(sp.Derivative(r,(x,2)),2*c/r**5).subs(sp.Derivative(r,x),W).subs(r,R)
parts={}
e=E[(2,2)].subs(Yp,v*sp.tan(theta)).subs(Y,u); e=sp.expand(sp.simplify(sp.expand(e)))
parts['HT']=e.coeff(v); parts['HL']=e.coeff(u)
for k,n in (((1,1),'H1'),((0,1),'c01'),((0,0),'c00')): parts[n]=sp.expand(E[k].subs(Y,u)).coeff(u)
for k,n in (((1,2),'H2'),((0,2),'c02'),('M','b')): parts[n]=sp.expand(E[k].subs(Yp,u)).coeff(u)
syms={n:sp.symbols(n+'0 '+n+'1 '+n+'2 '+n+'tt') for n in names}
def jets(e,s=None):
    for n,f in zip(names,Fs):
        a0,a1,a2,att=syms[n]
        e=e.subs(sp.Derivative(f,(t,2)),att).subs(sp.Derivative(f,(x,2)),a2).subs(sp.Derivative(f,t,x),a1).subs(sp.Derivative(f,x),a1).subs(sp.Derivative(f,t),a0).subs(f,a0)
    return sp.expand(bg(e))
tt=[syms[n][3] for n in names]
sol=sp.solve([jets(parts[n]) for n in names],tt,dict=True)[0]
out={}
for i,n in enumerate(names):
    e=sp.expand(sol[tt[i]]); out[n]={(m,d):sp.simplify(e.coeff(syms[m][d])) for m in names for d in range(3) if sp.simplify(e.coeff(syms[m][d]))!=0}
con={}
for k in ('c01','c02'):
    e=jets(parts[k]); con[k]={(m,d):sp.simplify(e.coeff(syms[m][d])) for m in names for d in range(3) if sp.simplify(e.coeff(syms[m][d]))!=0}
for n in names: print(n,'tt =',out[n])
print(con)
e=sp.expand(jets(parts['c00']).subs(sol)); con['c00']={(m,d):sp.simplify(e.coeff(syms[m][d])) for m in names for d in range(3) if sp.simplify(e.coeff(syms[m][d]))!=0}
print('c00 after evolution eqs',con['c00'])
pickle.dump((out,con),open('polar_ops.pkl','wb'))
