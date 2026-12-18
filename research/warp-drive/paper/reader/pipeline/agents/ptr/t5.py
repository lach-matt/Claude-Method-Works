exec(open('num.py').read())
for hh in [mp.mpf('1e-6'),mp.mpf('1e-10')]:
  for l in [3,10,50,100,128,129,130,131,135,136,140,172,200,500,1000,3000,10000,100000]:
    r=roots(l,hh); big=[z for z in r if mp.re(z)>1.9]
    kap=l*(l+2); xx=hh*kap; yy=E0*kap
    print(mp.nstr(hh,3),l,'x',mp.nstr(xx,4),'y',mp.nstr(yy,4),[mp.nstr(z,8) for z in big])
