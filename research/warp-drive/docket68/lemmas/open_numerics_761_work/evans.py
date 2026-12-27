import numpy as np, sys
"""winding number of the matching determinant of the polar problem in the right half plane of the rate sigma"""
def sys_rhs(r,w,s,sg,L,y,mut=None):
    # y=[HL,HL',b,b'] each (nsig,2); returns y' + sg*y  (factor e^{-sg x} taken out)
    u,up,b,bp=y; c=1.; q=1.; R6=r**6
    k48=48*c if mut!='grav' else -48*c
    den=s*R6+4*c; N_=k48*u+16*L*q*b; D=N_/den; Dp=(k48*up+16*L*q*bp)/den-N_*6*s*r**5*w/den**2
    upp=s*u-7*w/r*up+((L-8)/r**2+4*c/R6)*u-(L-6)/(6*r**2)*D+w/(2*r)*Dp
    H1c=-q*(-L*r**4-12*r**4+24*c)/(2*L*R6); H1p=-3*w*q/(L*r); HLc=3*q*(-L*r**4-4*r**4+8*c)/(L*R6)
    bpp=s*b+w/r*bp+L/r**2*b-6*q/L*upp-(HLc-6*H1c)*u-H1c*D-H1p*(Dp-6*up)
    return np.array([up,upp,bp,bpp])+sg*y
def prof(X,n):
    # r,w on a grid x=X..0 with half steps, a=1 : r'^2=1-1/r^4
    ph=np.linspace(0,np.pi/2-1e-5,400001); g=.5*np.cos(ph)**-1.5; l=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(ph))])
    x=X*(1-np.arange(2*n+1)/(2*n)); p=np.interp(x,l,ph); return x,np.cos(p)**-.5,np.sin(p)
def dets(sig,l,X,n,mut=None):
    L=l*(l+2.); sg=np.asarray(sig,complex)[:,None]; s=sg**2; x,r,w=prof(X,n); h=-X/n
    y=np.zeros((4,len(sig),2),complex); a1=-(sg[:,0]+3.5/X); a2=-(sg[:,0]-.5/X)
    y[0,:,0]=1; y[1,:,0]=a1; y[2,:,0]=0; y[2,:,1]=1; y[3,:,1]=a2
    f=lambda i,z: sys_rhs(r[i],w[i],s,sg,L,z,mut)
    for k in range(n):
        i=2*k; k1=f(i,y); k2=f(i+1,y+h/2*k1); k3=f(i+1,y+h/2*k2); k4=f(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
        if k%50==0: m=np.abs(y).max(axis=(0,2)); y=y/m[None,:,None]    # a real positive factor: no effect on the winding
    # undo factor: at x=0, y true'= y'; derivative rows carry no extra since y holds true derivative times the factor
    ev=y[1,:,0]*y[3,:,1]-y[1,:,1]*y[3,:,0]; od=y[0,:,0]*y[2,:,1]-y[0,:,1]*y[2,:,0]; return ev,od
def contour(eps,Rm,n1=600,n2=300):
    # closed: down the line Re=eps from +i to -i then the arc
    t=np.concatenate([np.geomspace(Rm,.005,n1),[0],-np.geomspace(.005,Rm,n1)]); a=eps+1j*t; th=np.linspace(-np.pi/2,np.pi/2,n2)[1:-1]; return np.concatenate([a,eps+Rm*np.exp(1j*th),a[:1]])
def wind(v):
    d=np.angle(v[1:]/v[:-1]); return d.sum()/(2*np.pi),np.abs(d).max()
if __name__=='__main__':
    for l in [int(q) for q in sys.argv[1:]]:
        for eps,X,n in ((.1,25.,3000),(.05,60.,6000)):
            c=contour(eps,6.); e,o=dets(c,l,X,n); print(l,eps,X,'even %.3f (step %.2f) odd %.3f (step %.2f)'%(wind(e)+wind(o)),flush=True)
