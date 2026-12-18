import mpmath as mp
mp.mp.dps = 60
def run(lam, vend, x):
    vf = lambda r: 2*(r-10) + mp.log(11*(r-1)/(9*(r+1)))
    r0 = mp.findroot(lambda r: vf(r)-vend, 10.2 if vend == 0.5 else 11.7)
    def comps(r):
        v = vf(r); s = mp.sin(mp.pi*(v-mp.mpf(1)/2)/3)
        return lam/2*r**(-1.5)*s**4, v/lam
    def A(r):
        return mp.diff(lambda q: comps(q)[0]*mp.cos(comps(q)[1]), r)
    def B(r):
        return mp.diff(lambda q: comps(q)[0]*mp.sin(comps(q)[1]), r)
    def w(r):
        a, b = A(r), B(r)
        return 4*((1+x)**2*a*a - (1-x**2)*a*b + (1-x)**2*b*b)/(9*(1+x**2))
    # one-sided Taylor coefficients of w at r0 (side into [r_s, r_e])
    side = 1 if vend == 0.5 else -1
    c = mp.taylor(lambda t: w(r0 + side*t), 0, 9, method='step', h=mp.mpf('1e-6'))
    return r0, c
for lam in (mp.mpf(1), 1/mp.sqrt(10)):
    for vend in (0.5, 3.5):
        r0, c = run(lam, vend, mp.mpf(1)/3)
        print('lam=%s vend=%s r0=%s' % (mp.nstr(lam,5), vend, mp.nstr(r0,12)))
        print('  w Taylor coeffs t^0..t^9:', [mp.nstr(ci, 4) for ci in c])
