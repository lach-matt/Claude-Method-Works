"""RR42 check 1: the identities of lem:tr-split (eq:tr-split, eq:tr-dh, eq:tr-gb, eq:tr-aj)
and of lem:tr-c-v, from P_l = det(h N_l) of prop:np-10-12 (eq:s14-nl) at v = 1/2, m_tr = 2/3.
Exact symbolic algebra (sympy)."""
import sympy as sp

i, x, w, h, e, k, s, y = sp.symbols('iota x varpi h e kappa s y')
v = sp.Rational(1, 2)

# eq:s14-nl : rows of h N_l(iota)
M = sp.Matrix([
    [h*(k - i**2 + 2*i) - 2*v*(i - 2), 2*(i - 2), 2*k],
    [2*e*(i + 1), h*(k + 3 - i**2 + 2*i) + 2*e*v*(i + 1) - 4*v*(i - 2), -2*k*(h + v)],
    [-2*e, -2*(e*v + h), h*(k - 1 - i**2 + 2*i) - 2*v*(i - 3)],
])
P = sp.expand(M.det())

# definitions of the lemma, with x = h kappa, y = e kappa, varpi = h/e
Q = 2*i**2 - (3*x + 10)*i + (4 + x)*(3 + x) + (3 - 2*w)*y
U = (2 + x - i)*Q
F1 = (5*i**3 - 20*i**2 + 5*i + 30 + x*(-9*i**2 + 15*i - 3) + x**2*(i - 1)
      + w*(-5*i**4 + 33*i**3 - 71*i**2 + 45*i + 10 + x*(8*i**3 - 32*i**2 + 33*i + 1) + x**2*(-3*i**2 + 6*i - 2)))
F2 = (6*i**4 - 19*i**3 + 6*i**2 + 21*i - 10 + x*(-2*i**3 + 4*i**2 - i - 1)
      + w*(-4*i**5 + 25*i**4 - 49*i**3 + 21*i**2 + 21*i - 6 + x*(3*i**4 - 12*i**3 + 12*i**2 - 3)))
F3 = -i*(i - 2)*(i - 1)**2*(i + 1)*(w*i - 3*w - 1)
F = F1 + h*F2 + h**2*F3

sub = {x: h*k, y: e*k, w: h/e}
diff = sp.simplify(sp.expand((U + e*F).subs(sub) - P))
print('eq:tr-split  P_l - (U + eF) =', diff)

# eq:tr-dh : derivative in h at fixed l (kappa fixed), with e fixed
dP = sp.diff(P, h)
# F^varpi with F1,F2,F3 polynomials in (iota,x,varpi) and h = e varpi
Fw = sp.diff(F1, w) + e*F2 + h*sp.diff(F2, w) + 2*e*h*F3 + h**2*sp.diff(F3, w)
dhP = k*(Q + (2 + x - i)*(5 + 2*x - 3*i) + e*sp.diff(F, x)) + Fw
diff2 = sp.simplify(sp.expand(dhP.subs(sub) - dP))
print('eq:tr-dh  difference =', diff2)

# eq:tr-gb and Q identities
a = (3*x + 10)/4
Delta = (2 + x)**2 + 16*x - 24*y
print('Q = 2(i-a)^2 - Delta/8 :', sp.simplify(sp.expand(Q - (2*(i - a)**2 - Delta/8))))
print('Q(2+x+s) identity       :', sp.simplify(sp.expand(Q.subs(i, 2 + x + s) - (3*(1 - w)*y + (x - 2)*s + 2*s**2)).subs(y, x/w)))
gB = (24 + 10*x + 3*x**2 - 6*w*x - 3*w*x**2
      + h*(w*x**4 + 3*w*x**3 - 3*w*x**2 - 7*w*x + 6*w - 4*x**3 - 21*x**2 - 27*x - 6)
      + h**2*(x + 1)**2*(x + 2)*(x + 3)*(w*x - w - 1))
print('F(2+x) = -x gB          :', sp.simplify(sp.expand(F.subs(i, 2 + x) + x*gB)))
# note: the identity Q(2+x+s) uses y = x/varpi, i.e. y = e kappa, x = h kappa
A0 = (-sp.Rational(35, 8) - sp.Rational(363, 16)*x - sp.Rational(357, 32)*x**2 - sp.Rational(141, 64)*x**3
      + w*(-sp.Rational(15, 16) + sp.Rational(91, 16)*x + sp.Rational(85, 16)*x**2 + sp.Rational(117, 64)*x**3 + sp.Rational(27, 256)*x**4))
