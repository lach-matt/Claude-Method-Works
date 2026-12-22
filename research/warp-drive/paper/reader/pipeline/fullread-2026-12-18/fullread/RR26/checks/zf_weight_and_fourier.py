#!/usr/bin/env python3
"""RR26: (A) zf-weight of a sigma-independent profile chi_zf v_0 (lem:iii-i6-1-3, lem:iii-i3-1-1 (a));
(B) the inverse Fourier transform used in the Matching step of prop:iii-i6-2-1;
(C) Fubini counts of lem:iii-i6-1-1 (b) and lem:iii-i3-1-2 (b).

(A) In the Fubini count of lem:iii-i3-1-1 the zf-part of the norm of sigma^j chi_zf v_0 is
    int_0^{rho/4} sigma^(2(j - g)) dsigma/sigma, finite iff g < j.  For j = 0 (w_e of lem:iii-i6-1-3,
    which is chi_zf times a stationary state) this is finite iff g < 0: the zf-weight 0 claimed fails,
    every negative weight holds.
(B) With F^-1 v (t) = (2 pi)^-1 int e^(-i sigma t) v(sigma) dsigma (proof of prop:ii-g1-3-5), the
    transform of 1_(sigma>0) chi(sigma), chi = 1 near 0, is (2 pi i)^-1 t^-1 + O(t^-inf).
"""
import sympy as sp
import mpmath as mp

s, rho = sp.symbols('sigma rho', positive=True)
for j, g, finite in [(0, sp.Rational(-1, 100), True), (0, 0, False), (1, sp.Rational(99, 100), True),
                     (2, sp.Rational(199, 100), True), (2, 2, False)]:
    val = sp.integrate(s**(2*(j - g) - 1), (s, 0, rho/4), conds='none')
    ok = val.is_finite if val is not None else False
    if not finite:
        # divergent case: check the integral from delta and let delta -> 0
        d = sp.symbols('delta', positive=True)
        lim = sp.limit(sp.integrate(s**(2*(j - g) - 1), (s, d, rho/4)), d, 0, '+')
        ok = lim.is_finite
    print(f'(A) j={j}, gamma_zf={g}: finite = {ok}  (expected {finite})')
    assert bool(ok) == finite

# (B) inverse transform of the jump
mp.mp.dps = 30
c = mp.mpf(4)   # the claim is scale free; a wide transition makes the O(t^-inf) term small sooner


def bump(x):
    # smooth chi on [0, c): 1 on [0, c/2], 0 from c on
    if x <= c/2:
        return mp.mpf(1)
    if x >= c:
        return mp.mpf(0)
    y = (x - c/2)/(c/2)
    f = lambda u: mp.e**(-1/u) if u > 0 else mp.mpf(0)
    return f(1 - y)/(f(1 - y) + f(y))


def invF(tt):
    pts = [c*k/2000 for k in range(2001)]
    return mp.quad(lambda x: mp.e**(-1j*x*tt)*bump(x), pts)/(2*mp.pi)


errs = []
for tt in [-100, -400, -1600]:
    val = invF(mp.mpf(tt))
    pred = 1/(2*mp.pi*1j*tt)
    print(f'(B) t={tt}: F^-1 = {mp.nstr(val, 10)}, (2 pi i t)^-1 = {mp.nstr(pred, 10)}, '
          f'rel.err = {mp.nstr(abs(val - pred)/abs(pred), 3)}')
    errs.append(abs(val - pred)/abs(pred))
assert errs[0] > errs[1] > errs[2] and errs[2] < mp.mpf('1e-6')
# value at sigma = 0 of a Fourier transform is the integral in t: F v (0) = int v dt (convention e^{i sigma t})
print('(B) OK')

# (C) Fubini counts in lem:iii-i6-1-1 (b) and lem:iii-i3-1-2 (b): int_0^{1/<x>} sigma^(4-2g) dsigma/sigma
x = sp.symbols('X', positive=True)          # X = <x>
for g, fin in [(sp.Rational(199, 100), True), (2, False)]:
    d = sp.symbols('delta', positive=True)
    lim = sp.limit(sp.integrate(s**(4 - 2*g - 1), (s, d, 1/x)), d, 0, '+')
    print(f'(C) remainder O(rhat^2): gamma_zf={g}: finite = {lim.is_finite} (expected {fin})')
    assert bool(lim.is_finite) == fin
print('OK')
