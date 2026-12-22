"""RR15 check (chapter 30): Lemma iii-b-3-5 (a)-(c), the boost factor a(omega) of Lemma iii-b-5-2, and the
commutator identity in Step 3 of Lemma iii-a-3-2.  Exact arithmetic / series in sympy."""
import sympy as sp

m, rho, s, t, r, X = sp.symbols('m varrho s t r X', positive=True)
ok = []

# (a) T_m(rho) = 2 int_rho^oo m/(s^2-m) ds = 2 sqrt(m) artanh(sqrt(m)/rho); derivative check and odd series
T = 2*sp.sqrt(m)*sp.atanh(sp.sqrt(m)/rho)
ok.append(sp.simplify(sp.diff(T, rho) + 2*m/(rho**2 - m)) == 0)
ser = sp.series(T.subs(rho, 1/X), X, 0, 6).removeO()
ok.append(sp.expand(ser - (2*m*X + sp.Rational(2, 3)*m**2*X**3 + sp.Rational(2, 5)*m**3*X**5)) == 0)
print('(a) T_m derivative and series 2m/rho + 2m^2/(3 rho^3) + ...', ok[-2], ok[-1])

# (b) (t,|x|) block of Phi_m^* g^KS: dt -> dt + (2m/(r^2-m)) dr, g^KS block: gtt=-f, gtr=m/r^2, grr=1+m/r^2
f = 1 - m/r**2
G = sp.Matrix([[-f, m/r**2], [m/r**2, 1 + m/r**2]])
J = sp.Matrix([[1, 2*m/(r**2 - m)], [0, 1]])     # columns: (dt, dr) in new coords
Gp = sp.simplify(J.T*G*J)
ok.append(sp.simplify(Gp - sp.Matrix([[-f, -m/r**2], [-m/r**2, 1 + m/r**2]])) == sp.zeros(2, 2))
print('(b) pulled-back block = [[-f, -m/r^2], [-m/r^2, 1+m/r^2]]', ok[-1])

# (c) the chart coordinates of eq iii-b-2-2 under t -> t - T (T = T_m(|x|)), written through r = |x| and t
Tm = sp.symbols('T')
def pull(expr):
    return sp.simplify(expr.subs(t, t - Tm))
rho0 = 1/(r - t + 2); rhoI_a = (r - t + 2)/r                 # near I0 cap Scri
rhoI_b = (t - r + 2)/r; rhop_b = 1/(t - r + 2)                 # near Scri cap iota+
v = (t - r)/r; rhop_c = 1/r                                     # interior of iota+
checks = {
    'rho0 -> rho0 (1 + rho0 T)^-1': sp.simplify(pull(rho0) - rho0/(1 + rho0*Tm)) == 0,
    'rho_I (I0 cap Scri) -> rho_I (1 + rho0 T)  [not fixed]': sp.simplify(pull(rhoI_a) - rhoI_a*(1 + rho0*Tm)) == 0,
    'rho_+ -> rho_+ (1 - rho_+ T)^-1': sp.simplify(pull(rhop_b) - rhop_b/(1 - rhop_b*Tm)) == 0,
    'rho_I (Scri cap iota+) -> rho_I (1 - rho_+ T)  [not fixed]': sp.simplify(pull(rhoI_b) - rhoI_b*(1 - rhop_b*Tm)) == 0,
    'v (interior iota+) -> v - rho_+ T  [not fixed]': sp.simplify(pull(v) - (v - rhop_c*Tm)) == 0,
}
for k, val in checks.items():
    print('(c)', k, val)
    ok.append(val)

# boost factor at null infinity: u' = t' - |x'| -> a(omega)^-1 ... check u' = u / (cosh b + cos th sinh b) as r -> oo
b, th, u = sp.symbols('beta theta u', real=True)
C, S = sp.cosh(b), sp.sinh(b)
tt = (r + u)*C + r*sp.cos(th)*S
xw = r*sp.cos(th)*C + (r + u)*S
xp = sp.sqrt(xw**2 + r**2*sp.sin(th)**2)
lim_r = sp.limit(sp.simplify((xp)/r), r, sp.oo)
num = {b: sp.Rational(3, 10), th: sp.Rational(7, 10), u: sp.Rational(13, 10)}
up = (tt - xp).subs(num)
val = sp.N(up.subs(r, 10**8), 30)
pred = sp.N((u/(C + sp.cos(th)*S)).subs(num), 30)
r_ratio = sp.N(lim_r.subs(num), 30)
pred_r = sp.N((C + sp.cos(th)*S).subs(num), 30)
okb = abs(val - pred) < 1e-6 and abs(r_ratio - pred_r) < 1e-20
print("boost: u' -> a u and |x'| ~ |x|/a with a = (cosh b + cos th sinh b)^-1:", okb, val, pred)
ok.append(okb)
# so |x'|^-2 (du')^2 ~ a^4 |x|^-2 du^2: h = m(a^4 - 1)

# L^2 norm: int_{S^3} (w.omega)^2 = |w|^2 |S^3|/4, |S^3| = 2 pi^2  =>  ||S_w||^2 = pi^2 c^2 / 2
ps, ch, ph = sp.symbols('psi chi phi')
vol = sp.sin(ps)**2*sp.sin(ch)
S3 = sp.integrate(sp.integrate(sp.integrate(vol, (ph, 0, 2*sp.pi)), (ch, 0, sp.pi)), (ps, 0, sp.pi))
I1 = sp.integrate(sp.integrate(sp.integrate(sp.cos(ps)**2*vol, (ph, 0, 2*sp.pi)), (ch, 0, sp.pi)), (ps, 0, sp.pi))
ok.append(S3 == 2*sp.pi**2 and sp.simplify(I1 - S3/4) == 0)
print('|S^3| = 2 pi^2 and int omega_1^2 = |S^3|/4:', ok[-1], S3, I1)

# Step 3 of Lemma iii-a-3-2: (x d_x - y d_y)(psi(y) u) = psi (x d_x - y d_y) u - y psi'(y) u
x, y = sp.symbols('x y', positive=True)
U = sp.Function('U')(x, y); psi = sp.Function('psi')(y)
L = lambda w: x*sp.diff(w, x) - y*sp.diff(w, y)
diff = sp.simplify(L(psi*U) - (psi*L(U) - y*sp.diff(psi, y)*U))
ok.append(diff == 0)
print("(x d_x - y d_y)(psi u) = psi f - y psi' u (minus sign):", ok[-1])
print('ALL', 'OK' if all(ok) else 'FAIL', len(ok), 'checks')
