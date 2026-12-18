exec(open('num.py').read())
mp.mp.dps=50
def rootnear(l,hh,target):
    r=roots(l,hh); return min(r,key=lambda z:abs(z-target))
worst=10
for n in [3,4,10,30,51]:
  for hh in [mp.mpf('1e-6'),mp.mpf('1e-8'),mp.mpf('1e-10')]:
    kap=int((n-2)/hh); l=int(mp.sqrt(kap+1))-1
    if l<143: continue
    kap=l*(l+2); x=hh*kap
    if abs(x-(n-2))>0.0101: 
        # adjust h to put x near n-2
        hh=mp.mpf(n-2)/kap; x=hh*kap
    d=hh*1e-9
    f=lambda H: rootnear(l,H,2+H*kap)
    der=(f(hh+d)-f(hh-d))/(2*d)
    worst=min(worst,mp.re(der)/kap)
    print('B',n,mp.nstr(hh,3),l,'dB/kappa=',mp.nstr(mp.re(der)/kap,6))
for n in [3,5,20,40]:
  for hh in [mp.mpf('1e-6'),mp.mpf('1e-7'),mp.mpf('1e-8')]:
    xn=mp.mpf(4*n-10)/3; kap=int(xn/hh); l=int(mp.sqrt(kap+1))-1; kap=l*(l+2); hh=xn/kap
    y=E0*kap; x=hh*kap
    b=mp.sqrt(24*y-(2+x)**2-16*x)/4
    if b>56: print('P skip b',mp.nstr(b,4)); continue
    a=(10+3*x)/4
    f=lambda H: rootnear(l,H,mp.mpc((10+3*H*kap)/4, mp.sqrt(24*y-(2+H*kap)**2-16*H*kap)/4))
    d=hh*1e-9
    der=(mp.re(f(hh+d))-mp.re(f(hh-d)))/(2*d)
    print('P',n,mp.nstr(hh,3),l,'b=',mp.nstr(b,4),'dReP/kappa=',mp.nstr(der/kap,6))
# vector crossing near h_c
hc=mp.mpf(1)/1001992
l=1000;kap=l*(l+2)
def iv(H): return ((2*H-1)+mp.sqrt((2*H-1)**2+4*H*(H*kap+3)))/(2*H)
print('iota_v(hc)=',mp.nstr(iv(hc),30))
for dh in [mp.mpf('1e-31'),mp.mpf('1e-20')]:
    print(mp.nstr(dh,3), mp.nstr(iv(hc+dh)-4,10))
