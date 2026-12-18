"""RR53 check c06: rem:edge-dips-numbers, the remainder term of step (4) of prop:edge-dips with unit constants.

log10 of 27/I_phi * lambda^(N-5) h_n^(-1) s_n^(M*+1) B_(M*), N = 9 (K = 6), M* = 2N + 8 = 26, h_n = e^(-n^2),
s_n = 2^(n+2), n least with h_n <= lambda^(3+delta), B_k = sum_(i<=k) sup|phi^(i)|, I_phi = int phi^2.
The sups are taken on a grid of (-1, 1) with Taylor-mode derivatives at 60 digits (mpmath 1.3), refined locally.
"""
import mpmath as mp

mp.mp.dps = 60
K = 26

def taylor_phi(t0, n=K):
    """Taylor coefficients of exp(-1/(1-t^2)) at t0, up to order n."""
    # g(t) = -1/(1 - t^2) = -1/(1 - t0^2 - 2 t0 h - h^2)
    a = [1 - t0**2, -2*t0, mp.mpf(-1)] + [mp.mpf(0)]*(n)
    # reciprocal series of a
    inv = [mp.mpf(0)]*(n + 1)
    inv[0] = 1/a[0]
    for k in range(1, n + 1):
        sacc = mp.mpf(0)
        for j in range(1, min(k, 2) + 1):
            sacc += a[j]*inv[k - j]
        inv[k] = -sacc/a[0]
    g = [-c for c in inv]
    # exp of series
    e = [mp.mpf(0)]*(n + 1)
    e[0] = mp.e**g[0]
    for k in range(1, n + 1):
        e[k] = sum(j*g[j]*e[k - j] for j in range(1, k + 1))/k
    return e

def sups(n=K, grid=4000):
    best = [mp.mpf(0)]*(n + 1)
    argb = [mp.mpf(0)]*(n + 1)
    for i in range(1, grid):
        t0 = mp.mpf(i)/grid            # phi is even; derivatives are even or odd, so |.| is even
        e = taylor_phi(t0, n)
        f = mp.mpf(1)
        for k in range(n + 1):
            val = abs(e[k])*f
            if val > best[k]:
                best[k] = val; argb[k] = t0
            f *= (k + 1)
    # include t0 = 0
    e = taylor_phi(mp.mpf(0), n); f = mp.mpf(1)
    for k in range(n + 1):
        best[k] = max(best[k], abs(e[k])*f); f *= (k + 1)
    # local refinement around each argmax
    for k in range(n + 1):
        lo, hi = max(argb[k] - mp.mpf(1)/grid, mp.mpf(0)), min(argb[k] + mp.mpf(1)/grid, mp.mpf(1) - mp.mpf(10)**-30)
        for i in range(201):
            t0 = lo + (hi - lo)*i/200
            val = abs(taylor_phi(t0, k)[k])*mp.factorial(k)
            best[k] = max(best[k], val)
    return best

best = sups()
B = [sum(best[:k + 1]) for k in range(K + 1)]
Iphi = mp.quad(lambda t: mp.e**(-2/(1 - t**2)), [-1, 0, 1])
print('I_phi =', mp.nstr(Iphi, 12), '  log10 B_26 =', mp.nstr(mp.log10(B[26]), 10),
      '  sup|phi^(26)| =', mp.nstr(best[26], 8))
off = mp.log10(27/Iphi) + mp.log10(B[26])
print('offset log10(27/I_phi) + log10 B_26 =', mp.nstr(off, 8))
N, M = 9, 26
printed = {mp.mpf(1)/10: [221, -86, -6544, -82950, -877515], mp.mpf(1)/2: [286, 335, -2578, -42399, -476461]}
for d, vals in printed.items():
    out = []
    for E, pv in zip((100, 1000, 10**4, 10**5, 10**6), vals):
        L = E*mp.log(10)
        n = int(mp.ceil(mp.sqrt((3 + d)*L)))
        while n*n < (3 + d)*L:
            n += 1
        while (n - 1)**2 >= (3 + d)*L:
            n -= 1
        val = -(N - 5)*E + n*n*mp.log10(mp.e) + (M + 1)*(n + 2)*mp.log10(2) + off
        out.append((E, int(mp.nint(val)), pv))
    print('delta =', mp.nstr(d, 3), ':', ', '.join(f'E={E}: {v} (printed {pv})' for E, v, pv in out))
