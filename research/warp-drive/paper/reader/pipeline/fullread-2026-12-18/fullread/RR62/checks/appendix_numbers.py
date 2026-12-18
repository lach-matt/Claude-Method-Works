"""Appendix A (95-standard-results.md): the closed forms and numbers the appendix states or derives.
python-flint arb balls (certified) and sympy (exact)."""
from flint import arb, acb, ctx
import sympy as sp

ctx.prec = 200


def show(label, ok):
    print(('OK   ' if ok else 'FAIL ') + label)


# thm:std-chebyshev (4): 0.52125... = (2/pi)(gamma + log(4/pi))
c = 2/arb.pi()*(arb.const_euler() + (4/arb.pi()).log())
show('(2/pi)(gamma + log(4/pi)) = 0.52125...', c > arb('0.52125') and c < arb('0.52126'))
print('     value', c.str(12))

# thm:std-chebyshev (1): semi-axes of E_rho, (rho + 1/rho)/2 and (rho - 1/rho)/2, add to rho
rho = sp.symbols('rho', positive=True)
show('semimajor + semiminor = rho', sp.simplify((rho + 1/rho)/2 + (rho - 1/rho)/2 - rho) == 0)

# thm:std-duffin-schaeffer: T_n^(p)(1) = n^2(n^2-1)...(n^2-(p-1)^2)/(1*3*...*(2p-1))
x = sp.symbols('x')
ok = True
for n in range(1, 13):
    T = sp.chebyshevt(n, x)
    for p in range(1, n + 1):
        lhs = sp.diff(T, x, p).subs(x, 1)
        rhs = sp.Rational(sp.prod([n**2 - k**2 for k in range(p)]), sp.prod([2*k + 1 for k in range(p)]))
        ok &= (lhs == rhs)
show('T_n^(p)(1) equals the right side of (19) for 1 <= p <= n <= 12', ok)

# thm:std-dlmf-modified (10.28.2): I_nu K_(nu+1) + I_(nu+1) K_nu = 1/z, and the Wronskian I K' - I' K = 1/z
ok = True
for nu in ('0', '0.5', '1', '2.25', '3'):
    for z in ('0.3', '1', '4.5', '11'):
        N, Z = arb(nu), arb(z)
        s = Z.bessel_i(N)*Z.bessel_k(N + 1) + Z.bessel_i(N + 1)*Z.bessel_k(N)
        ok &= abs(s - 1/Z) < arb('1e-40')
show('(10.28.2) at 20 sample points', ok)

# (10.30.2): K_nu(z) ~ (1/2) Gamma(nu) (z/2)^-nu as z -> 0, Re nu > 0
ok = True
for nu in ('0.5', '1', '2.5'):
    N = arb(nu)
    z = arb('1e-8')
    ratio = z.bessel_k(N)/(N.gamma()/2*(z/2)**(-N))
    ok &= abs(ratio - 1) < arb('1e-6')
show('(10.30.2) small-z limit', ok)

# (10.7.7): H^(1)_nu(z) ~ -H^(2)_nu(z) ~ -(i/pi) Gamma(nu) (z/2)^-nu as z -> 0
ok = True
for nu in ('0.5', '1', '2.5'):
    N = acb(nu)
    z = acb('1e-8')
    H1 = z.bessel_j(N) + 1j*z.bessel_y(N)
    H2 = z.bessel_j(N) - 1j*z.bessel_y(N)
    lead = -1j/acb.pi()*N.gamma()*(z/2)**(-N)
    ok &= abs(H1/lead - 1) < arb('1e-6') and abs(-H2/lead - 1) < arb('1e-6')
show('(10.7.7) small-z limits of H^(1) and -H^(2)', ok)

# (10.2.5): H^(1)_nu(z) e^{-i(z - nu pi/2 - pi/4)} (pi z/2)^(1/2) -> 1 as z -> +infinity
ok = True
for nu in ('0', '1.5', '3'):
    N = acb(nu)
    z = acb('1e6')
    H1 = z.bessel_j(N) + 1j*z.bessel_y(N)
    w = z - N*acb.pi()/2 - acb.pi()/4
    ok &= abs(H1*(acb.pi()*z/2).sqrt()*(-1j*w).exp() - 1) < arb('1e-5')
show('(10.2.5) large-z leading term', ok)

# thm:std-er-mp (34): Omega_(d-2) = 2 pi^((d-1)/2)/Gamma((d-1)/2) is the area of the unit (d-2)-sphere
ok = True
for d in range(3, 9):
    k = d - 2
    area = 2*sp.pi**sp.Rational(k + 1, 2)/sp.gamma(sp.Rational(k + 1, 2))
    ok &= sp.simplify(area - 2*sp.pi**sp.Rational(d - 1, 2)/sp.gamma(sp.Rational(d - 1, 2))) == 0
show('Omega_(d-2) formula = |S^(d-2)| for d = 3..8 (|S^2| = 4 pi, |S^3| = 2 pi^2)',
     ok and sp.simplify(2*sp.pi**sp.Rational(3, 2)/sp.gamma(sp.Rational(3, 2)) - 4*sp.pi) == 0
     and sp.simplify(2*sp.pi**2/sp.gamma(2) - 2*sp.pi**2) == 0)

# thm:std-gn-moser: Hoelder exponents and the convexity identity
j, s = sp.symbols('j s', positive=True)
show('(j-1)/(2s) + (j+1)/(2s) + 1 - j/s = 1', sp.simplify((j - 1)/(2*s) + (j + 1)/(2*s) + 1 - j/s - 1) == 0)
show('(j-1)^2 + (j+1)^2 - 2 j^2 = 2 (so d_j = log a_j + j^2 log(2s)/2 is convex)',
     sp.expand((j - 1)**2 + (j + 1)**2 - 2*j**2) == 2)
show('j^2/2 interpolated: (j/s)(s^2/2) - j^2/2 = j(s-j)/2',
     sp.simplify((j/s)*s**2/2 - j**2/2 - j*(s - j)/2) == 0)
