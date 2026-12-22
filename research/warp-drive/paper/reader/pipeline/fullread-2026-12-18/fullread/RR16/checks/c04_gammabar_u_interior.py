# Evidence for the finding on Proposition prop:vi-a-5-1 (the global backward trapped set at b0).
# Ingoing chart of eq:vi-a-0-1 with tau = v (F = 0): G(z0) = f xi^2 - 2 z0 xi + C r^-2, f = 1 - m r^-2.
# Claim checked: the set {xi = 2 z0, C = 4m} is invariant, lies in Sigma^(z0)_(z0) (q_v = 2 xi = 4 z0), its future
# field has rdot = 2 - 4 m r^-2 < 0 for r < r_ph, so every point of it, inside the horizon too, tends to Gamma as the
# parameter tends to -infinity; for r_h < r < r_ph it is the branch f xi_s = z0 u = {phi_u = 0} of Prop prop:vi-a-3-1.
import sympy as sp
import mpmath as mp
r, xi, C, m = sp.symbols('r xi C m', positive=True)
for z0 in (1, -1):
    f = 1 - m/r**2
    G = f*xi**2 - 2*z0*xi + C/r**2
    Hr = sp.diff(G, xi); Hxi = -sp.diff(G, r)
    on = {xi: 2*z0, C: 4*m}
    print('z0 =', z0, ': G on set =', sp.simplify(G.subs(on)), ', H xi on set =', sp.simplify(Hxi.subs(on)),
          ', future rdot = z0*H r =', sp.simplify((z0*Hr).subs(on)))
    # static variable on r > r_h: xi_s = xi_v - z0 F', F = r_* (t_s = v - r_*), F' = 1/f
    xis = 2*z0 - z0/f
    u = 1 - 2*m/r**2
    print('   f xi_s - z0 u on the set:', sp.simplify(f*xis - z0*u))
# integrate backward from an interior point, z0 = 1, m = 1: r_h = 1, r_ph = sqrt 2
mp.mp.dps = 30
m0 = mp.mpf(1); z0 = 1
def rhs(s, y):   # backward flow: the negative of the future field, so sol(s) is the point at parameter -s
    rr, x = y
    f = 1 - m0/rr**2; fp = 2*m0/rr**3
    Cc = 4*m0
    return [-z0*(2*f*x - 2*z0), -z0*(-(fp*x**2 - 2*Cc/rr**3))]
sol = mp.odefun(rhs, 0, [mp.mpf('0.8'), mp.mpf(2)])
for s in [0, 1, 3, 6, 10]:
    rr, x = sol(s)
    print(f'parameter -{s:2d}: r = {mp.nstr(rr, 12)}, xi_v = {mp.nstr(x, 12)}, xi_s = xi_v - 1/f = {mp.nstr(x - 1/(1 - m0/rr**2), 8)}')
print('r_h = 1 (start inside at r = 0.8), r_ph =', mp.nstr(mp.sqrt(2), 12))
