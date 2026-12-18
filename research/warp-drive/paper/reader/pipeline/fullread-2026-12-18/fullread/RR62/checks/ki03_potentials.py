"""Appendix A, thm:std-ki-master: the potentials V_T (5.6) and V_V (5.15) follow from (5.3) and (5.11)
with the substitutions (5.4) and (5.13); the scalar Q (3.7) at n = 2, K = 1, lambda = 0 gives Zerilli's
potential; at n = 3, M = 0 it gives the flat value.  sympy, exact."""
import sympy as sp

r, t, M, lam, K, kT2, kV2 = sp.symbols('r t M lambda K k_T2 k_V2', positive=True)
NS = [2, 3, 4, 5, 6]
Phi = sp.Function('Phi')(t, r)

def box(u, f):
    # two-dimensional orbit space -f dt^2 + dr^2/f: sqrt(-g) = 1
    return -sp.diff(u, t, 2)/f + sp.diff(f*sp.diff(u, r), r)

def DrDu(u, f):
    return f*sp.diff(u, r)

for n in NS:
    f = K - 2*M/r**(n-1) - lam*r**2
    # tensor type: box H + (n/r) Dr.DH - ((kT2+2K)/r^2) H = 0, H = r^(-n/2) Phi
    H = r**sp.Rational(-n, 2)*Phi
    eqT = box(H, f) + sp.Rational(n)/r*DrDu(H, f) - (kT2 + 2*K)/r**2*H
    VT = f/r**2*(kT2 + 2*K + sp.Rational(n*(n-2), 4)*K - sp.Rational(n*(n+2), 4)*lam*r**2
                 + sp.Rational(n**2, 2)*M/r**(n-1))
    resT = sp.simplify(sp.expand(eqT*r**sp.Rational(n, 2) - (box(Phi, f) - VT/f*Phi)))
    # vector type: box Om - (n/r) Dr.DOm - ((kV2-(n-1)K)/r^2) Om = 0, Om = r^(n/2) Phi
    Om = r**sp.Rational(n, 2)*Phi
    eqV = box(Om, f) - sp.Rational(n)/r*DrDu(Om, f) - (kV2 - (n-1)*K)/r**2*Om
    VV = f/r**2*(kV2 + K + sp.Rational(n*(n-2), 4)*K - sp.Rational(n*(n-2), 4)*lam*r**2
                 - sp.Rational(3*n**2, 2)*M/r**(n-1))
    resV = sp.simplify(sp.expand(eqV*r**sp.Rational(-n, 2) - (box(Phi, f) - VV/f*Phi)))
    print('n =', n, ' tensor residual:', resT, '  vector residual:', resV)

# scalar type, (3.7)
def Q(nn, KK, m, x, y):
    return ((-nn**3*(nn+2)*(nn+1)**2*x**2 - 12*nn**2*(nn+1)*(nn-2)*m*x + 4*(nn-2)*(nn-4)*m**2)*y
            + nn**4*(nn+1)**2*x**3
            + nn*(nn+1)*(4*(2*nn**2-3*nn+4)*m + nn*(nn-2)*(nn-4)*(nn+1)*KK)*x**2
            - 12*nn*((nn-4)*m + nn*(nn+1)*(nn-2)*KK)*m*x + 16*m**3 + 4*KK*nn*(nn+2)*m**2)

l = sp.symbols('l', positive=True)
# n = 2, K = 1, lambda = 0: k^2 = l(l+1), m = k^2 - 2, x = 2M/r, H = m + 3x
nn = 2
m = l*(l+1) - nn
x = 2*M/r
Hs = m + nn*(nn+1)*x/2
fS = 1 - 2*M/r
VS = fS*Q(nn, 1, m, x, 0)/(16*r**2*Hs**2)
L = (l-1)*(l+2)/2
Vz = fS*(2*L**2*(L+1)*r**3 + 6*L**2*M*r**2 + 18*L*M**2*r + 18*M**3)/(r**3*(L*r + 3*M)**2)
print('n=2 scalar minus Zerilli:', sp.simplify(VS - Vz))

# n = 3, M = 0, K = 1, lambda = 0: Q = 16 m^3 + 60 m^2 = 4 m^2 (4m + 15), H = m
nn = 3
k2 = l*(l+2)
m = k2 - 3
VS3 = Q(nn, 1, m, 0, 0)/(16*r**2*m**2)
print('n=3 flat scalar potential:', sp.factor(sp.simplify(VS3)),
      ' expected ((l+1)^2-1/4)/r^2:', sp.simplify(VS3 - ((l+1)**2 - sp.Rational(1, 4))/r**2))
VT3 = (k2 - 2 + 2 + sp.Rational(3, 4))/r**2
print('n=3 flat tensor potential minus ((l+1)^2-1/4)/r^2:', sp.simplify(VT3 - ((l+1)**2 - sp.Rational(1, 4))/r**2))

# horizon and surface gravity of HKW18 (19)-(20): f = 1 - 2M/r^(n-1)
for n in NS:
    rh = (2*M)**sp.Rational(1, n-1)
    fh = 1 - 2*M/r**(n-1)
    kappa = (sp.diff(fh, r)/2).subs(r, rh)
    print('n =', n, ' f(r_h) =', sp.simplify(fh.subs(r, rh)), '  kappa - (n-1)/(2 r_h) =',
          sp.simplify(kappa - sp.Rational(n-1, 2)/rh))
