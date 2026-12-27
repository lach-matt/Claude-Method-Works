from dn5 import *; import time
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline as CS
z=lambda s:0*s; lib.hole.restype=ct.c_int
def hole(B=z,P=z,M=1.,c=0.,r0=6.,V=40.,nv=1500,T=30.,js=None):
    """a hole (r_h=1 at M=1, lines c); B (squash) and P (light) fall in as functions of v. returns u, v, fields[row,field,column], far time"""
    js=js or nv; f=lambda r:1-M/r**2+c/r**4; v=np.linspace(0,V,nv+1); sol=solve_ivp(lambda t,r:f(r)/2,(0,V+.1),[r0],rtol=1e-12,atol=1e-13,dense_output=True).sol
    a=lambda t:np.log(2*f(np.where(t>=0,sol(np.clip(t,0,None))[0],r0+f(r0)/2*t))/f(r0)); row=np.array([edge(v,a,B,P,z,r0,f(r0)/2),a(v),B(v),P(v),0*v]); h=V/nv
    n=int(T/h)+400; u=np.zeros(n); out=np.full((n,5,nv//js+1),np.nan); no=lib.hole(nv,pp(v),ct.c_double(c),ct.c_double(r0),pp(row),ct.c_double(h/2),ct.c_double(h/4),n,pp(u),pp(out),js)
    return u[:no],v[::js],out[:no]
def fartime(r,M,c=0.):
    """the far clock: t = v - r*, from dr along the last ray v = const: dt = -2 dr/f"""
    f=1-M/r**2+c/r**4; g=1/f; return np.concatenate([[0],np.cumsum(-(r[1:]-r[:-1])*(g[1:]+g[:-1]))])
def ring(T,x,t0,t1,q=6,n=161):
    k=np.isfinite(x)&(T<t1+2); s=CS(T[k],x[k]); ts=np.linspace(t0,t1,n); y=s(ts); co=np.linalg.lstsq(np.array([y[q:-q],y[:-2*q]]).T,y[2*q:],rcond=None)[0]; w=np.log(np.roots([1,-co[0],-co[1]]).astype(complex))/(q*(ts[1]-ts[0])); return w[np.argmax(w.imag)]
