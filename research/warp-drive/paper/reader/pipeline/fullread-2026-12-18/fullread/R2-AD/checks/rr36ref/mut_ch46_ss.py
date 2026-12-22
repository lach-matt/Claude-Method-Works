# Chapter 46: spherically symmetric 1-forms on 5D Schwarzschild-Tangherlini (ingoing chart).
# Checks lem:gd-r2-9 (W*, dpsi), prop:np-10-2 (iv) (a)-(c) (A, B, W**), prop:gd-r2-13 (c) (Xi, S).
# Exact symbolic algebra with sympy; run: python3 ch46_ss.py
import sympy as sp

v, th, p1, p2 = sp.symbols('v theta phi1 phi2')
r = sp.symbols('r', positive=True)
rh = sp.symbols('r_h', positive=True)
m0 = rh**2
X = [v, r, th, p1, p2]
f = 1 - m0/r**2
g = sp.zeros(5, 5)
g[0, 0] = -f; g[0, 1] = g[1, 0] = 1
g[2, 2] = r**2; g[3, 3] = r**2*sp.cos(th)**2; g[4, 4] = r**2*sp.sin(th)**2
gi = sp.simplify(g.inv())
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                         for d in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]

def cov1(Y):            # nabla_a Y_b
    return sp.Matrix(5, 5, lambda a, b: sp.diff(Y[b], X[a]) - sum(Gam[c][a][b]*Y[c] for c in range(5)))

def cov2(T):            # nabla_a T_bc, returned as list [a][b][c]
    return [[[sp.diff(T[b, c], X[a]) - sum(Gam[d][a][b]*T[d, c] + Gam[d][a][c]*T[b, d] for d in range(5))
              for c in range(5)] for b in range(5)] for a in range(5)]

def box1(Y):            # -nabla^a nabla_a Y_c (equal to dδ+δd on the Ricci-flat background)
    N = cov1(Y)
    NN = cov2(N)
    return [sp.simplify(-sum(gi[a, b]*NN[a][b][c] for a in range(5) for b in range(5))) for c in range(5)]

def delta1(Y):          # δY = -nabla^a Y_a
    N = cov1(Y)
    return sp.simplify(-sum(gi[a, b]*N[a, b] for a in range(5) for b in range(5)))

def lie(Y):             # L_{Y^sharp} g = nabla_a Y_b + nabla_b Y_a
    N = cov1(Y)
    return sp.simplify(N + N.T)

def div2(T):            # (div T)_b = nabla^a T_ab
    NT = cov2(T)
    return [sp.simplify(sum(gi[a, c]*NT[c][a][b] for a in range(5) for c in range(5))) for b in range(5)]

def form(a, b):
    return [a, b, 0, 0, 0]

def iszero(e):
    # exact: simplify after merging logarithms (r, r_h > 0); the logs of eq:np-10-2 defeat a bare simplify()
    e = sp.simplify(sp.expand_log(sp.expand(e), force=True))
    if e == 0:
        return True
    # otherwise decide by 40-digit evaluation at three sample points (reported as such)
    pts = [{r: 2, rh: 1, v: 3, th: sp.Rational(1, 3)}, {r: sp.Rational(7, 2), rh: sp.Rational(3, 2), v: -1, th: 1},
           {r: 5, rh: 2, v: sp.Rational(1, 2), th: sp.Rational(2, 3)}]
    vals = [abs(sp.N(e.subs(p), 40)) for p in pts]
    z = all(x < sp.Float('1e-30') for x in vals)
    if z:
        print('    (zero decided numerically at 40 digits)')
    return z

# W* = r^-2 dt + r_h r^-3 f^-1 dr with dt = dv - f^-1 dr
Ws = form(r**-2, -r**-2/f + rh*r**-3/f)
Ws = [sp.simplify(c) for c in Ws]
print('W*_r = -1/(r(r+r_h)):', iszero(Ws[1] + 1/(r*(r + rh))))
print('box W* = 0:', all(iszero(c) for c in box1(Ws)), ' delta W* = 0:', iszero(delta1(Ws)))
dvflat = form(-f, 1)    # (d_v)^flat in the ingoing chart
print('(d_v)^flat = -f dt:', iszero(dvflat[0] + f) and iszero(dvflat[1] - 1))
# dpsi = m0 W* - (d_v)^flat = dv + F' dr, F' = -P
P = (r**2 + r*rh + rh**2)/(r*(r + rh))
dpsi = [sp.simplify(m0*Ws[i] - dvflat[i]) for i in range(5)]
print('dpsi = dv - P dr:', iszero(dpsi[0] - 1) and iszero(dpsi[1] + P))
Fpsi = -r - rh*sp.log(r) + rh*sp.log(r + rh)              # an antiderivative of -P
print('F\' = -P:', iszero(sp.diff(Fpsi, r) + P))
psi = v + Fpsi
def box0(u):            # scalar -nabla^a nabla_a u
    du = [sp.diff(u, x) for x in X]
    N = cov1(du)
    return sp.simplify(-sum(gi[a, b]*N[a, b] for a in range(5) for b in range(5)))
print('box_0 psi = 0:', iszero(box0(psi)))

