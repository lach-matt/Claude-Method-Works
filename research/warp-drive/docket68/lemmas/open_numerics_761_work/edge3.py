import numpy as np, time
from edge_gen import fM,fC
"""the thick throat of dust (angles -th..th, alike sides) with empty space outside; clock: the dust's own (A=1 inside), a=1"""
NR=[2,3]
def coef(R,W,A0,A1,A2,rh,s,L):
    m=fM(R,W,A0,A1,A2,rh,s,L,1.); n=len(s); M=np.empty((n,5,5),complex)
    for i in range(5):
        for k in range(5): M[:,i,k]=m[5*i+k]
    return M
def cons(R,W,A0,A1,A2,rh,s,L): return np.stack([q+0*s for q in fC(R,W,A0,A1,A2,rh,s,L,1.)],-1)
def outside(R,cth):
    M=2*cth; f=1-M/R**2+1/R**4; f1=2*M/R**3-4/R**5; f2=-6*M/R**4+20/R**6; k=1/np.sqrt(1-cth*cth); W=np.sqrt(f); A=W*k; return W,A,k*f1/2,k*W*f2/2      # A'=dA/dx = (A_R) W ; A_R=k f1/(2W)
class Prob:
    def __init__(s,th,l,far=40.,nout=6000,nin=1500,dl=.25):
        s.th,s.l,s.L=th,l,l*(l+2.); s.cth=np.cos(th); s.sth=np.sin(th); s.rb=s.cth**-.5; s.far=far; s.nout,s.nin,s.dl=nout,nin,dl
        # inside path: x from x_b to 0 on an arc below the real line
        ph=np.linspace(0,th,20001); g=.5*np.cos(ph)**-1.5; s.xb=np.sum((g[1:]+g[:-1])/2)*(ph[1]-ph[0])
        n=2*nin; u=np.linspace(0,1,n+1); xx=s.xb*(u-1j*dl*np.sin(np.pi*u)); R=np.empty(n+1,complex); W=R.copy(); a,b=1+0j,0j; R[0],W[0]=a,b
        for k in range(n):
            h=(xx[k+1]-xx[k])/3
            for _ in range(3):
                k1=(b,2/a**5);k2=(b+h/2*k1[1],2/(a+h/2*k1[0])**5);k3=(b+h/2*k2[1],2/(a+h/2*k2[0])**5);k4=(b+h*k3[1],2/(a+h*k3[0])**5); a,b=a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),b+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
            R[k+1],W[k+1]=a,b
        s.xi,s.Ri,s.Wi=xx[::-1],R[::-1],W[::-1]
    def start(s,sg):
        R=s.Rmax; W,A,A1,A2=outside(R,s.cth); M=coef(R,W,A,A1,A2,0.,sg,s.L); C=cons(R,W,A,A1,A2,0.,sg,s.L); y=np.empty((len(sg),5,2),complex)
        for i in range(len(sg)):
            w,v=np.linalg.eig(M[i]); q=np.abs(C[i]@v)/np.linalg.norm(C[i]); o=[k for k in np.argsort(w.real)]; o=sorted(range(5),key=lambda k:(w[k].real+0*q[k]))
            # the two falling directions that keep the constraint: project the falling space (3) on C.y=0
            V=v[:,o[:3]]; cv=C[i]@V; u,sv,vh=np.linalg.svd(cv[None,:]); y[i]=V@vh[1:].conj().T; y[i]=y[i]@np.linalg.inv(y[i][NR])     # F and b set to (1,0),(0,1): smooth in the rate
        return y
    def dets(s,sg):
        sg=np.asarray(sg,complex); s.Rmax=s.far/ s.sth/np.maximum(np.min(np.abs(sg)),.3) if s.sth<1 else s.far; s.Rmax=max(s.Rmax,30.)
        y=s.start(sg); rb,far,n=s.rb,s.Rmax,s.nout
        # outside: steps shorter near the dust and never longer than a third of a wave
        e=.3*s.sth+1e-3; smax=np.abs(sg).max(); g=[0.]; q=6./n if n>100 else .003
        while g[-1]<far-rb: g.append(g[-1]+min(q*(g[-1]+e),.35/(smax*s.sth)))
        g=np.array(g[::-1]); R=np.empty(2*len(g)-1); R[::2]=rb+g; R[1::2]=rb+(g[1:]+g[:-1])/2; s.steps=len(g)
        def f(i,y):
            W,A,A1,A2=outside(R[i],s.cth); return ((coef(R[i],W,A,A1,A2,0.,sg,s.L)+(sg/A)[:,None,None]*np.eye(5))@y)/W
        W_=lambda i:1.
        e0=1e-9
        for k in range(len(g)-1):
            i=2*k; h=R[i+2]-R[i]
            if i+2==len(R)-1: R[i+2]=rb*(1+1e-12)
            k1=f(i,y);k2=f(i+1,y+h/2*k1);k3=f(i+1,y+h/2*k2);k4=f(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            if k%20==0: y=y/np.abs(y).max(axis=(1,2))[:,None,None]
        s.keepC=np.abs(cons(rb,s.sth,1.,0.,0.,0.,sg,s.L)[:,None,:]@y).max()
        g=lambda i,y:coef(s.Ri[i],s.Wi[i],1.,0.,0.,-6/s.Ri[i]**6,sg,s.L)@y
        for k in range(s.nin):
            i=2*k; h=s.xi[i+2]-s.xi[i]; k1=g(i,y); hm=h
            k2=g(i+1,y+(s.xi[i+1]-s.xi[i])*k1);k3=g(i+1,y+(s.xi[i+1]-s.xi[i])*k2);k4=g(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            if k%20==0: y=y/np.abs(y).max(axis=(1,2))[:,None,None]
        s.keepC2=np.abs(cons(1.,0.,1.,0.,0.,-6.,sg,s.L)[:,None,:]@y).max()
        return y[:,1,0]*y[:,4,1]-y[:,1,1]*y[:,4,0], y[:,3,0]*y[:,2,1]-y[:,3,1]*y[:,2,0]
    def newton(s,z,par=0):
        for _ in range(25):
            h=1e-5; v=s.dets(np.array([z,z+h,z-h]))[par]; d=v[0]/((v[1]-v[2])/(2*h)); d=d if abs(d)<.15 else d/abs(d)*.15; z=z-d
            if abs(d)<1e-8: return z
        return None
def box(x0,x1,y0,y1,n=60,m=400):
    a=np.linspace(0,1,n); b=np.linspace(0,1,m); return np.concatenate([x0+(x1-x0)*a+1j*y0, x1+1j*(y0+(y1-y0)*a)[1:], (x1-(x1-x0)*a)[1:]+1j*y1, x0+1j*(y1-(y1-y0)*b)[1:]])
def wind(v): d=np.angle(v[1:]/v[:-1]); return round(float(d.sum()/(2*np.pi)),3),round(float(np.abs(d).max()),2)
if __name__=='__main__':
    t=time.time()
    for deg in (88.,80.,70.):
        P=Prob(np.radians(deg),3); z=P.newton(.2536+1.8012j); print(deg,'l=3',z,'constraint kept to %.1e %.1e'%(P.keepC,P.keepC2),'%.0fs'%(time.time()-t),flush=True)
