import numpy as np
# plain waves round Tangherlini's hole (r_h=1), known stable. r=1/y, y in [0,1]; time T = v - h(r).
def cheb(N):
    t=np.cos(np.pi*np.arange(N+1)/N); c=np.hstack([2,np.ones(N-1),2])*(-1)**np.arange(N+1); T=np.tile(t,(N+1,1)).T; D=np.outer(c,1/c)/(T-T.T+np.eye(N+1)); return (D-np.diag(D.sum(1)))*2,(t+1)/2
def rates(N,l,hyper):
    D,y=cheb(N); D2=D@D; L=l*(l+2); I=np.eye(N+1); d=np.diag
    # phi = e^{Om T} y^{3/2} u(y)  (falls as r^-3/2).  In v: f u''.. ; H=dh/dr: hyper: H=2(1+...) so that slices reach the far light cone
    # wave eq with phi=e^{Om(v-h)}P(r):  P' -> P'-Om H P
    r=np.where(y>0,1/np.maximum(y,1e-300),np.inf)
    # coefficients in y: d/dr=-y^2 d/dy ; f=1-y^2 (5D: 1-r^-2)
    f=1-y**2; 
    # f P''+(f'+3f/r)P'+2Om P'+3Om/r P-L/r^2 P=0, f'=2y^3
    # P=y^{3/2}u: Pr=-y^2(y^{3/2}u)_y ; divide by y^{3/2}*y^2
    # Pr = -y^{3/2}( y^2 u' + 3/2 y u ); Prr = y^{3/2}( y^4u''+ (2y^3+3y^3) u' + (15/4) y^2 u )  
    A0=d(f*y**2)@D2+d(f*5*y-(2*y**3+3*f*y))@D+d(f*15/4-(2*y**2+3*f)*1.5-L)
    # Om terms (over y^{3/2} y^2): 2Pr+3yP -> -2 y^2u' -3y u+3y u = -2 y^2 u' -> /y^2: -2u'
    A1=-2*D; A2=0*I
    if hyper:
        # H=2+a*0: T=v-2r-ln.. ; choose H(r)=2/f_ like: H=2(1+y^2) (regular at the horizon, outgoing far: 2/f - O(y^4))
        H=2*(1+y**2); Hr=-y**2*4*y       # dH/dr
        # P->P'-Om H P : f(P''-2Om H P'-Om Hr P+Om^2H^2P)+(f'+3f y)(-Om H P)+2Om(-Om H P)
        # over y^{3/2}y^2 : f*(-2H)(-(u'+1.5u/y)) + [-f Hr-(2y^3+3f y)H]u/y^2 ; Om^2: (f H^2-2H)/y^2
        A1=A1+d(2*f*H)@D+d(np.where(y>0,(3*f*H*y-f*Hr-(2*y**3+3*f*y)*H)/np.maximum(y,1e-9)**2,0)); A1[y==0]=(-2*D+d(2*f*H)@D)[y==0]
        A2=d((f*4*(1+y**2)**2-4*(1+y**2))/np.maximum(y,1e-9)**2*(y>0)+ (y==0)*4.)      # (1-y^2)(1+y^2)-1=-y^4 ... 4(1+y^2)(f(1+y^2)-1)=-4(1+y^2)y^4 -> over y^2
        A2=d(-4*(1+y**2)*y**2)
        lin=(3*f*H*y-f*Hr-(2*y**3+3*f*y)*H)   # = 4 f y^3-2y^3 H
        A1=-2*D+d(2*f*H)@D+d(4*f*y-2*y*H)
    n=N+1; Z=np.zeros((n,n))
    if not hyper: A0[-1]=0; A0[-1,-1]=1; A1[-1]=0      # u=0 far away
    s=1.37; M=A0+s*A1+s*s*A2; B1=-np.linalg.solve(M,A1+2*s*A2); B2=-np.linalg.solve(M,A2); mu=np.linalg.eigvals(np.block([[B1,B2],[I,Z]])); mu=mu[np.abs(mu)>1e-6]; w=s+1/mu
    return w[np.argsort(-w.real)]
for l in (0,2):
    for N in (16,32,48):
        a=rates(N,l,False); b=rates(N,l,True); print(l,N,'ingoing time:',np.round(a[a.imag>=0][:4],3),'| leaning slices:',np.round(b[b.imag>=0][:4],4))
