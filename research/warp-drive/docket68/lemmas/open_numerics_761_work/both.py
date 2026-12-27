from tc import *
import time
# E goes each way at once through a nearly shut throat; m = 2cos(th)
for th,T,E2 in ((.3,400.,1.),(.3,400.,.98),(.3,400.,.9),(.3,400.,.0),(.15,1000.,1.)):
    t=time.time(); m=2*np.cos(th); s=T5(1.,m,m,161); s.L[:]=[1.,T,0,E2,T,0]; lo=9;hi=0;xm=9; ok=True
    for k in range(1,81):
        ok=s.to(k*(T+30)/80); r=s.y[0]; 
        if not ok or not np.isfinite(r).all(): ok=False; break
        lo=min(lo,r.min()); hi=max(hi,r.min()); xm=min(xm,s.y[3].min())
    M=s.M(); print('th',th,'T',T,'back',E2,'ok',ok,'t %.0f'%s.t.value,'throat %.5f..%.5f'%(lo,hi),'least spacing %.3f'%xm,'weights %.4f %.4f from %.4f'%(M[0],M[-1],m),'%.1fs'%(time.time()-t),flush=True)
