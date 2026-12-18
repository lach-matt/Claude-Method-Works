#!/usr/bin/env python3
"""Rate of the v1 piece at level 1 in prop:iii-i15-2-2 (b) (chapter 44, lines 202-203).

Convention of the paper: F(a)(sigma) = int e^{i sigma t} a(t) dt (so F(a') = -i sigma F(a)), inverse
y(t) = (1/2pi) int e^{-i sigma t} c(sigma) d sigma.  lem:iii-i11-2-3 gives
c_v1(sigma) = -i sgn(sigma) |sigma|^(alpha0-2) / (2 - alpha0); at level 1 the piece is sigma times the
level-0 piece, so its scalar is sigma c_v1(sigma) = -i |sigma|^(alpha0-1) / (2 - alpha0).
The rate of a coefficient y ~ t^(-r) is r.  With a Gaussian cut-off chi = exp(-sigma^2) (the cut-off only
changes y by a Schwartz term) the inverse transforms have closed forms in 1F1; we measure the decay rate
-d log|y| / d log t at large t for both scalars.  Expected: F^{-1}(chi c_v1) has rate alpha0 - 1,
F^{-1}(chi sigma c_v1) has rate alpha0.  The closed forms are first checked against direct quadrature.
"""
import mpmath as mp
mp.mp.dps = 40

def y_odd(z, t):   # (1/2pi) int e^{-i s t} e^{-s^2} sgn(s)|s|^z ds = -(i/pi) int_0^inf e^{-s^2} s^z sin(st) ds
    I = (t / 2) * mp.gamma(z / 2 + 1) * mp.hyp1f1(z / 2 + 1, mp.mpf(3) / 2, -t**2 / 4)
    return -1j * I / mp.pi

def y_even(z, t):  # (1/2pi) int e^{-i s t} e^{-s^2} |s|^z ds = (1/pi) int_0^inf e^{-s^2} s^z cos(st) ds
    I = mp.gamma((z + 1) / 2) / 2 * mp.hyp1f1((z + 1) / 2, mp.mpf(1) / 2, -t**2 / 4)
    return I / mp.pi

# closed forms against quadrature
for z in (mp.mpf('0.5'), mp.mpf('1.5')):
    t = mp.mpf(3)
    qs = mp.quad(lambda s: mp.exp(-s**2) * s**z * mp.sin(s * t), [0, mp.inf])
    qc = mp.quad(lambda s: mp.exp(-s**2) * s**z * mp.cos(s * t), [0, mp.inf])
    assert abs(-1j * qs / mp.pi - y_odd(z, t)) < mp.mpf(10)**-25
    assert abs(qc / mp.pi - y_even(z, t)) < mp.mpf(10)**-25
print("closed forms agree with quadrature")

def rate(f, z, t):
    h = mp.mpf('1e-6')
    return -(mp.log(abs(f(z, t * (1 + h)))) - mp.log(abs(f(z, t)))) / mp.log(1 + h)

ok = True
for a0 in (mp.mpf('2.3'), mp.mpf('2.5'), mp.mpf('2.8')):
    for t in (mp.mpf(200), mp.mpf(800)):
        r1 = rate(y_odd, a0 - 2, t)    # F^{-1}(chi c_v1): c_v1 ~ sgn |sigma|^(alpha0-2)
        r2 = rate(y_even, a0 - 1, t)   # F^{-1}(chi sigma c_v1): ~ |sigma|^(alpha0-1)
        print(f"alpha0={mp.nstr(a0,3)} t={int(t)}: rate F^-1(chi c_v1) = {mp.nstr(r1,8)}, "
              f"rate F^-1(chi sigma c_v1) = {mp.nstr(r2,8)}")
        ok &= abs(r1 - (a0 - 1)) < 1e-3 and abs(r2 - a0) < 1e-3
print("rates: c_v1 -> alpha0 - 1, sigma c_v1 -> alpha0:", "CONFIRMED" if ok else "NOT CONFIRMED")
raise SystemExit(0 if ok else 1)
