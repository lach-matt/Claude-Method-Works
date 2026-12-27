import numpy as np, sys, time
"""the same determinant on a path x -> x - i d(x) that keeps off the dust's own resonances R^3 = 2/omega (omega > 0)"""
def path(X,n,dl):
    u=X*np.arange(2*n+1)/(2*n); x=u-1j*dl*(1-np.exp(-u/.4)); dx=1-1j*dl/.4*np.exp(-u/.4)
    # R'=W, W'=2/R^5 along the path, RK4 with steps between half nodes (dense)
    R=np.empty(2*n+1,complex); W=R.copy(); a,b=1+0j,0j; R[0],W[0]=a,b; m=4
    for k in range(2*n):
        h=(x[k+1]-x[k])/m
        for _ in range(m):
            k1=(b,2/a**5); k2=(b+h/2*k1[1],2/(a+h/2*k1[0])**5); k3=(b+h/2*k2[1],2/(a+h/2*k2[0])**5); k4=(b+h*k3[1],2/(a+h*k3[0])**5)
            a,b=a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),b+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        R[k+1],W[k+1]=a,b
    return u[::-1],x[::-1],dx[::-1],R[::-1],W[::-1]
P={}
def dets(sig,l,X=30.,n=3000,dl=.3,pw=None):
    key=(X,n,dl); 
    if key not in P: P[key]=path(*key)
    u,x,dx,r,w=P[key]; L=l*(l+2.); sg=np.asarray(sig,complex)[:,None]; s=sg*sg; h=-X/n
    r5=r**5; R6=r5*r; r2=r*r
    y=np.zeros((4,len(sig),2),complex); s0=sg[:,0]
    y[0,:,0]=1; y[1,:,0]=-(s0+3.5/x[0]); y[2,:,1]=1; y[3,:,1]=-(s0-.5/x[0])
    a0=(L-8)/r2+4/R6; H1c=-(-L*r**4-12*r**4+24)/(2*L*R6); H1p=-3*w/(L*r); HLc=3*(-L*r**4-4*r**4+8)/(L*R6)-6*H1c; Lr=L/r2; wr=w/r; l6=(L-6)/(6*r2)
    def f(i,y):
        up_=y[1]; bp=y[3]; den=s*R6[i]+4; N_=48*y[0]+16*L*y[2]; D=N_/den; Dp=(48*up_+16*L*bp)/den-D*6*s*r5[i]*w[i]/den
        upp=(s+a0[i])*y[0]-7*wr[i]*up_-l6[i]*D+wr[i]/2*Dp
        bpp=(s+Lr[i])*y[2]+wr[i]*bp-6/L*upp-HLc[i]*y[0]-H1c[i]*D-H1p[i]*(Dp-6*up_)
        return (np.stack([up_,upp,bp,bpp])+sg*y)*dx[i]
    for k in range(n):
        i=2*k; k1=f(i,y); k2=f(i+1,y+h/2*k1); k3=f(i+1,y+h/2*k2); k4=f(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
        if k%50==0: y=y/np.abs(y).max(axis=(0,2))[None,:,None]
    return y[1,:,0]*y[3,:,1]-y[1,:,1]*y[3,:,0], y[0,:,0]*y[2,:,1]-y[0,:,1]*y[2,:,0]
def box(x0,x1,y0,y1,n=60,m=400):
    a=np.linspace(0,1,n); b=np.linspace(0,1,m); return np.concatenate([x0+(x1-x0)*a+1j*y0, x1+1j*(y0+(y1-y0)*a)[1:], (x1-(x1-x0)*a)[1:]+1j*y1, x0+1j*(y1-(y1-y0)*b)[1:]])
def wind(v): d=np.angle(v[1:]/v[:-1]); return round(d.sum()/(2*np.pi),3),round(np.abs(d).max(),2)
def newton(l,s,par=0,X=30.,n=3000,dl=.3):
    for _ in range(30):
        h=1e-5; v=dets(np.array([s,s+h,s-h]),l,X,n,dl)[par]; ds=v[0]/((v[1]-v[2])/(2*h)); ds=ds if abs(ds)<.2 else ds/abs(ds)*.2; s=s-ds
        if abs(ds)<1e-10: return s
    return None
if __name__=='__main__':
    print('l=3 again',newton(3,.25+1.8j),newton(3,.25+1.8j,n=6000,dl=.2)); t=time.time()
    for l in (2,3,4,5,6,7,8,10,13,17,23,30):
        e,o=dets(box(.002,2.5,.05,3.7),l,30.,3000 if l<10 else 6000); print(l,'even',wind(e),'odd',wind(o),'%.0fs'%(time.time()-t),flush=True)