# prop:np-10-2 (iv)
A = (2*rh**2 + 2*r**2*sp.log((r + rh)/r))/(4*rh*r**2)   # MUTANT
Nn = r**2*rh - 3*r*rh**2 + 2*rh**3 + 2*r**3*sp.log(r) + 2*(rh**3 - r**3)*sp.log(r + rh) - 2*rh**3*sp.log(rh)
B = Nn/(4*r*rh*(r**2 - rh**2))
print('(a) N(r_h) = 0:', iszero(Nn.subs(r, rh)))
print('(a) rA -> 1/2:', sp.limit(r*A, r, sp.oo), ' rB -> -1/4:', sp.limit(r*B, r, sp.oo))
Wss = [sp.simplify(v/2*Ws[i] + [A, B, 0, 0, 0][i]) for i in range(5)]
print('(b) delta W** = 0:', iszero(delta1(Wss)))
dW_vr = sp.diff(Wss[1], v) - sp.diff(Wss[0], r)
print('(b) r^3 (dW**)_vr = v + r_h/2:', iszero(r**3*dW_vr - v - rh/2))
bW = box1(Wss)
print('(b) box W** = r^-3 dv:', iszero(bW[0] - r**-3) and all(iszero(c) for c in bW[1:]))
Kbar = sp.zeros(5, 5); Kbar[0, 0] = r**-2       # d/dm0 of g in the ingoing chart
trK = sp.simplify(sum(gi[a, b]*Kbar[a, b] for a in range(5) for b in range(5)))
GK = Kbar - g*trK/2
Ups = div2(GK)          # Upsilon^0(h) = -δ G h = div G h
print('(b) Upsilon^0(Kbar) = r^-3 dv:', iszero(Ups[0] - r**-3) and all(iszero(c) for c in Ups[1:]))
# (c) eq:np-10-2-k: K* - (v/2) L_W* g = Kbar + dv (x)_s W* + L_(A dv + B dr) g
Kstar = sp.simplify(Kbar + lie(Wss))
dvWs = sp.Matrix(5, 5, lambda a, b: (sp.KroneckerDelta(a, 0)*Ws[b] + sp.KroneckerDelta(b, 0)*Ws[a])/2)
rhs = Kbar + dvWs + lie(form(A, B))
lhs = Kstar - v/2*lie(Ws)
print('(c) eq:np-10-2-k:', all(iszero(e) for e in (lhs - rhs)))
print('(c) stationary:', all(iszero(sp.diff(e, v)) for e in rhs))
ok = True
xx = sp.Symbol('x')
for e in set(rhs):
    if e != 0:
        # every component is homogeneous in (r, r_h), so r_h = 1 loses nothing; expand at r = 1 + x
        s_ = sp.series(e.subs(rh, 1).subs(r, 1 + xx), xx, 0, 2).removeO()
        ok = ok and not s_.has(sp.log(xx)) and all(t.as_coeff_exponent(xx)[1] >= 0 for t in sp.Add.make_args(sp.expand(s_)))
print('(c) no pole or logarithm at r = r_h in eq:np-10-2-k:', ok)
print('(c) Upsilon^0(K*) = 0:', all(iszero(Ups[i] - bW[i]) for i in range(5)))
print('(c) L_W* g != 0:', not all(iszero(e) for e in lie(Ws)))

# prop:gd-r2-13 (c)
KXp = (r**4/2 + r**2*rh**2 - sp.Rational(3, 2)*rh**4 + 2*rh**4*sp.log(r/rh))/(r*(r**2 - rh**2))
print('g^-1(dpsi,dpsi) = -(r^4+r^2r_h^2+r_h^4)/r^4:',
      iszero(sum(gi[a, b]*dpsi[a]*dpsi[b] for a in range(2) for b in range(2)) + (r**4 + r**2*rh**2 + rh**4)/r**4))
print('r^3 f K_Xi\' = numerator:', iszero(r**3*f*KXp - (r**4/2 + r**2*rh**2 - sp.Rational(3, 2)*rh**4 + 2*rh**4*sp.log(r/rh))))
# box_0 Xi for Xi = psi^2 + K(r); K enters only through K'
boxK = sp.simplify(-r**-3*sp.diff(r**3*f*KXp, r))
print('box_0 Xi = 0:', iszero(box0(psi**2) + boxK))
dXi = [sp.simplify(2*psi*dpsi[i] + [0, KXp, 0, 0, 0][i]) for i in range(5)]
LdXi = lie(dXi)
S = sp.simplify(Kstar - LdXi/(4*m0))
print('S stationary:', all(iszero(sp.diff(e, v)) for e in S))
print('S_vv -> -1/m0:', sp.simplify(sp.limit(S[0, 0], r, sp.oo) + 1/m0) == 0)
# Q-related facts: (L_{v (d_v)^flat} g) = 2 dv (x)_s (d_v)^flat
Lvdv = lie([v*c for c in dvflat])
print('L_(v d_v^flat) g = 2 dv (x)_s d_v^flat:',
      all(iszero(Lvdv[a, b] - (sp.KroneckerDelta(a, 0)*dvflat[b] + sp.KroneckerDelta(b, 0)*dvflat[a]))
          for a in range(5) for b in range(5)))
# growing part of -(mdot/(4 m0)) dXi equals -(mdot/2) v W* + (mdot/(2 m0)) v (d_v)^flat
md = sp.symbols('mdot')
grow = [sp.simplify(sp.diff(-md/(4*m0)*dXi[i], v)*v) for i in range(5)]
claim = [sp.simplify(-md/2*v*Ws[i] + md/(2*m0)*v*dvflat[i]) for i in range(5)]
print('growing part of the gauge vector:', all(iszero(grow[i] - claim[i]) for i in range(5)))
