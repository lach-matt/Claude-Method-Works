import sympy as sp, pickle, numpy as np, sys, scipy.linalg as sl
out,con=pickle.load(open('polar_ops.pkl','rb')); R,W=sp.symbols('R W'); L=sp.Symbol('L'); c=sp.Symbol('c',positive=True)
names=['H1','H2','HL','HT','b']
fo={n:{k:sp.lambdify((R,W,L,c),v,'numpy') for k,v in out[n].items()} for n in names}; fc={n:{k:sp.lambdify((R,W,L,c),v,'numpy') for k,v in con[n].items()} for n in con}
from scipy.integrate import quad
from scipy.optimize import brentq
def rofx(x,a=1.):
    # x = int (a/2) cos^-1.5 : invert by newton on phi
    ph=np.linspace(0,np.pi/2-1e-4,200001); dl=(a/2)*np.cos(ph)**-1.5; l=np.concatenate([[0],np.cumsum((dl[1:]+dl[:-1])/2*np.diff(ph))]); p=np.interp(np.abs(x),l,ph)
    return a/np.sqrt(np.cos(p)),np.sign(x)*np.sin(p)
def cheb(N):
    t=np.cos(np.pi*np.arange(N+1)/N); cc=np.hstack([2,np.ones(N-1),2])*(-1)**np.arange(N+1); T=np.tile(t,(N+1,1)).T; D=np.outer(cc,1/cc)/(T-T.T+np.eye(N+1)); return D-np.diag(D.sum(1)),t
def ops(N,X,kind='map'):
    D,t=cheb(N); s=2.0; al=np.arcsinh(X/s); x=s*np.sinh(al*t); J=1/(s*al*np.cosh(al*t)); D1=J[:,None]*D; return x,D1,D1@D1
def build(f,l,x,D1,D2,a=1.):
    r,w=rofx(x,a); n=len(x); LL=l*(l+2); I=np.eye(n); DD=[I,D1,D2]
    A=np.zeros((len(f)*n,5*n))
    for i,k in enumerate(f):
        for (m,d),fn in f[k].items(): A[i*n:(i+1)*n,names.index(m)*n:(names.index(m)+1)*n]+=(np.asarray(fn(r,w,LL,a**4),float)*np.ones(n))[:,None]*DD[d]
    return A
if __name__=='__main__':
    # gauge check: static shift xi_x=f Y, xi_th=g Y'  -> h static, must be annihilated
    x,D1,D2=ops(60,8.); A=build(fo,2,x,D1,D2); C=build(fc,2,x,D1,D2)
    r,w=rofx(x); LL=8.; f=np.exp(-x**2/2)*(1+x); g=np.exp(-x**2/3)*(x-.3)   # xi^x=f Y, xi^th = g Y'(upper) 
    h=np.concatenate([2*D1@f, f+r**2*(D1@g), w/r*f-LL/3*g, g, (-g)*1.0*(-1)])  # b: Lie of H0=q vol: d(i_xi H0): B = i_xi H0 -> b=q g (sign to test)
    for sg in (1,-1):
        h2=h.copy(); h2[4*len(x):]=sg*g; print(sg,'evol',np.abs(A@h2)[5:-5].max())
