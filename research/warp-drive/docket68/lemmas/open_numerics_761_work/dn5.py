import numpy as np,ctypes as ct,os
lib=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libdn5.so')); dp=ct.POINTER(ct.c_double); pp=lambda a:a.ctypes.data_as(dp)
lib.march.restype=ct.c_int
def edge(s,a,B,P,G,r0,rs0):
    """r along a light edge from r_ss = r_s a_s - 2 r (B_s^2+P_s^2-G_s^2), fields given as functions; RK4 between nodes"""
    n=len(s)-1; r=np.empty(n+1); r[0]=r0; y=np.array([r0,rs0]); e=1e-6
    d=lambda f,x:(f(x+e)-f(x-e))/(2*e)
    mid=(s[1:]+s[:-1])/2; as_,q=[ (d(a,x),d(B,x)**2+d(P,x)**2-d(G,x)**2) for x in (s,)][0]; am,qm=d(a,mid),d(B,mid)**2+d(P,mid)**2-d(G,mid)**2
    R,V=r0,rs0
    for k in range(n):
        h=s[k+1]-s[k]
        f=lambda R,V,A,Q:(V,V*A-2*R*Q)
        k1=f(R,V,as_[k],q[k]); k2=f(R+h/2*k1[0],V+h/2*k1[1],am[k],qm[k]); k3=f(R+h/2*k2[0],V+h/2*k2[1],am[k],qm[k]); k4=f(R+h*k3[0],V+h*k3[1],as_[k+1],q[k+1])
        R+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); V+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); r[k+1]=R
    return r
def evolve(u,v,c,U,V,r0,ru,rv,ks=1,js=1,rmin=1e-3):
    """U,V: dicts of functions a,B,P,G along v=0 (of u) and u=0 (of v)"""
    row=np.array([edge(v,*[V[k] for k in 'aBPG'],r0,rv)]+[V[k](v)*np.ones(len(v)) for k in 'aBPG'])
    left=np.array([edge(u,*[U[k] for k in 'aBPG'],r0,ru)]+[U[k](u)*np.ones(len(u)) for k in 'aBPG']).T.copy()
    nu,nv=len(u)-1,len(v)-1; mj=nv//js+1; out=np.full((nu//ks+1,5,mj),np.nan); no=lib.march(nu,nv,pp(u),pp(v),ct.c_double(c),pp(row),pp(left),pp(out),ks,js,ct.c_double(rmin))
    return out
