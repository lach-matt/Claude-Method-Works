import edge5; from edge5 import *
t=time.time()
for l,z,degs in ((3,.0811+2.0207j,(30,25,24,23,22,20,16,12)),(2,.0558+1.2486j,(89,70,60,50,40,30,25,20,16,14,12,10,8,7,6,5))):
    h=[]; dd=[]
    if l==3: z=.1769+1.9534j
    else: z=.0307+1.1695j
    for d in degs:
        P=Prob(np.radians(d),l,q=.01,nin=600,far=60.); g=z if len(h)<2 else z+(h[-1]-h[-2])*(d-dd[-1])/(dd[-1]-dd[-2]); q=P.newton(g,mx=.05)
        if q is None: print(l,d,'lost'); break
        p='' if not h or min(q.real,z.real)<=0 else 'power %.2f'%(np.log(q.real/z.real)/np.log(np.sin(np.radians(d))/np.sin(np.radians(dd[-1])))); h.append(q);dd.append(d); z=q; print(l,d,'%.4e %+.6fi'%(q.real,q.imag),p,'/th^9 %.2f'%(q.real/np.radians(d)**9),'%.0fs'%(time.time()-t),flush=True)