A1 = -sp.Rational(5, 4) - sp.Rational(15, 4)*x - sp.Rational(65, 16)*x**2 + w*(-sp.Rational(15, 4) + sp.Rational(13, 2)*x + sp.Rational(69, 16)*x**2 + sp.Rational(9, 16)*x**3)
A2 = sp.Rational(35, 2) + sp.Rational(9, 4)*x - w*(11 + sp.Rational(41, 4)*x + sp.Rational(15, 8)*x**2)
A3 = 5 - w*(17 + 7*x)
A4 = -5*w
print('F1(a+s) = sum A_j s^j   :', sp.simplify(sp.expand(F1.subs(i, a + s) - (A0 + A1*s + A2*s**2 + A3*s**3 + A4*s**4))))

# lem:tr-small expansions
U2y = sp.factor(sp.expand(U.subs(i, 2 + y).subs(x, w*y)))
print('U(2+y) =', U2y, ' claim -y^2(1-w)^2(1+(2-w)y):',
      sp.simplify(U2y + y**2*(1 - w)**2*(1 + (2 - w)*y)))
F1_2y = sp.expand(F1.subs(i, 2 + y).subs(x, w*y)/y)
claim = -15 + 10*y + 5*y**2 - w*(12 + 14*y + 16*y**2 + 5*y**3) + w**2*(3 + 2*y + 17*y**2 + 8*y**3) - w**3*(2*y + 6*y**2 + 3*y**3)
print('F1(2+y)/y               :', sp.simplify(F1_2y - claim))
print('F2(2,x,w) = -3x(1+w)    :', sp.simplify(sp.expand(F2.subs(i, 2) + 3*x*(1 + w))))
Ua = sp.expand(U.subs(i, a))
print('U(a) = (2-x)Delta/32    :', sp.simplify(Ua - (2 - x)*Delta/32))
U3 = sp.expand(U.subs(i, 3 - y/2).subs(x, w*y))
claim3 = (y/4)*(y + 2*w*y - 2)*(4 - 8*w + y + 3*w*y + 2*w**2*y)
print('U(3-y/2)                :', sp.simplify(U3 - claim3))
F13 = sp.expand(F1.subs(i, 3 - y/2).subs(x, w*y))
claim13 = (-8*w - y*(10 + 24*w - 28*w**2) + y**2*(sp.Rational(25, 4) + sp.Rational(17, 2)*w - sp.Rational(53, 2)*w**2 - 11*w**3)
           + y**3*(-sp.Rational(5, 8) + sp.Rational(9, 8)*w + sp.Rational(19, 2)*w**2 + 6*w**3) - y**4*(sp.Rational(5, 16)*w + w**2 + sp.Rational(3, 4)*w**3))
print('F1(3-y/2)               :', sp.simplify(F13 - claim13))
t = sp.symbols('t')
Q2t = sp.expand(Q.subs(i, 2 + t).subs(y, x/w))
print('Q(2+t) = (x-2t)(1+x-t)+(3-2w)y :', sp.simplify(Q2t - ((x - 2*t)*(1 + x - t) + (3 - 2*w)*x/w)))
F2pt = sp.expand(F.subs(i, 2))
print('F(2) = -x(9 - x - 3w + 2wx + 3h + 3wh) :', sp.simplify(F2pt + x*(9 - x - 3*w + 2*w*x + 3*h + 3*w*h)))

# lem:tr-c-v (a): C at v = 1/2
C = -h**2*i**3 + h*(2*h + 2*e*v - 6*v)*i**2 + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1 + v**2) - 8*v**2)*i + 6*h*v + 4*e*(1 + v**2) + 16*v**2
C0 = (5*e - 2)*i + 5*e + 4
Ch = 3*h*(1 + 2*i - i**2) + h**2*i*(3 + 2*i - i**2) + e*h*i*(i + 1)
print('C = C0 + Ch             :', sp.simplify(sp.expand(C - C0 - Ch)))
print('P_0 = -(i-2) C          :', sp.simplify(sp.expand(M[:2, :2].subs(k, 0).det() + (i - 2)*C)))
# (b) p_v
pv = -h*i**2 + (2*h - 2*v)*i + h*k + 6*v
f = h*i**2 - (2*h - 1)*i - h*k - 3
print('-h^-1 p_v = f/h         :', sp.simplify(-pv/h - f/h))
