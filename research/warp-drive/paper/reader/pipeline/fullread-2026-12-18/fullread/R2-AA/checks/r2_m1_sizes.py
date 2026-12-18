"""Second reader, RR53-m1: the size of the next family against the bracket at c_N = 1, on a model edge.

Model: g := exp(-1/x) (x = v - v_s) in the role of env^(N-1): log-concave, kappa_g = 1/x^2, T = lambda kappa_g.
phi_1 := 1 + x, a smooth coefficient.  At c_N = 1 the bracket is -(i/lambda) s^(-1) g.  We evaluate
s^(-1) g and s^(-1)(phi_1 g) by quadrature of int_0^x e^(-iu/lambda) h(x - u) du and print, against the bracket,
  the actual size of s^(-1)(phi_1 g),
  the printed size lambda g (ratio lambda |T + i| up to rho_g),
  the patched size lambda g/|T + i| (ratio lambda up to rho_g),
and rho_g = s~_g s^(-1) g/g - 1 against epsilon' = kappa^(alpha - 1) (alpha = 1/2 for this model: |kappa'| = 2 kappa^(3/2)).
mpmath 1.3.
"""
import mpmath as mp
mp.mp.dps = 40

def sinv(h, x, lam):
    f = lambda u: mp.e**(-1j*u/lam)*h(x - u)
    pts = [0] + [x*(1 - mp.mpf(2)**(-j)) for j in range(1, 40)] + [x]
    # the integrand lives on u <~ 40/kappa; add fine points there
    k = 1/x**2
    fine = sorted(set([mp.mpf(i)/k for i in range(0, 60) if mp.mpf(i)/k < x] + pts))
    return mp.quad(f, fine)

g = lambda y: mp.e**(-1/y) if y > 0 else mp.mpf(0)
phi1 = lambda y: 1 + y
for lam in (mp.mpf('1e-2'), mp.mpf('1e-3')):
    for T in (mp.mpf('0.1'), 1, 10, 100, 1000, 10**4):
        kap = T/lam
        x = 1/mp.sqrt(kap)
        if x >= mp.mpf('0.5'):
            continue
        G = sinv(g, x, lam)
        G1 = sinv(lambda y: phi1(y)*g(y), x, lam)
        bracket = abs(G)/lam
        st = kap + 1j/lam
        rho = st*G/g(x) - 1
        print(f'lam={mp.nstr(lam, 2):>6} T={mp.nstr(T, 4):>7}  |s^-1(phi1 g)|/bracket={mp.nstr(abs(G1)/bracket, 6):>10}'
              f'  printed lam*g/bracket={mp.nstr(lam*g(x)/bracket, 6):>10}  patched lam*g/|T+i|/bracket='
              f'{mp.nstr(lam*g(x)/abs(T + 1j)/bracket, 6):>10}  |rho_g|={mp.nstr(abs(rho), 3):>9}'
              f'  kappa^(-1/2)={mp.nstr(kap**-0.5, 3)}')
