import sympy as sp
t, x, y, z = sp.symbols("t x y z", real=True)
h, Xs = sp.Function("h"), sp.Function("Xs")
r = sp.sqrt((x - Xs(t))**2 + y**2 + z**2)
f = h(r); V = sp.diff(Xs(t), t)
fx, fxx, fy, fz, ftx = sp.diff(f, x), sp.diff(f, x, 2), sp.diff(f, y), sp.diff(f, z), sp.diff(f, t, x)
# the general identity, reproduced on both sides (alcubierre_general.py; ChatGPT b63c690)
SEC = -(2*V**2*f*fxx + 2*V**2*fx**2 + V**2*(fy**2 + fz**2) + 2*V*ftx + 2*fx*sp.diff(V, t))/(16*sp.pi)
rho = sp.symbols("rho", positive=True)
plane = sp.simplify(SEC.subs(x, Xs(t)).subs(z, 0).subs(y, rho).doit())
s = sp.Symbol("s"); hp = sp.diff(h(s), s).subs(s, rho)
print("residual:", sp.simplify(plane + V**2*(hp**2 + 2*(h(rho) - 1)*hp/rho)/(16*sp.pi)))
# Alcubierre's own profile satisfies 0 <= h <= 1, h' <= 0, and is even in r
sg, R, rr = sp.symbols("sigma R r", positive=True)
ha = (sp.tanh(sg*(rr + R)) - sp.tanh(sg*(rr - R)))/(2*sp.tanh(sg*R))
print("h(0) =", sp.simplify(ha.subs(rr, 0)), "; even:", sp.simplify(ha - ha.subs(rr, -rr)) == 0)
import math
for sv, Rv in ((1, 1), (8, 1), (0.5, 3)):
    hf = sp.lambdify(rr, ha.subs({sg: sv, R: Rv})); dh = sp.lambdify(rr, sp.diff(ha, rr).subs({sg: sv, R: Rv}))
    pts = [0.01*k for k in range(1, 1500)]
    print("sigma=%s R=%s: min h %.3g max h %.6g max h' %.3g" % (sv, Rv, min(hf(p) for p in pts), max(hf(p) for p in pts),
          max(dh(p) for p in pts)))
