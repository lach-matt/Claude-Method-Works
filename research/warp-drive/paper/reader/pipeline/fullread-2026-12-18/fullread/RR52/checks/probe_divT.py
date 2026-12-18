import sympy as sp
th,p1,p2=sp.symbols('theta phi1 phi2',real=True)
c,s=sp.cos(th),sp.sin(th)
a=sp.Function('a')(th); b=sp.Function('b')(th)
gam=sp.diag(1,c**2,s**2); gi=gam.inv(); Y=[th,p1,p2]
G=[[[sp.simplify(sum(gi[A,D]*(sp.diff(gam[D,B],Y[C])+sp.diff(gam[D,C],Y[B])-sp.diff(gam[B,C],Y[D])) for D in range(3))/2) for C in range(3)] for B in range(3)] for A in range(3)]
T=sp.diag(-(a+b),c**2*a,s**2*b)
def cov(i,j,k): return sp.diff(T[j,k],Y[i])-sum(G[l][i][j]*T[l,k]+G[l][i][k]*T[j,l] for l in range(3))
dT=sp.simplify(sum(gi[i,j]*cov(i,j,0) for i in range(3) for j in range(3)))
print(sp.simplify(sp.expand_trig(dT)))
st=((a-b)-3*(a+b)*sp.cos(2*th))/sp.sin(2*th)-sp.diff(a+b,th)
print(sp.simplify(sp.expand_trig(dT-st)))
for tv in [0.3,0.7,1.1]:
  sub={a:sp.Rational(2,3)+sp.I*th, b:sp.Rational(1,5)*th**2}
  e1=(dT.subs(sub).doit()).subs(th,tv); e2=(st.subs(sub).doit()).subs(th,tv)
  print(tv, sp.N(e1), sp.N(e2))
