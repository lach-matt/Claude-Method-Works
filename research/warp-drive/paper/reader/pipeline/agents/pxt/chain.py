# Check the printed chain of rounded constants: each printed upper bound must dominate the exact
# expression evaluated on the previous printed bounds (mpmath iv, outward), and lower bounds likewise.
from mpmath import iv
iv.dps=40
D=lambda s: iv.mpf(s)
def le(x, s, name):  # x <= s ?
    ok = x.b <= iv.mpf(s).a
    print(f"{name:28s} {x.b!s:.14} <= {s}: {ok}")
    assert ok
def ge(x, s, name):
    ok = x.a >= iv.mpf(s).b
    print(f"{name:28s} {x.a!s:.14} >= {s}: {ok}")
    assert ok
rsL, rsU = D('10.24756039'), D('10.24756040')
reL, reU = D('11.73508635'), D('11.73508636')
ge(1-1/rsL**2, '0.9904773', 'f(r_s) >=')
le(1-1/reU**2, '0.992739', 'f(r_e) <=')
ge(D('0.9904773')/D('1.98'), '0.500241', 'e-^2 >=')
le(D('0.992739')/D('1.98'), '0.501384', 'e+^2 <=')
ge(iv.sqrt(D('0.500241')), '0.707277', 'e- >=')
le(iv.sqrt(D('0.501384')), '0.708085', 'e+ <=')
le(iv.sqrt(D('0.501384')/D('0.500241')), '1.001142', 'e+/e- <=')
le(1/(2*rsL**3), '4.6464e-4', 'dvW <=')
le(3*D('0.992739')/(4*rsL), '0.072657', '(3/2)rho_v <=')
le(1/(rsL*iv.sqrt(rsL)), '0.0304839', 'rs^-3/2 <=')
le(1/(2*iv.sqrt(10)), '0.1581139', 'lam2/2 <=')
le(iv.sqrt(2)+2*(D(2)/3)**(D(3)/2), '2.502876', 'h+2h\' <=')
for seed,lam2,Wb in ((1,D('0.5'),D('1.99e-3')),(2,D('0.1581139'),D('8.55e-4'))):
    print('--- seed',seed)
    phib = {1:'0.0152420',2:'0.00481994'}[seed]; le(lam2*D('0.0304839'), phib, 'phibar')
    pb={1:'0.0381487',2:'0.0120637'}[seed]; le(D('2.502876')*D(phib), pb, 'pbar')
    Th={1:'0.0473155',2:'0.0310142'}[seed]; le(iv.sqrt(D(9)/8*Wb), Th, 'Theta')
    Xb={1:'0.025895',2:'0.011112'}[seed]; le(D('1.1064')*Wb*D('11.7351')/(1-D('1.1064')*Wb), Xb, 'Xbar')
    Xbp={1:'0.034817',2:'0.014940'}[seed]; le(D('1.4876')*Wb*(D('11.7351')+D(Xb)), Xbp, "Xbar'")
    fb={1:'0.05251',2:'0.03275'}[seed]
    le(D('0.992739')*(D(Xbp)/rsL + D(Xb)/rsL**2 + D(Th)*(1+D(Xb)/rsL+D(pb))), fb, 'fbar')
    ex={1:'1.010213',2:'1.003219'}[seed]; le(iv.exp(2*D(phib)/3), ex, 'e^{2phi/3}')
    zb={1:'0.03106',2:'0.01924'}[seed]; le(2*D(ex)*3*D(fb)/rsL, zb, 'zetabar')
    kt={1:'0.03111',2:'0.01928'}[seed]; le(iv.sqrt(2)*iv.sqrt(D('4.6464e-4')**2+D('0.501384')*D(zb)**2), kt, 'K term')
    K={1:'0.1038',2:'0.0920'}[seed]; le(D('0.072657')+D(kt), K, 'K1bar')
    e3={1:'1.3654',2:'1.3179'}[seed]; le(iv.exp(3*D(K)), e3, 'e^{3K}')
    cR={1:'1.2006',2:'1.1588'}[seed]; le(9*D('1.001142')*D(e3)/rsL, cR, 'c_R')
    th={1:'0.8329',2:'0.8629'}[seed]; ge(1/D(cR), th, '1/c_R')
cg = iv.sqrt(2)*iv.sqrt(D(8)/7)/D('0.707277')*D(3)/2*D(5)/4*(iv.sqrt(5)+D(1)/4)*D('0.501384')
le(cg,'4.996','c_gen/(v*-1/2)')
for seed,K in ((1,'1.3654'),(2,'1.3179')):
    le(3*D('4.996')*D(K), {1:'20.47',2:'19.76'}[seed], 'c_gen*3e^{3K} seed%d'%seed)
