import numpy as np, time, sys
from edge_gen import fM,fC
from edge3 import outside, box, wind
"""as edge3, with N taken from the constraint at every point: y=(S,F,b,b')"""
def M4(R,W,A0,A1,A2,rh,s,L):
    m=fM(R,W,A0,A1,A2,rh,s,L,1.); C=fC(R,W,A0,A1,A2,rh,s,L,1.); n=len(s); M=np.empty((n,4,4),complex)
    for i in range(4):
        q=m[5*(i+1)]/C[0]
        for k in range(4): M[:,i,k]=m[5*(i+1)+k+1]-q*C[k+1]
    return M
STEP=.25; ORD=3
def start(R,cth,sg,L,order,h=.02):
    """the two outgoing (falling) solutions far out, to a set order in 1/R: y=[I;X] in the order (S,b | F,b')"""
    p=[0,2,1,3]
    def M_(R): W,A,A1,A2=outside(R,cth); return M4(R,W,A,A1,A2,0.,sg,L)[:,p][:,:,p],W,A
    def X(k,R):
        M,W,A=M_(R)
        if k==0:
            w,v=np.linalg.eig(M); o=np.argsort(np.abs(w+(sg/A)[:,None]),axis=1)[:,:2]; V=np.stack([v[i][:,o[i]] for i in range(len(sg))]); return V[:,2:]@np.linalg.inv(V[:,:2])
        D=(X(k-1,R*(1+h))-X(k-1,R*(1-h)))/(2*h*R)*W; Z=X(k-1,R); a,b,c,d=M[:,:2,:2],M[:,:2,2:],M[:,2:,:2],M[:,2:,2:]; I=np.eye(2)
        for _ in range(4):
            F=c+d@Z-Z@a-Z@b@Z-D; P=d-Z@b; Q=a+b@Z          # P dZ - dZ Q = -F
            K=np.einsum('nij,kl->nikjl',P,I)-np.einsum('ij,nlk->nikjl',I,Q); Z=Z+np.linalg.solve(K.reshape(-1,4,4),-F.reshape(-1,4,1)).reshape(-1,2,2)
        return Z
    Z=X(order,R); y=np.empty((len(sg),4,2),complex); y[:,[0,2]]=np.eye(2); y[:,[1,3]]=Z; return y
class Prob:
    def __init__(s,th,l,nin=500,dl=.25,far=12.,q=.01,rb=None):
        s.th,s.l,s.L=th,l,l*(l+2.); s.cth=np.cos(th); s.sth=np.sin(th); s.rb=s.cth**-.5; s.far=far; s.nin,s.dl,s.q=nin,dl,q
        ph=np.linspace(0,th,20001); g=.5*np.cos(ph)**-1.5; s.xb=np.sum((g[1:]+g[:-1])/2)*(ph[1]-ph[0])
        n=2*nin; u=np.linspace(0,1,n+1); xx=s.xb*(u-1j*dl*np.sin(np.pi*u)); R=np.empty(n+1,complex); W=R.copy(); a,b=1+0j,0j; R[0],W[0]=a,b
        for k in range(n):
            h=(xx[k+1]-xx[k])/3
            for _ in range(3):
                k1=(b,2/a**5);k2=(b+h/2*k1[1],2/(a+h/2*k1[0])**5);k3=(b+h/2*k2[1],2/(a+h/2*k2[0])**5);k4=(b+h*k3[1],2/(a+h*k3[0])**5); a,b=a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),b+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
            R[k+1],W[k+1]=a,b
        s.xi,s.Ri,s.Wi=xx[::-1],R[::-1],W[::-1]
    def dets(s,sg):
        sg=np.asarray(sg,complex); smin,smax=max(np.abs(sg).min(),.05),np.abs(sg).max(); rb=s.rb; R0=max(s.far*max(1,s.l/3)/(s.sth*smin),20.); L=s.L
        W,A,A1,A2=outside(R0,s.cth); M=M4(R0,W,A,A1,A2,0.,sg,L); y=np.empty((len(sg),4,2),complex)
        y=start(R0,s.cth,sg,L,ORD)
        # nodes outside: x-like steps
        g=[0.]
        while g[-1]<R0-rb: d=g[-1]; g.append(d+min(s.q*(d+.3*s.sth),STEP/(smax*s.sth)*np.sqrt(max((1-2*s.cth/(rb+d)**2+1/(rb+d)**4),s.sth**2)) ))
        g=np.array(g[::-1]); g[0]=R0-rb; s.steps=len(g); I=np.eye(4)
        def f(R,y):
            W,A,A1,A2=outside(R,s.cth); return ((M4(R,W,A,A1,A2,0.,sg,L)+(sg/A)[:,None,None]*I)@y)/W
        for k in range(len(g)-1):
            Ra,Rb=rb+g[k],rb+g[k+1]+1e-13; h=Rb-Ra; m=(Ra+Rb)/2; k1=f(Ra,y);k2=f(m,y+h/2*k1);k3=f(m,y+h/2*k2);k4=f(Rb,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            if k%20==0: y=y/np.abs(y).max(axis=(1,2))[:,None,None]
        G=lambda i,y:M4(s.Ri[i],s.Wi[i],1.,0.,0.,-6/s.Ri[i]**6,sg,L)@y
        for k in range(s.nin):
            i=2*k; h=s.xi[i+2]-s.xi[i]; hm=s.xi[i+1]-s.xi[i]; k1=G(i,y);k2=G(i+1,y+hm*k1);k3=G(i+1,y+hm*k2);k4=G(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            if k%20==0: y=y/np.abs(y).max(axis=(1,2))[:,None,None]
        return y[:,0,0]*y[:,3,1]-y[:,0,1]*y[:,3,0], y[:,2,0]*y[:,1,1]-y[:,2,1]*y[:,1,0]
    def newton(s,z,par=0,mx=.15):
        for _ in range(30):
            h=1e-5; v=s.dets(np.array([z,z+h,z-h]))[par]; d=v[0]/((v[1]-v[2])/(2*h)); d=d if abs(d)<mx else d/abs(d)*mx; z=z-d
            if abs(d)<1e-8: return z
        return None
if __name__=='__main__':
    t=time.time()
    for deg in (80.,60.,30.):
        for q,nin in ((.02,300),(.01,500),(.005,1000)): P=Prob(np.radians(deg),3,nin=nin,q=q); print(deg,q,P.newton({80.:.2536+1.8012j,60.:.258+1.805j,30.:.177+1.953j}[deg]),P.steps,'%.0fs'%(time.time()-t),flush=True)
    for deg in (60.,20.):
        for l in (2,3,4):
            P=Prob(np.radians(deg),l,q=.02,nin=400); c=box(.01,2.6,.03,4.2,n=40,m=700); e,o=P.dets(c); print(deg,l,'even',wind(e),'odd',wind(o),P.steps,'%.0fs'%(time.time()-t),flush=True)
