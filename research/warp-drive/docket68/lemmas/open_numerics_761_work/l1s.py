from edgel1b import *
t=time.time(); z=2.34e-6+1.26175j; h=[6.4465e-06+1.18766j]; last=14; dg=[14]
for d in (12,10,9,8,7,6,5,4):
    P=P1(np.radians(d),1,q=.006,nin=600,far=60.); g=z if len(h)<2 else z+(h[-1]-h[-2])*(d-dg[-1])/(dg[-1]-dg[-2]); q=P.newton(g,1,mx=.03)
    if q is None: print(d,'lost'); break
    pr=h[-1]; p='power %.2f'%(np.log(q.real/pr.real)/np.log(np.sin(np.radians(d))/np.sin(np.radians(dg[-1])))) if q.real>0 else ''; print(d,'%.4e %+.6fi'%(q.real,q.imag),p,'2-w over th: %.3f'%((2-q.imag)/np.radians(d)),'%.0fs'%(time.time()-t),flush=True); h.append(q); dg.append(d); z=q
