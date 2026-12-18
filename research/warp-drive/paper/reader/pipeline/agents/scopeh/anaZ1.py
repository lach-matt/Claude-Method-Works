import numpy as np, sys
d=np.load(sys.argv[1]); mu=float(sys.argv[2]); tag='%g'%mu
c=d['c']; O2=d['O2']; KAP=float(d['KAP']); kg=d['kg']; k2p=d['k2p']; kmu=d['kmu']; XS=d['XS']; zfr=d['zfr']; kpar=d['kpar']
Kmax=d['Kmax']; DZ1=float(d['DZ1']); DT=d['DT']; Ddg=d['Ddg']; L=float(d['L0V'])+4*d['P21LG']; t=float(d['t_'+tag]); un=d['un_'+tag]
bb=d['bb']; e2z=d['e2z']; R=d['R']
mz=mu*zfr**2
al=lambda u: u+4*Ddg+L; be=lambda u: 1/u
FW=lambda u: np.maximum(al(u)*XS, be(u)*kg)
W2h=lambda u: np.maximum(be(u)*kg+6*mz*k2p*al(u), 6*mz*kmu*al(u)+t*FW(u))
gh=lambda u: np.minimum(FW(u), W2h(u))
LAM=Kmax**2; KL=kpar; DD2=6*DZ1**2; KT=1+c/KAP; DT2=4*DT**2
def lamtop(b,l):
    T=b*kg+l*KL; D=b*l*(1+KAP/c)*KL; return T/2+np.sqrt(np.maximum(T*T/4-D,0))
THS=[0.3,0.5,0.7,0.8,0.9,0.95,0.98,0.995]
def W2hn(u, parts=False):
    a=al(u); b=be(u); best=None; arg=None
    for th in THS:
        lr=mu*a*LAM/th; z0=mu*a*DD2*4/(1-th)*XS
        E1=np.maximum(lamtop(b,lr), z0); E0=np.maximum(lamtop(t*b,lr), t*a*XS+z0)
        m=np.maximum(E1,E0)
        if best is None: best=m; arg=np.full(m.shape,th)
        else: k=m<best; best=np.where(k,m,best); arg=np.where(k,th,arg)
    return (best,arg) if parts else best
old=gh(un)
new_same=np.minimum(gh(un), W2hn(un))
ug=np.exp(np.linspace(np.log(1e-2),np.log(1e3),301))
newopt=np.full(old.shape,np.inf); uopt=np.zeros(old.shape)
oldopt=np.full(old.shape,np.inf)
for u in ug:
    v=np.minimum(gh(u),W2hn(u)); k=v<newopt; newopt=np.where(k,v,newopt); uopt=np.where(k,u,uopt)
    oldopt=np.minimum(oldopt,gh(u))
q=lambda a:[round(float(np.quantile(a,p)),3) for p in (0,0.1,0.5,0.9,1)]
print('integrand log10 new/old at old u:', q(np.log10(new_same/old)))
print('integrand log10 new/old, each at own u (grid):', q(np.log10(newopt/oldopt)))
print('old at chosen u vs grid opt:', q(np.log10(old/oldopt)))
# where does integrand matter: R^-3 * gh * something; weight by R^-3*old
w=R**-3*old; i=int(np.argmax(w)); j=int(np.argmax(d['CSh_'+tag]))
for name,k in (('argmax R^-3 gh',i),('argmax CSh',j)):
    uu=un; u=un[k]; a=al(uu)[k]; b=be(uu)[k]
    print(name, k, 'u0 %.3g alpha %.3g beta %.3g kg %.4f k2p %.1f kmu %.1f XS %.1f kpar %.2f z2 %.2f Kmax2 %.1f DZ1 %.2f c %.3f zlb %.4f t %.3g'%(u,a,b,kg[k],k2p[k],kmu[k],XS[k],kpar[k],zfr[k]**2,LAM[k],DZ1,c[k],d['zlb'][k],t))
    print('   old classes: FW %.4g  W2h_1 %.4g (beta kg %.4g + 6mz k2p a %.4g)  W2h_2 %.4g (6mz kmu a %.4g + tFW %.4g)'%(FW(uu)[k], (b*kg+6*mz*k2p*a)[k], (b*kg)[k], (6*mz*k2p*a)[k], (6*mz*kmu*a+t*FW(uu))[k], (6*mz*kmu*a)[k], (t*FW(uu))[k]))
    best,arg=W2hn(uu,True); th=arg[k]
    lr=mu*a*LAM[k]/th; z0=mu*a*DD2*4/(1-th)*XS[k]
    lt=lambda bb_,ll_: (lambda T,D: T/2+np.sqrt(max(T*T/4-D,0)))(bb_*kg[k]+ll_*KL[k], bb_*ll_*(1+KAP/c[k])*KL[k])
    print('   new th %.3f: lamtop(b,lr) %.4g [b kg %.4g, lr KL %.4g], z0 %.4g, lamtop(tb,lr) %.4g, taXS+z0 %.4g -> %.4g ; newopt %.4g at u %.3g; oldopt %.4g'%(th, lt(b,lr), b*kg[k], lr*KL[k], z0, lt(t*b,lr), t*a*XS[k]+z0, best[k], newopt[k], uopt[k], oldopt[k]))
    print('   ratio 6 z^2 k2p / (Lam kpar):', (6*zfr[k]**2*k2p[k])/(LAM[k]*KL[k]), ' 24 DZ1^2 XS/(6 z^2 kmu):', DD2*4*XS[k]/(6*zfr[k]**2*kmu[k]))
