import sympy as sp, mpmath as mp
mp.mp.dps = 50
I = sp.symbols('iota')
h = sp.Rational(1,10**6); e = sp.Rational(1,102400); v = sp.Rational(1,2)
def Pl(l):
    K = l*(l+2)
    M = sp.Matrix([
      [h*(K - I**2 + 2*I) - 2*v*(I-2), 2*(I-2), 2*K],
      [2*e*(I+1), h*(K+3-I**2+2*I) + 2*e*v*(I+1) - 4*v*(I-2), -2*K*(h+v)],
      [-2*e, -2*(e*v+h), h*(K-1-I**2+2*I) - 2*v*(I-3)]])
    return sp.Poly(sp.expand(M.det()), I)
P = Pl(390)
# locate root near 2.15287053151321273
f = lambda x: mp.mpf(0) + sum(mp.mpf(c.p)/mp.mpf(c.q)*x**k for k, c in enumerate(reversed(P.all_coeffs())))
r = mp.findroot(f, mp.mpf('2.152870531513212732616'))
print("root ~", mp.nstr(r, 40))
r1 = sp.Rational(mp.nstr(r - mp.mpf('1e-24'), 45)); r2 = sp.Rational(mp.nstr(r + mp.mpf('1e-24'), 45))
r1 = sp.Rational('2.152870531513212732616'); r2 = sp.Rational('2.152870531513212732617')
s1 = P.eval(r1); s2 = P.eval(r2)
print("r1 =", r1, " sign P(r1):", sp.sign(s1), "  r2 =", r2, " sign P(r2):", sp.sign(s2))
d0lo = sp.Rational('1.333332740741267489126658250e-6'); d0hi = sp.Rational('1.333332740741267489126658252e-6')
d1lo = sp.Rational('3.333330462964850822194855e-7'); d1hi = sp.Rational('3.333330462964850822194865e-7')
p, q = 356327, 1116082
lo = p*d0lo + q*d1lo - 3 + r1; hi = p*d0hi + q*d1hi - 3 + r2
print("excess in (", sp.N(lo, 15), ",", sp.N(hi, 15), ")")
# check the other two roots of P_390 near 2..3 and that this root is real & simple
print([mp.nstr(z, 20) for z in mp.polyroots([mp.mpf(c.p)/mp.mpf(c.q) for c in P.all_coeffs()], maxsteps=400, extraprec=300)])
print("P(r1) =", sp.N(s1, 8), "  P(r2) =", sp.N(s2, 8))
print("P'(root) ~", sp.N(sp.diff(P.as_expr(), I).subs(I, r1), 8))
# P_390 as polynomial: print coefficients scaled by 64*10^18 to give integers?
c = [sp.nsimplify(x*64*10**18) for x in P.all_coeffs()]
print("64e18 * coeffs:", c)
