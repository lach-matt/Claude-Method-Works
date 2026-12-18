import sympy as sp
exec(open('sos.py').read().split("fQ=")[0])
Qc=sp.simplify(Q.subs(lam,-p**2/2))
print(Qc)
for idx in [[0],[1],[2],[0,1],[0,2],[1,2],[0,1,2]]:
    m=sp.factor(Qc.extract(idx,idx).det()); print(idx,m)
# check identity
z=sp.Matrix([a**2,a*b,b**2])
print('identity ok:',sp.expand((z.T*Qc*z)[0]-c0)==0)
