from mpmath import mp, mpf, sqrt
mp.dps=40
e=mpf(1)/102400
win=[(4.62e-8,6.67e-8),(2.22e-7,2.43e-7),(3.94e-7,4.15e-7),(5.62e-7,5.83e-7),(7.27e-7,7.47e-7),(8.88e-7,9.07e-7)]
h1=mpf(5)/10**11
prev=None
for l,(lo,hi) in zip(range(130,136),win):
    kap=l*(l+2)
    hm=(sqrt(96-mpf(3)/500+24*e*kap)-10)/kap
    hp=(sqrt(96+mpf(1)/1000+24*e*kap)-10)/kap
    D=lambda hh: hh**2*kap**2+20*hh*kap+4-24*e*kap
    print(l,kap, mp.nstr(hm,8), mp.nstr(hp,8), lo<hm and hp<hi, mp.nstr(D(h1),8), mp.nstr(D(mpf(10)**-6),8))
print('D130(1e-6)', mp.nstr((17160e-6)**2+20*17160e-6+4-24*e*17160,10))
# Q bounds
print(2*(0.4)**2-0.0403, 2*0.436**2-0.0403, -0.081505*0.279, -0.9315*0.339)
print('U(a) bound', (2-0.018495)*0.001/32, (0.1-0.018495)*3/500/8)
