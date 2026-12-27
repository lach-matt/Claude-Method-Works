import numpy as np, sys
from polar3 import ops, rofx
def mat(l,N,X,a=1.):
    """D=H1+6HL, HL, b on collocation points; Dirichlet at +-X"""
    x,D1,D2=ops(N,X); r,w=rofx(x,a); c=a**4; q=a*a; L=l*(l+2.); I=np.eye(N+1); d=lambda v:np.diag(v*np.ones(N+1)); Z=0*I; w1=d(w/r)@D1
    # b row in H1,HL,b first
    H1c=-q*(-L*r**4-12*r**4+24*c)/(2*L*r**6); H1p=-3*w*q/(L*r); HLc=3*q*(-L*r**4-4*r**4+8*c)/(L*r**6)
    A=np.block([[d(-4*c/r**6), d(48*c/r**6), d(16*L*q/r**6)],
      [d((L-6)/(6*r**2))-w1/2, D2+7*w1-d((L-8)/r**2+4*c/r**6), Z],
      [d(H1c)+d(H1p)@D1, d(HLc-6*H1c)-6*d(H1p)@D1+6*q/L*D2, D2-w1-d(L/r**2)]])
    i=np.concatenate([k*(N+1)+np.arange(1,N) for k in range(3)]); return x,A[np.ix_(i,i)]
if __name__=='__main__':
    for l in (2,3,4,5,8,12):
        for N,X in ((60,12.),(100,12.),(100,30.)):
            x,A=mat(l,N,X); ev=np.linalg.eigvals(A); s=np.sqrt(ev.astype(complex)); s=np.where(s.real<0,-s,s); o=np.argsort(-s.real)[:5]; print(l,N,X,' '.join('%.4f%+.4fi'%(s[k].real,s[k].imag) for k in o))
