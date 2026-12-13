import sympy as sp, numpy as np
p,a,b,rho,lam=sp.symbols('p a b rho lam',real=True)
exec(open('sym1.py').read().split("G=sp.expand")[0].split("p,a,b,rho=")[1].split('\n',1)[1])
G=sp.expand(P1**2-8*p**2*(U2*V2+uv**2))
c2,c1,c0=sp.Poly(G,rho).all_coeffs()
c0=sp.expand(c0/4)
P=sp.Poly(c0,a,b)
A=P.coeff_monomial(a**4);B=P.coeff_monomial(a**3*b);C=P.coeff_monomial(a**2*b**2);D=P.coeff_monomial(a*b**3);E=P.coeff_monomial(b**4)
print('A',sp.factor(A));print('B',sp.factor(B));print('C',sp.factor(C));print('D',sp.factor(D));print('E',sp.factor(E))
Q=sp.Matrix([[A,B/2,lam],[B/2,C-2*lam,D/2],[lam,D/2,E]])
fQ=sp.lambdify((p,lam),Q)
for pp in [0.49,0.45,0.4,0.3,0.2,0.1,0.05,0.01]:
    ls=np.linspace(-1,1,40001); best=-1e9;bl=None
    for l in ls:
        m=np.linalg.eigvalsh(np.array(fQ(pp,l),dtype=float)).min()
        if m>best: best=m;bl=l
    print(pp,'best lam',bl,'mineig',best)
print('---- candidates')
cands={'-p^2/2':-p**2/2,'-p^2(1-p)':-p**2*(1-p),'-p^2/2-p^2(1-2p)/2':-p**2/2-p**2*(1-2*p)/2,'-p^2(1-p)^2*2':-2*p**2*(1-p)**2, '-p^2(1-p)+..':-p**2+p**3}
for nm,lf in cands.items():
    Qc=Q.subs(lam,lf); fq=sp.lambdify(p,Qc)
    ps=np.concatenate([np.linspace(1e-4,0.5,5001)])
    mins=[np.linalg.eigvalsh(np.array(fq(x),dtype=float)).min() for x in ps]
    i=int(np.argmin(mins)); print(nm, min(mins), ps[i])
