"""own route to the edge's shape: reproducing kernel averaged over a circle, shooting from the edge and from far off. kappa=8 pi G5=1, B=mu0=r0=1"""
import numpy as np
from numpy.polynomial import legendre as Lg
from scipy.integrate import solve_ivp
gl,wg=Lg.leggauss(120); ph=(np.arange(160)+.5)*2*np.pi/160
CT,PH=np.meshgrid(gl,ph,indexing='ij'); W=(wg[:,None]*2*np.pi/160)*np.ones_like(PH); ST=np.sqrt(1-CT**2)
P3=np.stack([ST*np.cos(PH),ST*np.sin(PH),CT]); eth=np.stack([CT*np.cos(PH),CT*np.sin(PH),-ST]); eph=np.stack([-np.sin(PH),np.cos(PH),0*PH])
def kernel(l,circ):
    """Z = (l+1)/(2 pi^2) P_(l/2)(s), s = 2(q)/rho^2-1, q = sum of squares of the circle's two axes; value, slope, second slopes on w=0, seen as a function of degree 0 in R^4"""
    m=l//2; q=np.array([1. if i in circ else 0. for i in 'xyz']); co=np.zeros(m+1); co[m]=(l+1)/(2*np.pi**2)
    Q=np.einsum('i,iab->ab',q,P3**2); s=2*Q-1; p,d,dd=Lg.legval(s,co),Lg.legval(s,Lg.legder(co)),Lg.legval(s,Lg.legder(co,2)) if m>1 else 0*s
    ds=4*(q[:,None,None]*P3)-4*Q*P3      # gradient of s at unit radius
    def hs(u,v): # second derivative of 2Q/rho^2 along tangent unit u, v (u.P=v.P=0): 4 quv - 4 Q u.v
        return 4*np.einsum('i,iab,iab->ab',q,u,v)-4*Q*np.einsum('iab,iab->ab',u,v)
    g=lambda u:np.einsum('iab,iab->ab',ds,u)
    return p,d*g(eth),d*g(eph),d*hs(eth,eth)+dd*g(eth)**2,d*hs(eph,eph)+dd*g(eph)**2
def K(l,circ,R=None,mid=1.6):
    R=R or mid*10**(9/(l+4)); k2=l*(l+2); Z,Zt,Zp,Ztt,Zpp=kernel(l,circ); I=lambda F:(W*F).sum()
    c2,s2=CT**2,ST**2; A={'rr':(I(s2*Z),I(c2*Z)),'x':I(CT*ST*Zt),'tt':(I(c2*(Ztt+k2/3*Z)),I(s2*(Ztt+k2/3*Z))),'pp':(I(c2*(Zpp+k2/3*Z)),I(s2*(Zpp+k2/3*Z)))}
    def S(r):
        f=1-1/r**2; b=(1+1/r**2)**2
        Tr=(f*A['rr'][0]-b*A['rr'][1])/2/r; X=(r+1/r)*A['x']/k2/r; T=((b*A['tt'][0]-f*A['tt'][1])/2+(b*A['pp'][0]+f*A['pp'][1])/2)/r/(2/3*k2*(k2-3))
        return Tr,X,T
    def rhs(r,y,on=1.):
        a,k=y; f=1-1/r**2; Tr,X,T=(on*q for q in S(r)); c=-a-2*k-2*r*r*T
        u=((r*r-2)*a+(2*r*r-1)*c-2*(r**3-r)*X)/(r**3-r)            # a'+4k'
        v=(r*r*Tr+k2/2*a-(6-2*k2)*k+3*c)/r                          # 1.5 f a' + (6-3/r^2) k'
        kp=(v-1.5*f*u)/(6-3/r**2-6*f); return [u-4*kp,kp]
    e=1e-5
    def edge(k0,on):
        T=S(1.)[2]*on; a0=-k0-T; c0=a0; kp=(S(1.)[0]*on+k2/2*a0-(6-2*k2)*k0+3*c0)/3
        # slope of a at the edge: from the next order of the second equation, by small steps
        h=1e-6; Tp=(S(1+h)[2]-S(1.)[2])/h*on; X=S(1.)[1]*on
        # near r=1+x: 2x(a'+4k') = -a(1)-a'x+2xa + c+c'x+4xc-4xX, c=-a-2k-2r^2T
        ap=(-8*kp+2*a0+4*c0-4*X+(-2*kp-4*T-2*Tp))/4
        return [a0+ap*e,k0+kp*e]
    o=dict(rtol=1e-12,atol=1e-15,method='DOP853')
    p=solve_ivp(rhs,(1+e,mid),edge(0.,1.),args=(1.,),**o).y[:,-1]; h=solve_ivp(rhs,(1+e,mid),edge(1.,0.),args=(0.,),**o).y[:,-1]
    M=np.zeros((2,2)); b0=-np.array(rhs(R,[0,0])); M[:,0]=np.array(rhs(R,[1,0],0.)); M[:,1]=np.array(rhs(R,[0,1],0.))
    yR=np.linalg.solve(M-np.eye(2)/R,b0); P=solve_ivp(rhs,(R,mid),yR,args=(1.,),**o).y[:,-1]; H=solve_ivp(rhs,(R,mid),[1e-9,0.],args=(0.,),**dict(o,atol=1e-20)).y[:,-1]
    H=H/np.abs(H).max(); s=np.linalg.solve(np.array([h,-H]).T,P-p); return s[0]
if __name__=='__main__':
    import time; t0=time.time(); tot={}
    for circ in ('xz','xy','z'):
        v=[]
        for l in range(2,(42 if circ=='xz' else 14),2):
            v.append(K(l,circ))
        tot[circ]=v; print(circ,' '.join('%.5f'%q for q in v),'sum %.5f'%sum(v),'%.0f s'%(time.time()-t0),flush=True)
    v=np.array(tot['xz']); L=np.arange(2,42,2); print('l^2 v',np.round(v*L**2,3)); print('(l+1)^2 v',np.round(v*(L+1)**2,3))
    A=(v*(L+1)**2)[-1]; tail=A*sum(1/(l+1)**2 for l in range(42,200000,2)); print('sum to l=40 %.4f, tail %.4f, all %.4f'%(v.sum(),tail,v.sum()+tail))
