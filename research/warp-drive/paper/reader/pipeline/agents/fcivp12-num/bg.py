import numpy as np
def beta(w):
    w=np.asarray(w,float); out=np.zeros_like(w); m=np.abs(w)<1
    out[m]=np.exp(1-1/(1-w[m]**2)); return out
def bump(x,a,c): return beta((2*x-a-c)/(c-a))
B=lambda u:1.7*bump(u,5.7,7.2)
A=lambda v:3.6*bump(v,3,4.5)
h=0.005
U=7.6; V=5.0
nu=int(round(U/h))+1; nv=int(round(V/h))+1
u=np.linspace(0,U,nu); v=np.linspace(0,V,nv)
# cone data by RK4
def cone(prof,R0,R10,x):
    R=np.zeros_like(x); Rp=np.zeros_like(x); R[0]=R0; Rp[0]=R10
    for i in range(len(x)-1):
        hh=x[i+1]-x[i]
        def F(t,y): return np.array([y[1], -float(prof(np.array([t]))[0])/(3*y[0]**2)])
        y=np.array([R[i],Rp[i]]); t=x[i]
        k1=F(t,y);k2=F(t+hh/2,y+hh/2*k1);k3=F(t+hh/2,y+hh/2*k2);k4=F(t+hh,y+hh*k3)
        y=y+hh/6*(k1+2*k2+2*k3+k4); R[i+1],Rp[i+1]=y
    return R,Rp
Rin,Rin_u=cone(B,5.0,-0.47,u)
Rout,Rout_v=cone(A,5.0,0.5,v)
R=np.zeros((nu,nv)); S=np.zeros((nu,nv))
R[:,0]=Rin; R[0,:]=Rout; S[:,0]=-0.5*np.log(2); S[0,:]=-0.5*np.log(2)
# diamond scheme: second order using midpoint evaluation via derivative estimates
for i in range(1,nu):
    for j in range(1,nv):
        # predictor
        Rs=R[i-1,j]+R[i,j-1]-R[i-1,j-1]; Ss=S[i-1,j]+S[i,j-1]-S[i-1,j-1]
        for it in range(3):
            Rm=0.25*(R[i-1,j-1]+R[i-1,j]+R[i,j-1]+Rs); Sm=0.25*(S[i-1,j-1]+S[i-1,j]+S[i,j-1]+Ss)
            Ru=0.5*((R[i,j-1]-R[i-1,j-1])+(Rs-R[i-1,j]))/h
            Rv=0.5*((R[i-1,j]-R[i-1,j-1])+(Rs-R[i,j-1]))/h
            X=np.exp(2*Sm)+2*Ru*Rv
            Rs=R[i-1,j]+R[i,j-1]-R[i-1,j-1]+h*h*(-X/Rm)
            Ss=S[i-1,j]+S[i,j-1]-S[i-1,j-1]+h*h*(1.5*X/Rm**2)
        R[i,j]=Rs; S[i,j]=Ss
np.save('R.npy',R); np.save('S.npy',S); np.save('u.npy',u); np.save('v.npy',v)
print('min R on [0,7.5]x[0,5]',R[u<=7.5+1e-9][:, v<=5+1e-9].min())
for uu in [5.7,6.5,7.2,7.5]:
    i=int(round(uu/h)); 
    print(uu,[round(R[i,int(round(vv/h))],4) for vv in [0,3,3.5,4,4.5,5]], 'e2s',[round(np.exp(2*S[i,int(round(vv/h))]),4) for vv in [0,3,4,4.5,5]])
