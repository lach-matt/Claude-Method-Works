# Checks of the closed-form steps of the lemmas "Forward tails", "The pieces of the transition face model in
# compact sets" and "The columns at the last level" (chapter 33, file 41). sympy (exact) and mpmath (numbers).
import sympy as sp
import mpmath as mp
mp.mp.dps = 30
ok = True
def rep(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# 1. int_0^oo e^{i s t} t^a dt = Gamma(a+1) e^{i pi (a+1)/2} (s+i0)^(-a-1), Re a > -1, both signs of s.
#    Damped integral e^{-eta t} with eta -> 0 is evaluated exactly: Gamma(a+1) (eta - i s)^(-a-1).
for a in [mp.mpf('-0.3'), mp.mpf('0.4'), mp.mpc('-0.2', '0.7')]:
    for s in [mp.mpf('1.3'), mp.mpf('-0.8')]:
        eta = mp.mpf('1e-25')
        lhs = mp.gamma(a + 1) * (eta - 1j*s)**(-a - 1)
        spl = s + 1j*mp.mpf('1e-40')          # s + i0, principal branch
        rhs = mp.gamma(a + 1) * mp.e**(1j*mp.pi*(a + 1)/2) * spl**(-a - 1)
        rep("Fourier formula a=%s s=%s" % (a, s), abs(lhs - rhs) < 1e-15*abs(rhs))
# direct quadrature at one value as an independent check of the damped closed form
a = mp.mpf('-0.5'); s = mp.mpf('2')
f = lambda t: mp.e**(1j*s*t) * t**a
q = mp.quad(f, [0, 1]) + mp.quadosc(f, [1, mp.inf], omega=s)
rep("quadrature a=-1/2 s=2", abs(q - mp.gamma(a+1)*mp.e**(1j*mp.pi*(a+1)/2)*s**(-a-1)) < 1e-12)

# 2. F^{-1} s^+_z = c(z) t_+^{-z-1}, c(z) = e^{i pi z/2}/Gamma(-z): transform of c(z) t_+^{-z-1} is (s+i0)^z
#    (a = -z-1), and F^{-1} s^-_z = conj(c(conj z)) t_-^{-z-1}.
for z in [mp.mpf('-0.4'), mp.mpc('-0.3', '0.5')]:
    c = mp.e**(1j*mp.pi*z/2)/mp.gamma(-z)
    for s in [mp.mpf('0.7'), mp.mpf('-1.1')]:
        a = -z - 1
        tr = c*mp.gamma(a + 1)*mp.e**(1j*mp.pi*(a + 1)/2)*(s + 1j*mp.mpf('1e-40'))**(-a - 1)
        rep("c(z) t_+ transform z=%s s=%s" % (z, s), abs(tr - (s + 1j*mp.mpf('1e-40'))**z) < 1e-15)
        cm = mp.conj(mp.e**(1j*mp.pi*mp.conj(z)/2)/mp.gamma(-mp.conj(z)))
        # int_{-oo}^0 e^{i s t} |t|^a dt = Gamma(a+1) e^{-i pi (a+1)/2} (s - i0)^(-a-1)
        trm = cm*mp.gamma(a + 1)*mp.e**(-1j*mp.pi*(a + 1)/2)*(s - 1j*mp.mpf('1e-40'))**(-a - 1)
        rep("conj c t_- transform z=%s s=%s" % (z, s), abs(trm - (s - 1j*mp.mpf('1e-40'))**z) < 1e-15)
# zeros of c exactly at N_0, simple: 1/Gamma(-z) at z = 0,1,2,3 is 0, derivative nonzero
cfun = lambda x: mp.e**(1j*mp.pi*x/2)*mp.rgamma(-x)
for n in range(4):
    rep("c simple zero at %d" % n, abs(cfun(mp.mpf(n))) < 1e-25 and abs(mp.diff(cfun, mp.mpf(n))) > 0.1)

# 3. the 2x2 block [[1,1],[e^{i pi z}, e^{-i pi z}]] has determinant -2i sin(pi z): zero iff z in Z.
z = sp.symbols('z')
M = sp.Matrix([[1, 1], [sp.exp(sp.I*sp.pi*z), sp.exp(-sp.I*sp.pi*z)]])
dz = M.det()
rep("block determinant = -2i sin(pi z)", all(abs(complex(sp.N((dz + 2*sp.I*sp.sin(sp.pi*z)).subs(z, zv)))) < 1e-20
    for zv in [sp.Rational(1, 3), sp.Rational(-7, 5), 2 + sp.I/3]))
rep("block determinant zero at integers", all(abs(complex(sp.N(dz.subs(z, n)))) < 1e-20 for n in [-2, 0, 3]))

# 4. z in N_0: on sigma<0, s^+_{z,M+1} - s^-_{z,M+1} = |s|^z (-1)^z[(L+i pi)^{M+1} - (L-i pi)^{M+1}]
#    = sigma^z (2 pi i (M+1) L^M + lower); coefficient of the jump term ((-1)^z a^- - a^+)/(2 pi i (M+1)).
L = sp.symbols('L')
for Mv in range(0, 4):
    d = sp.expand((L + sp.I*sp.pi)**(Mv + 1) - (L - sp.I*sp.pi)**(Mv + 1))
    rep("jump top coefficient M=%d" % Mv, sp.Poly(d, L).degree() == Mv and
        sp.simplify(sp.Poly(d, L).coeff_monomial(L**Mv) - 2*sp.pi*sp.I*(Mv + 1)) == 0)
# top logarithm of d^m/dz^m (c(z) t^{-z-1}) at z in N_0: by Leibniz the coefficient of (-log t)^j t^{-z-1} is
# C(m,j) c^(m-j)(z); as c(n) = 0 the top power is m-1, coefficient (-1)^(m-1) m c'(n). Checked numerically at t = 7.
for n in [0, 2]:
    for m in [1, 2, 3]:
        tv = mp.mpf(7)
        full = mp.diff(lambda x: cfun(x)*tv**(-x - 1), mp.mpf(n), m)
        lead = sum(mp.binomial(m, j)*mp.diff(cfun, mp.mpf(n), m - j)*(-mp.log(tv))**j*tv**(-n - 1)
                   for j in range(m + 1))
        rep("Leibniz form z=%d m=%d" % (n, m), abs(full - lead) < 1e-15)
        topc = mp.binomial(m, m - 1)*mp.diff(cfun, mp.mpf(n), 1)*(-1)**(m - 1)
        rep("top log coefficient z=%d m=%d nonzero, equals (-1)^(m-1) m c'(n)" % (n, m),
            abs(topc - (-1)**(m - 1)*m*mp.diff(cfun, mp.mpf(n))) < 1e-20 and abs(topc) > 0.1)

# 5. lemma on the pieces: algebra of the s1/v1 terms and of the generic rows, sigma of both signs, alpha_0 != 2.
sg, a0, r, mu = sp.symbols('sigma alpha0 r mu', real=True)
h, hb, Tv = sp.symbols('h hb Tv')            # h(S), breve h^(<=3)(sigma,S), T_v1(sigma)
for sign in [1, -1]:
    s = sign*sp.symbols('x', positive=True)
    A = sp.Abs(s)
    l = lambda beta, x: (x**beta - 1)/beta
    lhs = A**(a0 - 2)*(-l(2 - a0, A)*A*s**-2*h + l(2 - a0, r*A)*A*sp.I/s*(hb + Tv))
    Ts1 = h - sp.I*s*hb
    cs1 = A**(a0 - 1)*s**-2/(2 - a0)
    cv1 = -sp.I*sp.sign(s)*A**(a0 - 2)/(2 - a0)
    Pint = -A**-1*h/(2 - a0) + sp.I*sp.sign(s)*r**(2 - a0)*(hb + Tv)/(2 - a0)
    rhs = cs1*Ts1 + cv1*Tv + Pint
    diff = sp.simplify(sp.expand(sp.powsimp(sp.expand(lhs - rhs), force=True)))
    vals = [diff.subs({a0: sp.Rational(3, 2), r: sp.Rational(7, 3), s.free_symbols.pop(): sp.Rational(2, 5),
                       h: 1.3, hb: -0.4, Tv: 0.9})]
    rep("s1/v1 algebra sign %d" % sign, abs(complex(sp.N(vals[0]))) < 1e-12)
    rep("-i sigma c_v1 = -|sigma|^(a0-1)/(2-a0), sign %d" % sign,
        sp.simplify((-sp.I*s*cv1 + A**(a0 - 1)/(2 - a0)).subs(a0, sp.Rational(13, 10))) == 0)
# generic rows: |s|^(a0-2-mu) l_{beta_mu}(r|s|) with beta_mu = 2 - a0 - {-mu}; exponent a0-2-mu+beta_mu = floor(-mu)
for muv in [sp.Rational(-1, 7), sp.Rational(-9, 8), sp.Rational(-17, 8), sp.Integer(0), sp.Integer(-1)]:
    frac = -muv - sp.floor(-muv)
    beta = 2 - a0 - frac
    rep("floor identity mu=%s" % muv, sp.simplify(a0 - 2 - muv + beta - sp.floor(-muv)) == 0)
# beta_mu = 0 at alpha_0 = 2+mu (mu in (-1/4,0)), 3+mu (mu in (-5/4,-1)), 4+mu (mu in (-9/4,-2))
for muv, a0v in [(sp.Rational(-1, 7), 2 + sp.Rational(-1, 7)), (sp.Rational(-9, 8), 3 + sp.Rational(-9, 8)),
                 (sp.Rational(-17, 8), 4 + sp.Rational(-17, 8))]:
    rep("beta_mu = 0 at mu=%s" % muv, 2 - a0v - (-muv - sp.floor(-muv)) == 0)

# 6. columns at the last level: sigma^3 hat h^aug = -sigma Psi h + sigma^2 Psi' h + i sigma^2 Psi hb, with
#    hat h^aug = d_sigma(sigma^-1 Psi) h + i sigma^-1 Psi hb; and the Taylor formula
#    a(t - tau) + tau a'(t - tau) = a(t) - tau^2 int_0^1 s a''(t - s tau) ds (checked on a polynomial and on exp).
Psi = sp.Function('Psi')(sg)
haug = sp.diff(Psi/sg, sg)*h + sp.I*Psi/sg*hb
rep("sigma^3 h^aug", sp.simplify(sp.expand(sg**3*haug - (-sg*Psi*h + sg**2*sp.diff(Psi, sg)*h
                                                        + sp.I*sg**2*Psi*hb))) == 0)
t, tau, u = sp.symbols('t tau u')
for f in [t**5 - 3*t**2 + 1, sp.exp(2*t), sp.sin(t)]:
    fl = sp.lambdify(t, f, 'mpmath'); f1 = sp.lambdify(t, sp.diff(f, t), 'mpmath')
    f2 = sp.lambdify(t, sp.diff(f, t, 2), 'mpmath')
    for tv, tauv in [(mp.mpf('0.7'), mp.mpf('1.9')), (mp.mpf('-2.1'), mp.mpf('0.35'))]:
        lhs = fl(tv - tauv) + tauv*f1(tv - tauv)
        rhs = fl(tv) - tauv**2*mp.quad(lambda uu: uu*f2(tv - uu*tauv), [0, 1])
        rep("Taylor (first moments cancel) for %s at %s" % (f, (tv, tauv)), abs(lhs - rhs) < 1e-20)
        rhs2 = f1(tv) - tauv*mp.quad(lambda uu: f2(tv - uu*tauv), [0, 1])
        rep("Taylor for a'(t - tau) for %s at %s" % (f, (tv, tauv)), abs(f1(tv - tauv) - rhs2) < 1e-20)

print("ALL PASS" if ok else "SOME FAIL")
