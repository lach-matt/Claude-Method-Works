"""Second reader, RR53: rem:edge-dips-numbers recomputed by a method independent of the referee's c06.

sup|phi^(k)| on (-1, 1), phi(t) = exp(-1/(1 - t^2)), is taken exactly at the critical points: phi^(k) = Q_k(t)
(1 - t^2)^(-2k) phi with Q_0 = 1 and Q_(k+1) = (1 - t^2)^2 Q_k' + 4kt(1 - t^2) Q_k - 2t Q_k (exact integer polynomials),
so the extrema of phi^(k) on [0, 1) are t = 0 and the real roots of Q_(k+1) there, found by sign changes on a fine grid
in w = 1/(1 - t^2) and bisection at 80 digits; the count of roots is checked against Sturm's theorem.
I_phi by two quadratures.  Then the remainder ratio 27/I_phi * lambda^(N-5) h_n^(-1) s_n^(M*+1) B_(M*) in log10,
unrounded, and the interval of offsets of log10 B_26 that would reproduce every printed value.
mpmath 1.3, sympy 1.14.
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 80
t = sp.symbols('t')
K = 27
Q = [sp.Poly(1, t)]
for k in range(K):
    q = Q[-1]
    nq = sp.Poly((1 - t**2)**2, t)*q.diff(t) + sp.Poly(4*k*t*(1 - t**2), t)*q - sp.Poly(2*t, t)*q
    Q.append(nq)

def phik(k, tv):
    tv = mp.mpf(tv)
    num = mp.polyval([mp.mpf(int(c)) for c in Q[k].all_coeffs()], tv)
    return num/(1 - tv**2)**(2*k)*mp.e**(-1/(1 - tv**2))

def bisect(f, a, b, it=200):
    fa = f(a)
    for _ in range(it):
        m = (a + b)/2
        fm = f(m)
        if fm == 0:
            return m
        if fa*fm < 0:
            b = m
        else:
            a, fa = m, fm
    return (a + b)/2

def real_roots_01(P):
    # roots of P in (0, 1) by sturm count and bisection on a grid
    coeffs = [mp.mpf(int(c)) for c in P.all_coeffs()]
    f = lambda x: mp.polyval(coeffs, x)
    # Sturm count on [0, 1)
    nst = sp.Poly(P, t).count_roots(sp.Rational(1, 10**12), 1 - sp.Rational(1, 10**30))
    xs = [mp.mpf(i)/20000 for i in range(1, 20000)] + [1 - mp.mpf(10)**(-j) for j in range(5, 31)]
    xs = sorted(set(xs))
    roots = []
    fa = f(xs[0])
    for a, b in zip(xs, xs[1:]):
        fb = f(b)
        if fa == 0:
            roots.append(a)
        elif fa*fb < 0:
            roots.append(bisect(f, a, b))
        fa = fb
    return roots, nst

sups = []
for k in range(K):
    roots, nst = real_roots_01(Q[k + 1])
    cands = [mp.mpf(0)] + roots
    s = max(abs(phik(k, c)) for c in cands)
    sups.append(s)
    if k in (0, 1, 2, 3, 25, 26) or len(roots) != nst:
        print(f'k={k:2d}  roots in (0,1): grid {len(roots)}, Sturm {nst}   sup|phi^(k)| = {mp.nstr(s, 12)}')
B26 = sum(sups[:27])
print('log10 B_26 =', mp.nstr(mp.log10(B26), 12))
I1 = mp.quad(lambda x: mp.e**(-2/(1 - x**2)), [-1, 0, 1])
I2 = 2*mp.quad(lambda x: mp.e**(-2/(1 - x**2)), mp.linspace(0, 1, 9), method='gauss-legendre')
print('I_phi =', mp.nstr(I1, 15), ' (second quadrature', mp.nstr(I2, 15), ')')
off = mp.log10(27/I1) + mp.log10(B26)
print('offset log10(27 B_26/I_phi) =', mp.nstr(off, 12))
N, M = 9, 26
printed = {mp.mpf(1)/10: [221, -86, -6544, -82950, -877515], mp.mpf(1)/2: [286, 335, -2578, -42399, -476461]}
lo, hi = -mp.inf, mp.inf
for d, vals in printed.items():
    for E, pv in zip((100, 1000, 10**4, 10**5, 10**6), vals):
        L = E*mp.log(10)
        n = int(mp.floor(mp.sqrt((3 + d)*L)))
        while n*n < (3 + d)*L:
            n += 1
        base = -(N - 5)*E + n*n*mp.log10(mp.e) + (M + 1)*(n + 2)*mp.log10(2)
        val = base + off
        # offsets that make the rounded value equal the printed one: pv - 1/2 <= base + off' < pv + 1/2
        lo = max(lo, pv - mp.mpf(1)/2 - base); hi = min(hi, pv + mp.mpf(1)/2 - base)
        print(f'delta={mp.nstr(d, 2)} E={E:>7} n={n:4d} value={mp.nstr(val, 12):>18} nearest={int(mp.nint(val)):>8} printed={pv:>8}'
              f'  {"agree" if int(mp.nint(val)) == pv else "DIFFERS"}')
print('offsets reproducing all ten printed values: [', mp.nstr(lo, 8), ',', mp.nstr(hi, 8), ')  vs computed', mp.nstr(off, 8))
print('that is log10 B_26 in [', mp.nstr(lo - mp.log10(27/I1), 8), ',', mp.nstr(hi - mp.log10(27/I1), 8), ')')
print('without the factor 2 of eps_k (offset - log10 2):', mp.nstr(off - mp.log10(2), 8))
# the means term for comparison, j = 1 .. N: 54/I_phi lambda^j s_n^(4j+3) B_(2j+1)^2, at delta = 1/10, E = 10^5
d = mp.mpf(1)/10; E = 10**5; L = E*mp.log(10)
n = int(mp.ceil(mp.sqrt((3 + d)*L)))
Bk = [sum(sups[:k + 1]) for k in range(K)]
mx = max(-j*E + (4*j + 3)*(n + 2)*mp.log10(2) + mp.log10(54/I1) + 2*mp.log10(Bk[2*j + 1]) for j in range(1, N + 1))
print('means term at delta = 1/10, E = 10^5, log10:', mp.nstr(mx, 10))
