exec(open('num.py').read())
import random
random.seed(1)
mp.mp.dps=40
bad=0
def check(l,hh):
    global bad
    kap=l*(l+2); x=hh*kap; y=E0*kap; eta=hh/E0
    r=roots(l,hh); big=[z for z in r if mp.re(z)>1.9]
    assert len(big)==3,(l,hh)
    a=(10+3*x)/4
    if l<=122:
        reals=sorted(mp.re(z) for z in big)
        if any(abs(mp.im(z))>1e-20 for z in big): bad+=1; print('nonreal S',l,hh)
        if l==1: lo=[2,2+y,a]
        elif l==2: lo=[2+40*hh/13*(1-5e4*hh),2+y,a]
        else: lo=[2+3.1*hh,2+y,a]
        hi=[lo[1],a,3-y/2] if l!=2 else [2+40*hh/13,a,3-y/2]
        if l==1: hi=[2,a,3-y/2]
        for k in range(3):
            if l==1 and k==0: 
                if abs(reals[0]-2)>1e-15: bad+=1;print('l1',reals[0])
                continue
            if not (lo[k]<reals[k]<hi[k]): bad+=1; print('S interval',l,hh,k,reals[k],lo[k],hi[k])
    else:
        if x>70: return
        # iota_B
        dB=[abs(z-(2+x)) for z in big]
        iB=big[min(range(3),key=lambda k:dB[k])]
        if abs(iB-(2+x))>=0.01 or abs(mp.im(iB))>1e-15: bad+=1; print('B',l,hh,iB,2+x)
        if x<=0.5 and not (2+x/2<mp.re(iB)<2+1.5*x): bad+=1; print('B small',l,hh)
        if y>=0.2:
            b=mp.sqrt(24*y-(2+x)**2-16*x)/4
            zeta=mp.mpc(a,b)
            rho=0.05 if x<=20 else 0.2
            if b>=56: rho=b/10
            iP=[z for z in big if mp.im(z)>0]
            if len(iP)!=1 or abs(iP[0]-zeta)>=rho: bad+=1; print('P',l,hh,iP,zeta,rho)
        else:
            others=[z for z in big if z is not iB]
            for z in others:
                if abs(z-a)>=0.4: bad+=1; print('T',l,hh,z,a)
for hh in [mp.mpf('4.76e-11'),mp.mpf('1e-10'),mp.mpf('3.3e-9'),mp.mpf('2e-8'),mp.mpf('5e-7'),mp.mpf('1e-6')]:
    ls=[1,2,3,5,10,50,100,122,123,130,136,142,143,150,200,500,1000,3000,10000]
    ls+=[random.randint(143,int(mp.sqrt(70/hh))) for _ in range(15)]
    for l in ls: check(l,hh)
print('bad',bad)
