from tc import *
for th,T in ((.4,800.),(.3,800.)):
    m=2*np.cos(th); s=T5(1.,m,m,201); s.L[:]=[1.,T,0,1-1e-4,T,0]; out=[]
    for k in range(1,61):
        t=k*T/60; 
        if not s.to(t): break
        M=s.M(); p=t/T-np.sin(2*np.pi*t/T)/2/np.pi; out.append((p,(M[0]-M[-1])/2))
    o=np.array(out); k=(o[:,1]>3e-4)&(o[:,1]<1e-2)&(o[:,0]>.15); a=np.polyfit(o[k,0],np.log(o[k,1]),1)[0]; print('th',th,'the lean grows by e for each',1/a,'E that goes over; th^2 =',th**2,'(points %d)'%k.sum())
