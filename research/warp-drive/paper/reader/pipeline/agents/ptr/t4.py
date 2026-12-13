exec(open('num.py').read())
for hh in [mp.mpf('1e-6'),mp.mpf('1e-7'),mp.mpf('1e-8'),mp.mpf('1e-9'),mp.mpf('1e-10'),mp.mpf('4.76e-11'),mp.mpf('1e-12')]:
    r=roots(2,hh)
    big=[z for z in r if mp.re(z)>1.9]
    eta=hh/E0
    print(mp.nstr(hh,4),'eta',mp.nstr(eta,4),'(r0-2)/h=',mp.nstr((mp.re(big[0])-2)/hh,12),'others',[mp.nstr(z,10) for z in big[1:]])
