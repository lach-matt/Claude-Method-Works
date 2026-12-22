import mpmath as mp, random
mp.mp.dps=30
random.seed(3)
for _ in range(4):
  u=mp.mpf(-3)+random.random(); v=1+random.random(); x=mp.mpf(2*random.random()-1)
  R=mp.mpf(2)+random.random(); P=random.random()-.5; Q=random.random()-.5; W=random.random()-.5; s=random.random()-.5
  S=P+Q; w=1-x**2; b=w*s; Om2=mp.e**(2*W)
  Gx=R**2*mp.e**(-2*S)/(4*w)
  g=mp.zeros(5,5)
  g[0,1]=g[1,0]=-2*Om2; g[0,0]=Gx*b**2; g[0,2]=g[2,0]=-Gx*b; g[2,2]=Gx
  g[3,3]=R**2*(1+x)*mp.e**(2*P)/2; g[4,4]=R**2*(1-x)*mp.e**(2*Q)/2
  f=1-1/u**2; c=f/2   # f(-u) = 1-(-u)^-2
  T=mp.matrix([c,1,c*b,0,0]); nT=2*mp.sqrt(c)*mp.sqrt(Om2)
  print('g(T,T)+|T|^2 =',mp.nstr((T.T*g*T)[0]+nT**2,5))
  E0=T/nT; gE0=g*E0
  k=g+2*gE0*gE0.T
  ki=k**-1
  rho=R**4/mp.sqrt(72)
  K12=mp.matrix([0,0,0,(1+x)/2,0])
  Tt=2*R**2*(K12*K12.T)/rho
  n2=sum(ki[a,cc]*ki[bb,d]*Tt[a,bb]*Tt[cc,d] for a in range(5) for bb in range(5) for cc in range(5) for d in range(5))
  print('norm',mp.nstr(mp.sqrt(n2),12),' claimed',mp.nstr((1+x)*mp.e**(-2*P)/rho,12))
