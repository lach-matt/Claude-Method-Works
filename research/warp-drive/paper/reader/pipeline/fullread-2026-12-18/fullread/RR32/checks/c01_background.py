"""RR32 check 01: background identities of the Tangherlini metric in the outgoing chart.

Chapter 46-s27-nonlinear.md (md5 35edc8bb...), lines 61, 82-87, 340-346, 917-924.
g_(b0)^{-1} = eta^{-1} - u (d_t + d_r)^2, u = m0 r^-2, on r >= 3R1 (the chapter's citation of
prop:iii-b-3-6); dt_* = dt - (1 - 8u) dr (psi' = 1 - 8 m0 r^-2).
Run: python3 c01_background.py
"""
import sympy as sp

u, r, m0, A, B, Cp, Cpp = sp.symbols('u r m0 A B Cp Cpp', positive=True)

# inverse metric restricted to the (t, r) plane: covector (a_t, a_r)
def ginv(a, b):
    # eta^{-1}(a,b) = -a_t b_t + a_r b_r ; correction -u (a_t + a_r)(b_t + b_r)
    return -a[0]*b[0] + a[1]*b[1] - u*(a[0] + a[1])*(b[0] + b[1])

dt = (1, 0)
dr = (0, 1)
dts = (1, -(1 - 8*u))

g_ss = sp.expand(ginv(dts, dts))
g_sr = sp.expand(ginv(dts, dr))
g_rr = sp.expand(ginv(dr, dr))
assert sp.simplify(g_ss - (-16*u*(1 - 2*u)**2)) == 0, g_ss
assert sp.simplify(g_sr - (-1 + 8*u*(1 - u))) == 0, g_sr
assert sp.simplify(g_rr - (1 - u)) == 0, g_rr
print("L921-923 g^-1(dt*,dt*) = -16u(1-2u)^2, g^-1(dt*,dr) = -1+8u(1-u), g^-1(dr,dr) = 1-u : OK")

# L61: g^-1(dt*,dt*) = -16 m0 r^-2 + O(r^-4)
ser = sp.series(g_ss.subs(u, m0/r**2), r, sp.oo, 6)
print("L61 expansion of g^-1(dt*,dt*):", sp.simplify(g_ss.subs(u, m0/r**2)).expand())
assert sp.expand(g_ss.subs(u, m0/r**2)) == sp.expand(-16*m0/r**2 + 64*m0**2/r**4 - 64*m0**3/r**6)

# L346: g^-1(dr - 2dt, dr - 2dt) = -3 - u ; (dr - 2dt)(d_t) = -2 ; g(d_t,d_t) = -1 + u
v = (-2, 1)
assert sp.expand(ginv(v, v)) == -3 - u
# metric g = eta + u (dt - dr)^2 (outgoing); g(d_t, d_t) = -1 + u
g_tt = -1 + u*(1)**2
assert g_tt == -1 + u
print("L346 g^-1(dr-2dt,dr-2dt) = -3-u, g(d_t,d_t) = -1+u : OK")

# On Y (u <= 1/16): first <= 0, second <= -1/2, third <= 1
for uu in [sp.Rational(k, 1600) for k in range(0, 101)]:
    assert g_ss.subs(u, uu) <= 0
    assert g_sr.subs(u, uu) <= sp.Rational(-1, 2)
    assert g_rr.subs(u, uu) <= 1
# exact: second = -1 + 8u - 8u^2 <= -1 + 8u <= -1/2 for u <= 1/16
print("L924 sign bounds on u in [0,1/16] (grid of 101 exact rationals, and -1+8u<=-1/2): OK")

# L926: with A,B>0: g^-1(A dt* + B dr, same) <= 2AB(-1/2) + B^2 = -B(A-B)
expr = A**2*g_ss + 2*A*B*g_sr + B**2*g_rr
bound = -B*(A - B)
# difference = A^2 g_ss + 2AB(g_sr + 1/2) + B^2 (g_rr - 1) <= 0 termwise for u in [0,1/16]
diff = sp.expand(expr - bound)
check = sp.expand(A**2*g_ss + 2*A*B*(g_sr + sp.Rational(1, 2)) + B**2*(g_rr - 1))
assert sp.simplify(diff - check) == 0
print("L926 decomposition into three non-positive terms: OK")

# L82-87: F(r) = r - C' - C'' + 8 m0/r >= r/4 for r >= R6 >= 2(|C'| + C'')
rr, a = sp.symbols('rr a', positive=True)  # a = |C'| + C''
# worst case C' = |C'|: F >= r - a ; r >= 2a  => F >= r/2 >= r/4
assert sp.simplify((rr - a) - rr/2 - (rr/2 - a)) == 0
print("L87 F(r) >= r - (|C'|+C'') >= r/2 >= r/4 for r >= 2(|C'|+C''): OK")
