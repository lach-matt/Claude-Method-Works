# Check lem:ii-e-1-1 Minkowski sign check (n = 4): -Box in (t_*, x_I = r^(-1/2)).
import sympy as sp
ts, x = sp.symbols('t_s x', positive=True)
f = sp.Function('f')(ts, x)
r = x**-2
# d_r|_t = d_r|_{t*} - d_{t*};  d_r|_{t*} = (dx/dr) d_x = -(1/2) x^3 d_x
def dr_ts(u): return -sp.Rational(1, 2)*x**3*sp.diff(u, x)
def dr_t(u): return dr_ts(u) - sp.diff(u, ts)
def dt(u): return sp.diff(u, ts)
box_radial = -dt(dt(f)) + dr_t(dr_t(f)) + 3/r*dr_t(f)
xdx = lambda u: x*sp.diff(u, x)
claim_main = x**2*(-(xdx(dt(f)) - 3*dt(f)))   # x^2(-(x d_x - 3) d_t*) f, angular part separately
diff = sp.expand(-box_radial - claim_main)
print('remainder (should be O(x^4) Diff^2_e):', sp.simplify(diff))
# angular: -r^-2 Delta_lap = -x^4 Delta_lap matches x^2 * (-x^2 Delta_lap): ok by inspection
# principal symbol of normal form bracket: (1/2)x^2[-2 (i xi)(i z) + 2 x^2 |eta|^2] = x^2 (xi z + x^2 |eta|^2)
xi, z, eta = sp.symbols('xi z eta', real=True)
print(sp.expand(sp.Rational(1, 2)*x**2*(-2*(sp.I*xi)*(sp.I*z) + 2*x**2*eta**2)))
# Minkowski G in (t*, r): -2 z zr + zr^2 + r^-2 |eta|^2 with zr = -xi/(2r)
zr = -xi/(2*r)
print(sp.expand(-2*z*zr + zr**2 + eta**2/r**2))
