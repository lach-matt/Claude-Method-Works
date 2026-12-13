import sympy as sp, random
random.seed(7)
u,v,y1,y2,y3=sp.symbols('u v y1 y2 y3')
X=[u,v,y1,y2,y3]; Y=[y1,y2,y3]
def rp(deg=2,s=sp.Rational(1,5)):
    mons=[sp.Integer(1)]+X+[a*b for i,a in enumerate(X) for b in X[i:]]
    if deg>=3: mons+= [a*b*c for i,a in enumerate(X) for j,b in enumerate(X[i:]) for c in X[i+j:]][:15]
    return sum(sp.Rational(random.randint(-9,9),10)*s*m for m in mons)
O2=1+rp(3)            # Omega^2 = e^{2W}
b=[rp(3) for _ in range(3)]
G=sp.zeros(3,3)
for i in range(3):
  for j in range(i,3):
    G[i,j]=G[j,i]=(1 if i==j else 0)+rp(3)
pt={u:sp.Rational(1,7),v:sp.Rational(-1,5),y1:sp.Rational(1,3),y2:sp.Rational(2,9),y3:sp.Rational(-1,4)}
# full metric in coords (u,v,y)
g=sp.zeros(5,5)
g[0,1]=g[1,0]=-2*O2
for A in range(3):
  for B in range(3):
    g[2+A,2+B]=G[A,B]
    g[0,2+B]+= -G[A,B]*b[A]
  g[2+A,0]=g[0,2+A]
g[0,0]=sum(G[A,B]*b[A]*b[B] for A in range(3) for B in range(3))
for B in range(3): g[2+B,0]=g[0,2+B]
# jets at point
def at(e): return sp.nsimplify(e.subs(pt))
g0=g.subs(pt); gi0=g0.inv()
dg=[g.diff(X[m]) for m in range(5)]
dg0=[d.subs(pt) for d in dg]
ddg0=[[dg[m].diff(X[n]).subs(pt) for n in range(5)] for m in range(5)]
dgi0=[-gi0*dg0[m]*gi0 for m in range(5)]
def Gam0(a,bb,c): return sum(gi0[a,d]*(dg0[c][d,bb]+dg0[bb][d,c]-dg0[d][bb,c]) for d in range(5))/2
def dGam0(m,a,bb,c):
    return sum(dgi0[m][a,d]*(dg0[c][d,bb]+dg0[bb][d,c]-dg0[d][bb,c]) + gi0[a,d]*(ddg0[c][m][d,bb]+ddg0[bb][m][d,c]-ddg0[d][m][bb,c]) for d in range(5))/2
GA=[[[Gam0(a,bb,c) for c in range(5)] for bb in range(5)] for a in range(5)]
def Ric0(bb,c):
    return sp.simplify(sum(dGam0(a,a,bb,c)-dGam0(c,a,bb,a) for a in range(5)) + sum(GA[a][a][d]*GA[d][bb][c]-GA[a][c][d]*GA[d][bb][a] for a in range(5) for d in range(5)))
Rc=sp.Matrix(5,5,lambda i,j: Ric0(i,j))
# frame vectors in coords
e3=sp.Matrix([1,0]+[b[A] for A in range(3)]).subs(pt)
e4=sp.Matrix([0,1,0,0,0]); eA=[sp.Matrix([0,0]+[1 if k==A else 0 for k in range(3)]) for A in range(3)]
def RF(P,Q): return sp.simplify((P.T*Rc*Q)[0,0])
# my formulas, symbolic then evaluated
W=sp.log(O2)/2
Gi=G.inv()
def E3(f): return f.diff(u)+sum(b[A]*f.diff(Y[A]) for A in range(3))
chi=sp.Matrix(3,3,lambda A,B: G[A,B].diff(v)/2)
chib=sp.Matrix(3,3,lambda A,B: (E3(G[A,B])+sum(G[C,B]*b[C].diff(Y[A])+G[A,C]*b[C].diff(Y[B]) for C in range(3)))/2)
zeta=[sp.exp(-2*W)*sum(G[A,B]*b[B].diff(v) for B in range(3))/4 for A in range(3)]
# leaf christoffels
Gl=[[[sum(Gi[C,D]*(G[D,A].diff(Y[B])+G[D,B].diff(Y[A])-G[A,B].diff(Y[D])) for D in range(3))/2 for B in range(3)] for A in range(3)] for C in range(3)]
def tr(M): return sum(Gi[A,B]*M[A,B] for A in range(3) for B in range(3))
def divT(M,A): # (div T)_A = nabla_C T_A^C with T_A^C = M_AB Gi^BC
    TAC=lambda a,c: sum(M[a,B]*Gi[B,c] for B in range(3))
    return sum(TAC(A,C).diff(Y[C]) + sum(Gl[C][C][D]*TAC(A,D) - Gl[D][C][A]*TAC(D,C) for D in range(3)) for C in range(3))
trchi=tr(chi); trchib=tr(chib)
dW=[W.diff(Y[A]) for A in range(3)]
C1=[ (zeta[A]).diff(v)+trchi*zeta[A]-W.diff(Y[A]).diff(v)+trchi*dW[A]+divT(chi,A)-trchi.diff(Y[A]) for A in range(3)]
Lzeta=[E3(zeta[A])+sum(b[B].diff(Y[A])*zeta[B] for B in range(3)) for A in range(3)]
C2=[ -Lzeta[A]-trchib*zeta[A]-E3(W).diff(Y[A])+trchib*dW[A]+divT(chib,A)-trchib.diff(Y[A]) for A in range(3)]
for A in range(3):
    print('C1',A, sp.simplify(at(C1[A])-RF(e4,eA[A])))
    print('C2',A, sp.simplify(at(C2[A])-RF(e3,eA[A])))
