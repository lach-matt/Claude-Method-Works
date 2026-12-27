from edge4 import *
"""one lobe (l=1): the two combinations that no change of coordinates touches"""
def Q2(R,W,W1,A0,A1,A2,rh,s,chk=False):
    M=M4(R,W,A0,A1,A2,rh,s,3.); n=len(s); T=np.zeros((n,2,4),complex); T1=T.copy(); al=A1/A0; al1=A2/A0-al**2
    T[:,0,1]=1;T[:,0,2]=1;T[:,0,3]=R*W; T1[:,0,3]=W*W+R*W1
    T[:,1,0]=1;T[:,1,2]=s*(2*R*W-2*R*R*al);T[:,1,3]=2*R*R*s; T1[:,1,2]=s*(2*W*W+2*R*W1-4*R*W*al-2*R*R*al1);T1[:,1,3]=4*R*W*s
    K=T1+T@M; Q=K[:,:,[1,0]]
    if chk: return np.abs(K-Q@T).max()/np.abs(K).max()
    return Q
def outW1(R,cth): M=2*cth; return (2*M/R**3-4/R**5)/2
class P1(Prob):
    def dets(s,sg):
        sg=np.asarray(sg,complex); smin,smax=max(np.abs(sg).min(),.05),np.abs(sg).max(); rb=s.rb; R0=max(s.far/(s.sth*smin),20.)
        W,A,A1,A2=outside(R0,s.cth); M=Q2(R0,W,outW1(R0,s.cth),A,A1,A2,0.,sg); y=np.empty((len(sg),2),complex)
        for i in range(len(sg)):
            w,v=np.linalg.eig(M[i]); k=np.argmin(np.abs(w+sg[i]/A)); y[i]=v[:,k]/v[1,k]
        g=[0.]
        while g[-1]<R0-rb: d=g[-1]; g.append(d+min(s.q*(d+.3*s.sth),.25/(smax*s.sth)*np.sqrt(max((1-2*s.cth/(rb+d)**2+1/(rb+d)**4),s.sth**2)) ))
        g=np.array(g[::-1]); g[0]=R0-rb; I=np.eye(2)
        def f(R,y): W,A,A1,A2=outside(R,s.cth); return np.einsum('nij,nj->ni',Q2(R,W,outW1(R,s.cth),A,A1,A2,0.,sg)+(sg/A)[:,None,None]*I,y)/W
        for k in range(len(g)-1):
            Ra,Rb=rb+g[k],rb+g[k+1]+1e-13; h=Rb-Ra; m=(Ra+Rb)/2; k1=f(Ra,y);k2=f(m,y+h/2*k1);k3=f(m,y+h/2*k2);k4=f(Rb,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            if k%20==0: y=y/np.abs(y).max(axis=1)[:,None]
        G=lambda i,y:np.einsum('nij,nj->ni',Q2(s.Ri[i],s.Wi[i],2/s.Ri[i]**5,1.,0.,0.,-6/s.Ri[i]**6,sg),y)
        for k in range(s.nin):
            i=2*k; h=s.xi[i+2]-s.xi[i]; hm=s.xi[i+1]-s.xi[i]; k1=G(i,y);k2=G(i+1,y+hm*k1);k3=G(i+1,y+hm*k2);k4=G(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
            if k%20==0: y=y/np.abs(y).max(axis=1)[:,None]
        return y[:,1],y[:,0]
if __name__=='__main__':
    from wind4 import adapt,boxl
    s=np.array([.3+1.1j,.02+2j]); 
    for R in (1.3,3.,20.):
        W,A,A1,A2=outside(R,np.cos(.9)); print('gauge drops out: outside %.1e'%Q2(R,W,outW1(R,np.cos(.9)),A,A1,A2,0.,s,True),end=' ')
    R=1.2; print('in the dust %.1e'%Q2(R,np.sqrt(1-R**-4),2/R**5,1.,0.,0.,-6/R**6,s,True)); t=time.time()
    for deg in (80.,60.,40.,20.,12.):
        P=P1(np.radians(deg),1,q=.02,nin=400,far=12.); c,e,o=adapt(P,boxl(1e-3 if deg>30 else 1e-4,2.6,.12,4.4)); print(deg,1,'even',wind(e),'odd',wind(o),'pts',len(c),'%.0fs'%(time.time()-t),flush=True)
