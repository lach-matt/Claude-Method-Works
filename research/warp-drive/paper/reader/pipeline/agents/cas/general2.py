exec(open('general.py').read().split("for A in range(3):\n    print('C1'")[0])
# leaf Ricci
def Riem_l(): pass
RicL=sp.zeros(3,3)
for A in range(3):
  for B in range(3):
    e=0
    for C in range(3):
      e+=Gl[C][A][B].diff(Y[C])-Gl[C][A][C].diff(Y[B])
      for D in range(3):
        e+=Gl[C][C][D]*Gl[D][A][B]-Gl[C][B][D]*Gl[D][A][C]
    RicL[A,B]=e
HessW=sp.Matrix(3,3,lambda A,B: W.diff(Y[A]).diff(Y[B])-sum(Gl[C][A][B]*dW[C] for C in range(3)))
Lchi=sp.Matrix(3,3,lambda A,B: E3(chi[A,B])+sum(b[C].diff(Y[A])*chi[C,B]+b[C].diff(Y[B])*chi[A,C] for C in range(3)))
def mixed(M,N): # (M.N)_AB = M_A^C N_CB
    return sp.Matrix(3,3,lambda A,B: sum(M[A,D]*Gi[D,C]*N[C,B] for C in range(3) for D in range(3)))
CN=mixed(chi,chib)+mixed(chib,chi)
e2W=sp.exp(2*W)
C3=sp.Matrix(3,3,lambda A,B: sp.exp(-2*W)/2*(chib[A,B].diff(v)+Lchi[A,B]+trchi*chib[A,B]+trchib*chi[A,B]-2*CN[A,B]) - 2*HessW[A,B]-2*dW[A]*dW[B]-2*zeta[A]*zeta[B]+RicL[A,B])
for A in range(3):
  for B in range(A,3):
    print('C3',A,B, sp.simplify(at(C3[A,B])-RF(eA[A],eA[B])))
inner=lambda p,q: sum(Gi[A,B]*p[A]*q[B] for A in range(3) for B in range(3))
LapW=sum(Gi[A,B]*HessW[A,B] for A in range(3) for B in range(3))
# div zeta
divz=sum(sum(Gi[A,C]*zeta[A] for A in range(3)).diff(Y[C]) for C in range(3)) + sum(Gl[C][C][D]*sum(Gi[D,A]*zeta[A] for A in range(3)) for C in range(3) for D in range(3))
chichib=sum(chi[A,B]*Gi[B,C]*chib[C,D]*Gi[D,A] for A in range(3) for B in range(3) for C in range(3) for D in range(3))
C4=-2*E3(W.diff(v))-E3(trchi)-chichib+2*e2W*(LapW-divz+2*inner(dW,dW)-4*inner(zeta,dW)-2*inner(zeta,zeta))
print('C4', sp.simplify(at(C4)-RF(e3,e4)))
C44=-trchi.diff(v)+2*W.diff(v)*trchi-sum(chi[A,B]*Gi[B,C]*chi[C,D]*Gi[D,A] for A in range(3) for B in range(3) for C in range(3) for D in range(3))
C33=-E3(trchib)+2*E3(W)*trchib-sum(chib[A,B]*Gi[B,C]*chib[C,D]*Gi[D,A] for A in range(3) for B in range(3) for C in range(3) for D in range(3))
print('C44', sp.simplify(at(C44)-RF(e4,e4)))
print('C33', sp.simplify(at(C33)-RF(e3,e3)))
