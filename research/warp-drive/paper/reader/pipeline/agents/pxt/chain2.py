from mpmath import iv, mpf
import math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
iv.dps=40
D=lambda s: iv.mpf(s)
def up(x, sig=5):
    v = Decimal(str(mpf(x.b)))
    e = v.adjusted()
    q = Decimal(1).scaleb(e-sig+1)
    return str(v.quantize(q, rounding=ROUND_CEILING))
def dn(x, sig=5):
    v = Decimal(str(mpf(x.a)))
    e = v.adjusted()
    q = Decimal(1).scaleb(e-sig+1)
    return str(v.quantize(q, rounding=ROUND_FLOOR))
rsL = D('10.24756039'); reU = D('11.73508636')
out = {}
def U(name, x, sig=5):
    s = up(x, sig); out[name]=s; print(f'{name:22s} <= {s}'); return D(s)
def L(name, x, sig=5):
    s = dn(x, sig); out[name]=s; print(f'{name:22s} >= {s}'); return D(s)
fs = L('f(r_s)', 1-1/rsL**2, 7)
fe = U('f(r_e)', 1-1/reU**2, 6)
em2 = L('e-^2', fs/D('1.98'), 6)
ep2 = U('e+^2', fe/D('1.98'), 6)
em = L('e-', iv.sqrt(em2), 6)
ep = U('e+', iv.sqrt(ep2), 6)
rat = U('e+/e-', iv.sqrt(ep2/em2), 7)
dvW = U('dvW', 1/(2*rsL**3), 5)
rho = U('(3/2)rho_v', 3*fe/(4*rsL), 5)
rs32 = U('rs^-3/2', 1/(rsL*iv.sqrt(rsL)), 6)
hh = U('h+2|h\'|', iv.sqrt(2)+2*(D(2)/3)**(D(3)/2), 7)
l2 = U('lambda2/2', 1/(2*iv.sqrt(10)), 7)
for seed, lamh, Wb in ((1, D('0.5'), D('1.99e-3')), (2, l2, D('8.55e-4'))):
    print('--- seed', seed)
    phib = U('phibar', lamh*rs32, 6)
    pb = U('pbar', hh*phib, 6)
    Th = U('Theta', iv.sqrt(D(9)/8*Wb), 6)
    Xb = U('Xbar', D('1.1064')*Wb*D('11.7351')/(1-D('1.1064')*Wb), 5)
    Xbp = U("Xbar'", D('1.4876')*Wb*(D('11.7351')+Xb), 5)
    t1 = U(' Xbar\'/r_s', Xbp/rsL, 5); t2 = U(' Xbar/r_s^2', Xb/rsL**2, 5); t3 = U(' Xbar/r_s', Xb/rsL, 5)
    br = U(' Theta(1+..)', Th*(1+t3+pb), 6)
    fb = U('fbar', fe*(t1+t2+br), 4)
    ex = U('e^{2phibar/3}', iv.exp(2*phib/3), 7)
    zb = U('zetabar', 2*ex*3*fb/rsL, 4)
    kt = U('K term', iv.sqrt(2)*iv.sqrt(dvW**2+ep2*zb**2), 4)
    K = U('K1bar', rho+kt, 4)
    e3 = U('e^{3K}', iv.exp(3*K), 5)
    cR = U('c_R', 9*rat*e3/rsL, 5)
    th = L('1/c_R', 1/cR, 4)
cg = U('c_gen/(v*-1/2)', iv.sqrt(2)*iv.sqrt(D(8)/7)/em*D(3)/2*D(5)/4*(iv.sqrt(5)+D(1)/4)*ep2, 4)
