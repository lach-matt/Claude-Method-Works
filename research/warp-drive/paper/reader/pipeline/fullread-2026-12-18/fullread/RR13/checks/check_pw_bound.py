"""RR13-m1 (l.233-236, used at l.248-251): the Paley-Wiener step of the existence proof.

The chapter bounds |tau^(-i sigma)| = tau^(Im sigma) on supp f = [tau_1, tau_-] by max(tau_-^(Im sigma), tau_1^(-gamma_+))
and then claims that after moving the contour to Im sigma = g the inversion integral is at most C (tau_-/tau)^g.
With the printed bound the integrand on Im sigma = g is only bounded by tau^(-g) * tau_1^(-gamma_+) once
tau_-^g < tau_1^(-gamma_+), which grows as g -> infinity for tau < 1.  The sharp bound
tau^(Im sigma) <= (tau_-/tau_1)^(max(gamma_+, 0)) tau_-^(Im sigma)  (tau in [tau_1, tau_-], Im sigma >= -gamma_+)
gives the claimed C (tau_-/tau)^g.  mpmath, 30 digits.
"""
import sys
import mpmath as mp
mp.mp.dps = 30
fails = []
def ok(name, cond):
    print(('OK   ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

t1, tm, tau = mp.mpf('0.1'), mp.mpf('0.2'), mp.mpf('0.22')   # tau_1 < tau_- < tau < tau_0 = 1/4

def bump(t):
    if t <= t1 or t >= tm:
        return mp.mpf(0)
    s = (t - t1)/(tm - t1)
    return mp.e**(-1/(s*(1 - s)))

def F_abs_bound(g):
    # |F(sigma)| <= int tau^g |b| dtau/tau on Im sigma = g (exact for sigma = i g, b >= 0)
    return mp.quad(lambda t: t**g*bump(t)/t, [t1, (t1+tm)/2, tm])

B0 = F_abs_bound(0)
for gp in [mp.mpf(1), mp.mpf('-0.5')]:
    print('gamma_+ = %s' % gp)
    prev_printed = None
    for g in [2, 5, 10, 20, 40]:
        g = mp.mpf(g)
        Fb = F_abs_bound(g)
        printed = max(tm**g, t1**(-gp))
        sharp = (tm/t1)**max(gp, 0)*tm**g
        # integrand factor tau^(-g) times each bound, at the fixed tau > tau_-
        print('  g=%3d  actual*tau^-g=%.3e  printed*tau^-g=%.3e  sharp*tau^-g=%.3e  (tau_-/tau)^g=%.3e'
              % (int(g), Fb*tau**(-g), printed*tau**(-g), sharp*tau**(-g), (tm/tau)**g))
        ok('   actual <= sharp * int|b|', Fb <= sharp*B0*(1 + mp.mpf(10)**-20))
        if prev_printed is not None:
            ok('   printed bound times tau^-g increases with g (does not decay)', printed*tau**(-g) > prev_printed)
        prev_printed = printed*tau**(-g)
    # the sharp pointwise inequality on a grid
    worst = mp.mpf(0)
    for k in range(0, 101):
        t = t1 + (tm - t1)*k/100
        for y in [-gp + (40 + gp)*m/200 for m in range(201)]:
            if y < -gp:
                continue
            worst = max(worst, t**y/((tm/t1)**max(gp, 0)*tm**y))
    ok('   tau^y <= (tau_-/tau_1)^max(gamma_+,0) tau_-^y on grid (max ratio %s)' % mp.nstr(worst, 8), worst <= 1 + mp.mpf(10)**-20)

print('\n%d failures' % len(fails))
sys.exit(1 if fails else 0)
