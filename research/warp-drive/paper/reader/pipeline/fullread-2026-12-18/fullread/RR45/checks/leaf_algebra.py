"""RR45 check: algebra of lem:class-leaf (c), lem:class-volterra, Step 2 of lem:class-leaf-states,
eq:class-x, Step 10 of thm:class-stability and the proof of cor:class-two-dust. sympy, exact.
Run: python3 leaf_algebra.py"""
import sympy as sp
ok = True
def check(name, expr):
    global ok
    v = sp.simplify(expr)
    good = bool(v.is_zero_matrix) if isinstance(v, sp.MatrixBase) else (v == 0)
    ok &= bool(good)
    print(f"{'OK ' if good else 'BAD'} {name}: residual {v}")

A3, B3, C3, D3, r, p, H, Bt = sp.symbols('A3 B3 C3 D3 r p H Btilde', real=True)
det2 = A3*(B3 + D3*r**2) - C3**2*r**2
N2 = B3 + D3*r**2 + 2*C3*r*p + A3*p**2
N = sp.sqrt(N2)

# metric block in (z, r) of eq:class-m3-metric and F = z - h(r), dF = dz - p dr
g = sp.Matrix([[A3, C3*r], [C3*r, B3 + D3*r**2]])
gi = g.inv()
dF = sp.Matrix([1, -p])
gradF = gi*dF
check("|grad F|^2 = N_L^2/det2", (dF.T*gi*dF)[0] - N2/det2)
check("grad F^z = (B3 + D3 r^2 + C3 r p)/det2", gradF[0] - (B3 + D3*r**2 + C3*r*p)/det2)
check("grad F^r = -(C3 r + A3 p)/det2", gradF[1] + (C3*r + A3*p)/det2)
nur = gradF[1]/sp.sqrt(N2/det2)
nur_text = -(C3*r + A3*p)/(sp.sqrt(det2)*N)
check("nu^r formula", sp.simplify(nur - nur_text).subs({A3: 2, B3: 3, C3: sp.Rational(1, 3), D3: 1, r: sp.Rational(1, 5), p: sp.Rational(1, 7)}))
check("d nu^r / d h' = -det2^(1/2)/N_L^3", sp.diff(nur_text, p) + sp.sqrt(det2)/N**3)
check("-A3 N^2 + (C3 r + A3 p)^2 = -det2", -A3*N2 + (C3*r + A3*p)**2 + det2)
aL = -sp.sqrt(det2)/N**3
check("nu^r / a_L = (C3 r + A3 p) N^2/det2", nur_text/aL - (C3*r + A3*p)*N2/det2)
check("at r = 0: nu^r/a_L = p + A3 p^3/B3", ((C3*r + A3*p)*N2/det2).subs(r, 0) - (p + A3*p**3/B3))
# G = r H/a_L - E_L with E_L = nu^r/a_L - p + r Btilde/a_L, against eq:class-leaf-g
EL = (C3*r + A3*p)*N2/det2 - p + r*Bt/aL
G = r*H/aL - EL
G_text = r*(H/aL - C3*N2/det2 - Bt/aL) - p*(C3*r + A3*p)**2/det2
check("eq:class-leaf-g", G - G_text)
check("det2 - gamma_zz N^2 = -(gamma_z1 + gamma_zz q)^2", det2 - A3*N2 + (C3*r + A3*p)**2)
check("G(0, z, q) = -A3 q^3/B3", G_text.subs(r, 0) + A3*p**3/B3)
check("E_L(0, z, p) = A3 p^3/B3", EL.subs(r, 0) - A3*p**3/B3)
# d_p G vanishes at r = p = 0
check("d_q G at r = q = 0", sp.diff(G_text.subs(r, 0), p).subs(p, 0))
# sqrt det gamma3 in (z, r, phi) = r (B3 det2)^(1/2)
g3 = sp.Matrix([[A3, C3*r, 0], [C3*r, B3 + D3*r**2, 0], [0, 0, B3*r**2]])
check("det gamma3 = r^2 B3 det2", g3.det() - r**2*B3*det2)

# eq:class-x: screen form diag(kappa1, Theta_h, kappa2), Theta = trace, sigma = Theta_h - kappa2
k1, k2, Th = sp.symbols('kappa1 kappa2 Theta_h', real=True)
Theta = k1 + Th + k2; sig = Th - k2
check("eq:class-x", (k1**2 + Th**2 + k2**2) - (k1**2 + (Theta - k1)**2/2 + sig**2/2))
check("off-axis form -(Theta-k1-k2)^2 - k1^2 - k2^2 = -|chi|^2", -(Theta - k1 - k2)**2 - k1**2 - k2**2 + (k1**2 + Th**2 + k2**2))
check("|chi_L - tr/2| = |sigma|/sqrt2", (Th - (Th + k2)/2)**2 + (k2 - (Th + k2)/2)**2 - sig**2/2)

# Step 10: subtraction of the two axis forms
ThA, Tht, sA, st, T, Ric = sp.symbols('Theta_A Theta_tilde sigma_A sigma_t T_PP Ric_PP', real=True)
SA = -k1**2 - (ThA - k1)**2/2 - sA**2/2 - T
St = -k1**2 - (Tht - k1)**2/2 - st**2/2 - Ric
Delta = ThA - Tht
check("Step 10 display", (SA - St) - (-Delta*(ThA + Tht - 2*k1)/2 - (sA**2 - st**2)/2 - (T - Ric)))

# cor:class-two-dust: chart (v, R), g = -e^{2psi} f dv^2 + 2 e^psi dv dR; du = (dR - R_v dv)/R_u
psi, f, Rv, Ru = sp.symbols('psi f R_v R_u', real=True)
gm = sp.Matrix([[-sp.exp(2*psi)*f, sp.exp(psi)], [sp.exp(psi), 0]])
gmi = gm.inv()
check("inverse of (v, R) block: g^vv = 0, g^vR = e^-psi, g^RR = f", sp.Matrix(gmi) - sp.Matrix([[0, sp.exp(-psi)], [sp.exp(-psi), f]]))
du = sp.Matrix([-Rv/Ru, 1/Ru])
nullcond = sp.simplify((du.T*gmi*du)[0]*Ru**2)
check("du null  <=>  R_v = e^psi f/2", nullcond.subs(Rv, sp.exp(psi)*f/2))
vec = sp.Matrix([1, Rv])   # d_v at fixed u in the chart (v, R)
check("g(d_v + R_v d_R, same) = -e^{2psi} f + 2 e^psi R_v", (vec.T*gm*vec)[0] - (-sp.exp(2*psi)*f + 2*sp.exp(psi)*Rv))
# d_R at fixed tau = v - R is d_R|_v + d_v|_R; du of it
check("du(d_R|_tau) = (1 - R_v)/R_u", du[0]*1 + du[1]*1 - (1 - Rv)/Ru)
# outer boundary of Omega_2: v + tau - tau_end = V + 1 with v = tau + R gives R = b(tau)
tau, tend, V, Rr = sp.symbols('tau tau_end V R', real=True)
sol = sp.solve(sp.Eq((tau + Rr) + tau - tend, V + 1), Rr)[0]
check("outer boundary radius = b(tau) = V + 1 - tau + (tau_end - tau)", sol - (V + 1 - tau + (tend - tau)))
check("v on the outer boundary = V + 1 + tau_end - tau", (tau + sol) - (V + 1 + tend - tau))
print("ALL OK" if ok else "SOME CHECK FAILED")
