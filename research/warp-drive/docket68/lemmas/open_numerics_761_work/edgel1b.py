from edge4 import *
from wind4 import adapt,boxl
"""one lobe: three combinations no change of coordinates touches, (N,S,F with the flux's part taken out), and the constraint on them"""
def Q3(R,W,W1,A0,A1,A2,rh,s,chk=False):
    m=fM(R,W,A0,A1,A2,rh,s,3.,1.); n=len(s); M=np.empty((n,5,5),complex)
    for i in range(5):
        for k in range(5): M[:,i,k]=m[5*i+k]
    al=A1/A0; al1=A2/A0-al**2; T=np.zeros((n,3,5),complex); D=T.copy()
    T[:,0,0]=1; T[:,0,3]=-R*R*s*s/A0**2; T[:,0,4]=al*R*R; D[:,0,3]=-s*s*(2*R*W/A0**2-2*R*R*al/A0**2); D[:,0,4]=al1*R*R+2*al*R*W
    T[:,1,1]=1; T[:,1,3]=s*(2*R*W-2*R*R*al); T[:,1,4]=2*R*R*s; D[:,1,3]=s*(2*W*W+2*R*W1-4*R*W*al-2*R*R*al1); D[:,1,4]=4*R*W*s
    T[:,2,2]=1; T[:,2,3]=1; T[:,2,4]=R*W; D[:,2,4]=W*W+R*W1
    K=D+T@M; Q=K[:,:,:3]
    if chk:
        C=np.stack([q+0*s for q in fC(R,W,A0,A1,A2,rh,s,3.,1.)],-1); res=K-Q@T; res=res-(res[:,:,3:4]/np.where(np.abs(C[:,3:4])>0,C[:,3:4],1)[:,None,:])*0
        # what is left must be a multiple of the constraint row (with its invariant form)
        ci=C[:,:3]; full=np.einsum('ni,nik->nk',ci,T); return np.abs(res).max()/np.abs(K).max(), np.abs(full-C).max()/np.abs(C).max()
    return Q
def cn(R,W,A0,A1,A2,rh,s): return np.stack([q+0*s for q in fC(R,W,A0,A1,A2,rh,s,3.,1.)[:3]],-1)
oW1=lambda R,cth:(4*cth/R**3-4/R**5)/2
class P1(Prob):
    def dets(s,sg):
        sg=np.asarray(sg,complex); smin,smax=max(np.abs(sg).min(),.05),np.abs(sg).max(); rb=s.rb; R0=max(s.far/(s.sth*smin),20.)
        W,A,A1,A2=outside(R0,s.cth); M=Q3(R0,W,oW1(R0,s.cth),A,A1,A2,0.,sg); C=cn(R0,W,A,A1,A2,0.,sg); s.c2=0; y=np.empty((len(sg),3),complex)
        for i in range(len(sg)):
            w,v=np.linalg.eig(M[i]); q=np.abs(C[i]@v)/np.linalg.norm(C[i]); k=np.argmin(np.abs(w+sg[i]/A)*np.abs(A/sg[i])+10*q); v=v[:,k]; y[i]=v/v[1]
        s.c0=np.abs(np.einsum('ni,ni->n',C,y)).max()
        g=[0.]
        while g[-1]<R0-rb: d=g[-1]; g.append(d+min(s.q*(d+.3*s.sth),.25/(smax*s.sth)*np.sqrt(max((1-2*s.cth/(rb+d)**2+1/(rb+d)**4),s.sth**2)) ))
        g=np.array(g[::-1]); g[0]=R0-rb; I=np.eye(3)
        def f(R,y): W,A,A1,A2=outside(R,s.cth); return np.einsum('nij,nj->ni',Q3(R,W,oW1(R,s.cth),A,A1,A2,0.,sg)+(sg/A)[:,None,None]*I,y)/W
        for k in range(len(g)-1):
            Ra,Rb=rb+g[k],rb+g[k+1]+1e-13; h=Rb-Ra; m=(Ra+Rb)/2; k1=f(Ra,y);k2=f(m,y+h/2*k1);k3=f(m,y+h/2*k2);k4=f(Rb,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            W,A,A1,A2=outside(Rb,s.cth); C=cn(Rb,W,A,A1,A2,0.,sg); y=y-C.conj()*(np.einsum('ni,ni->n',C,y)/(np.abs(C)**2).sum(1))[:,None]
            if k%20==0: y=y/np.abs(y).max(axis=1)[:,None]
        C=cn(rb,s.sth,1.,0.,0.,0.,sg); s.c1=(np.abs(np.einsum('ni,ni->n',C,y))/np.abs(C).max(1)/np.abs(y).max(1)).max()
        G=lambda i,y:np.einsum('nij,nj->ni',Q3(s.Ri[i],s.Wi[i],2/s.Ri[i]**5,1.,0.,0.,-6/s.Ri[i]**6,sg),y)
        for k in range(s.nin):
            i=2*k; h=s.xi[i+2]-s.xi[i]; hm=s.xi[i+1]-s.xi[i]; k1=G(i,y);k2=G(i+1,y+hm*k1);k3=G(i+1,y+hm*k2);k4=G(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            C=cn(s.Ri[i+2],s.Wi[i+2],1.,0.,0.,-6/s.Ri[i+2]**6,sg); e_=np.einsum('ni,ni->n',C,y)/(np.abs(C)**2).sum(1); s.c2=max(getattr(s,'c2',0),float((np.abs(e_)*np.abs(C).max(1)/np.abs(y).max(1)).max())); y=y-C.conj()*e_[:,None]
            if k%20==0: y=y/np.abs(y).max(axis=1)[:,None]
        return y[:,1],y[:,2]
if __name__=='__main__':
    s=np.array([.3+1.1j,.02+2j])
    for R in (1.3,3.,20.): W,A,A1,A2=outside(R,np.cos(.9)); print('outside %.1e %.1e'%Q3(R,W,oW1(R,np.cos(.9)),A,A1,A2,0.,s,True),end=' ')
    R=1.2; print('dust %.1e %.1e'%Q3(R,np.sqrt(1-R**-4),2/R**5,1.,0.,0.,-6/R**6,s,True))
    y=np.linspace(.12,3,1200)
    for deg in (60.,20.):
        P=P1(np.radians(deg),1,q=.02,nin=400,far=12.)
        for e0 in (.3,.05,.01): e,o=P.dets(e0+1j*y); d=np.abs(np.angle(e[1:]/e[:-1])); k=np.argsort(-d)[:4]; print(deg,e0,'max',d.max().round(3),'at',np.sort(y[k]).round(3),'constraint %.0e %.0e %.0e'%(P.c0,P.c1,P.c2))
