import sympy as sp, pickle, numpy as np
D={k:sp.sympify(v) for k,v in pickle.load(open('edge.pkl','rb')).items()}
x=sp.Symbol('x'); L=sp.Symbol('L'); s=sp.Symbol('s'); c=sp.Symbol('c',positive=True); R,W,A0,A1,A2,rh=sp.symbols('R W A0 A1 A2 rh')
r=sp.Function('r')(x);A=sp.Function('A')(x);rho=sp.Function('rho')(x); fs=[sp.Function(n)(x) for n in ('N','S','F','b')]; y=sp.symbols('N S F b bp'); d=sp.symbols('dN dS dF dbp')
def j(e):
    e=e.subs(sp.Derivative(fs[3],(x,2)),d[3]).subs(sp.Derivative(fs[3],x),y[4])
    for k in range(3): e=e.subs(sp.Derivative(fs[k],x),d[k])
    for k in range(4): e=e.subs(fs[k],y[k])
    return e.subs(sp.Derivative(A,(x,2)),A2).subs(sp.Derivative(A,x),A1).subs(sp.Derivative(r,x),W).subs(A,A0).subs(r,R).subs(rho,rh)
E={k:j(v) for k,v in D.items()}
sol=sp.solve([E['tth'],E['xth'],E['tx'],E['M']],d,dict=True)[0]
rows=[sol[d[0]],sol[d[1]],sol[d[2]],y[4],sol[d[3]]]
M=sp.Matrix(5,5,lambda i,k:sp.simplify(sp.diff(rows[i],y[k])))
con=sp.expand(E['xx'].subs({d[0]:sol[d[0]],d[2]:sol[d[2]]})); C=[sp.simplify(sp.diff(con,q)) for q in y]
ar=(R,W,A0,A1,A2,rh,s,L,c); from sympy.utilities.lambdify import lambdify
import inspect
fM=lambdify(ar,[M[i,k] for i in range(5) for k in range(5)],'numpy',cse=True); fC=lambdify(ar,C,'numpy',cse=True)
open('edge_gen.py','w').write('from numpy import sqrt\n'+inspect.getsource(fM).replace('_lambdifygenerated','fM')+'\n'+inspect.getsource(fC).replace('_lambdifygenerated','fC'))
print(M); print(C)
# the constraint is kept: d/dx(C.y) proportional to C.y ? check with numbers in the vacuum outside and in the dust
