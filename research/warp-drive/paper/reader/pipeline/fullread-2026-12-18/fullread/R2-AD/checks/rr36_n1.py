# Second reader, unit RR36, finding RR36-n1 (Ch 46, the definition of W* and the proof of lem:gd-r2-9).
# Run: python3 rr36_n1.py   (sympy, exact)
# 1-forms in the ingoing chart (v, r) are pairs (coefficient of dv, coefficient of dr).
# t_s := v - r_* (Ch 45, sec:rw-setting): dt_s = dv - f^-1 dr.
# t of sec:iii-b-3: t = t_KS + T(r), v = t_KS + r, T' = -2 chi m0/(r^2 - m0) (eq:iii-b-3-3), chi = 1 on r >= 3R_1 and
# chi = 0 on r <= 2R_1; so dt = dv + (T' - 1) dr.
import sympy as sp

r, rh = sp.symbols('r r_h', positive=True)
m0 = rh**2
f = 1 - m0/r**2
Wstar = (r**-2, -1/(r*(r + rh)))                                   # r^-2 dv - dr/(r(r + r_h))
dts = (sp.Integer(1), -1/f)
def dt_iii(chi):
    Tp = -2*chi*m0/(r**2 - m0)
    return (sp.Integer(1), Tp - 1)
def comb(*terms):                                                   # sum of c * form
    return tuple(sp.simplify(sum(c*w[i] for c, w in terms)) for i in range(2))
def eq(a, b):
    return all(sp.simplify(a[i] - b[i]) == 0 for i in range(2))
drf = (0, 1)
second_s = comb((r**-2, dts), (rh*r**-3/f, drf))
print('line 60 with t_s:  r^-2 dt_s + r_h r^-3 f^-1 dr = W*:', eq(second_s, Wstar))
for chi, where in ((1, 'r >= 3R_1'), (0, 'r <= 2R_1')):
    second_t = comb((r**-2, dt_iii(chi)), (rh*r**-3/f, drf))
    print('line 60 with t of sec:iii-b-3 on', where, ': equal to W*:', eq(second_t, Wstar),
          '; difference (dr part):', sp.factor(second_t[1] - Wstar[1]))
    print('   d(t - t_s)/dr on', where, '=', sp.factor(dt_iii(chi)[1] - dts[1]), '(not zero: t - t_s is not constant)')
dvflat = (-f, sp.Integer(1))                                         # g(d_v, .) = -f dv + dr
print('line 106: (d_v)^flat = -f dt_s:', eq(dvflat, comb((-f, dts))))
print('line 106: (d_v)^flat = -f dt (sec:iii-b-3, r >= 3R_1):', eq(dvflat, comb((-f, dt_iii(1)))))
print('line 106: -f dt_s = -dt_s + m0 r^-2 dt_s:', eq(comb((-f, dts)), comb((-1, dts), (m0*r**-2, dts))))
lhs = comb((1, dts), (rh**3*r**-3/f, drf))
print('line 106: dt_s + r_h^3 r^-3 f^-1 dr = m0 W* - (d_v)^flat:', eq(lhs, comb((m0, Wstar), (-1, dvflat))))
# lines 102-105: A dt_s + B dr = A dv + (B - A/f) dr, smooth at r_h iff b_3 = r_h^3 (a_0 + a_2 r_h^-2)
a0, a2, b1, b3 = sp.symbols('a_0 a_2 b_1 b_3')
A = a0 + a2*r**-2; B = b3*r**-3/f
form = comb((A, dts), (B, drf))
print('lines 102-104: the dv part is A:', sp.simplify(form[0] - A) == 0,
      '; the dr part times f is', sp.factor(sp.simplify(form[1]*f)))
num = sp.simplify(form[1]*f*r**3)
print('   it vanishes at r = r_h iff', sp.solve(sp.Eq(num.subs(r, rh), 0), b3), '= r_h^3(a_0 + a_2 r_h^-2)')
print('   W* from a_0 = 0, a_2 = 1:', eq(comb((r**-2, dts), (rh**3*r**-3/f*rh**-2, drf)), Wstar))
