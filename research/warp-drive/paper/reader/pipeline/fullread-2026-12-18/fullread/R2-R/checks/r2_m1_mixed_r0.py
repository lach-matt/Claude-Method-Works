"""Second reader, RR43-M1: is the mixed part R^(0)_x of Ric^H(g0 + lam W_in + lam W_out) nonzero?

Independent of the referee's c4: computes the full reduced Ricci tensor Ric^H (with the gauge term
-1/2 (g_m rho d_n D^rho + g_n rho d_m D^rho), D relative to g0), not only its angular trace, in a local
model.  The order-lambda^0 terms bilinear in (W_in, W_out) carry exactly two phase derivatives, so they are
algebraic in (W, F W, F^2 W) with coefficients built from the values of g0, dv, du at the point; terms with
Gamma[g0] or with an X-derivative of a wave are O(lambda).  So the bilinear lambda^0 part is that of the model
    g = -2 s du dv + sum_k (1 + P_k(v) + Q_k(u)) dy_k^2,     g0 = -2 s du dv + |dy|^2  (flat, s = e^(2 sigma)),
with P_k = lam a_k(v/lam), Q_k = lam b_k(u/lam), a and b the eigenvalues of W_TT^in, W_TT^out in an orthonormal
frame of the sphere (both waves are diagonal in the frame (d theta, c dphi1, s dphi2), eq:waves).
Controls: R^(-1) = 0 for traceless a, b; the theta-mean of the P^2 part is -1/4 <|F1 W|^2> dv dv (Isaacson,
lem:mean-leading); the angular trace of the mixed part equals g0^(uv) F1F2 <W_in, W_out> (eq:two-dust-trace-mixed
with q = 0) -- a cross-check of the paper's own formula, not an input.
"""
import sympy as sp

u, v, s, eps, lam = sp.symbols('u v s epsilon lambda', positive=True)
y = sp.symbols('y1:4')
X = [u, v, *y]
P = [sp.Function(f'P{k}')(v) for k in range(3)]
Q = [sp.Function(f'Q{k}')(u) for k in range(3)]

g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -s
for k in range(3):
    g[2 + k, 2 + k] = 1 + eps * P[k] + eps * Q[k]
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = -1 / s
for k in range(3):
    gi[2 + k, 2 + k] = 1 / g[2 + k, 2 + k]

n = 5
Gam = [[[sp.S(0)] * n for _ in range(n)] for _ in range(n)]
for r in range(n):
    for a in range(n):
        for b in range(n):
            Gam[r][a][b] = sp.simplify(sum(gi[r, c] * (sp.diff(g[c, a], X[b]) + sp.diff(g[c, b], X[a])
                                                       - sp.diff(g[a, b], X[c])) for c in range(n)) / 2)
Ric = sp.zeros(n, n)
for a in range(n):
    for b in range(n):
        Ric[a, b] = (sum(sp.diff(Gam[r][a][b], X[r]) for r in range(n))
                     - sum(sp.diff(Gam[r][a][r], X[b]) for r in range(n))
                     + sum(Gam[r][r][c] * Gam[c][a][b] for r in range(n) for c in range(n))
                     - sum(Gam[r][b][c] * Gam[c][a][r] for r in range(n) for c in range(n)))
D = [sum(gi[a, b] * Gam[r][a][b] for a in range(n) for b in range(n)) for r in range(n)]  # Gamma[g0] = 0
RicH = sp.zeros(n, n)
for m in range(n):
    for nn in range(n):
        RicH[m, nn] = Ric[m, nn] - sp.Rational(1, 2) * sum(g[m, r] * sp.diff(D[r], X[nn]) + g[nn, r] * sp.diff(D[r], X[m])
                                                           for r in range(n))

# two-scale substitution: P_k = lam a_k(th1), P_k' = a1_k, P_k'' = a2_k / lam ; likewise Q with b
a0 = sp.symbols('a0:3'); a1 = sp.symbols('ap0:3'); a2 = sp.symbols('app0:3')
b0 = sp.symbols('b0:3'); b1 = sp.symbols('bp0:3'); b2 = sp.symbols('bpp0:3')
def twoscale(expr):
    rep = {}
    for k in range(3):
        rep[sp.Derivative(P[k], (v, 2))] = a2[k] / lam
        rep[sp.Derivative(Q[k], (u, 2))] = b2[k] / lam
    e = expr.subs(rep)
    rep1 = {}
    for k in range(3):
        rep1[sp.Derivative(P[k], v)] = a1[k]
        rep1[sp.Derivative(Q[k], u)] = b1[k]
    e = e.subs(rep1)
    rep0 = {P[k]: lam * a0[k] for k in range(3)}
    rep0.update({Q[k]: lam * b0[k] for k in range(3)})
    return e.subs(rep0)

names = ['u', 'v', 'y1', 'y2', 'y3']
R0 = {}
Rm1 = {}
for m in range(n):
    for nn in range(m, n):
        ser = sp.series(RicH[m, nn], eps, 0, 3).removeO()
        e1 = sp.expand(twoscale(ser.coeff(eps, 1)))
        e2 = sp.expand(twoscale(ser.coeff(eps, 2)))
        Rm1[(m, nn)] = sp.simplify(e1.coeff(lam, -1))
        R0[(m, nn)] = sp.expand(e2.coeff(lam, 0))   # lambda^0 coefficient of the quadratic part

trace_a = {a0[2]: -a0[0] - a0[1], a1[2]: -a1[0] - a1[1], a2[2]: -a2[0] - a2[1]}
trace_b = {b0[2]: -b0[0] - b0[1], b1[2]: -b1[0] - b1[1], b2[2]: -b2[0] - b2[1]}
print('R^(-1) (linear, order 1/lam), traceless waves:')
ok = True
for key, val in Rm1.items():
    vv = sp.simplify(val.subs(trace_a).subs(trace_b))
    if vv != 0:
        ok = False
        print('  ', names[key[0]], names[key[1]], vv)
print('  all zero:', ok)

def split(expr):
    """split a quadratic lambda^0 term into its in-in, out-out and bilinear in-out parts"""
    A = set(a0 + a1 + a2); B = set(b0 + b1 + b2)
    inin = outout = mixed = sp.S(0)
    for t in sp.Add.make_args(expr):
        fa = t.free_symbols & A; fb = t.free_symbols & B
        if fa and fb:
            mixed += t
        elif fa:
            inin += t
        elif fb:
            outout += t
    return inin, outout, mixed

print('\nBilinear (mixed) lambda^0 part of Ric^H, generic diagonal waves:')
MIX = {}
for key, val in R0.items():
    inin, outout, mixed = split(val)
    MIX[key] = sp.simplify(mixed)
    if MIX[key] != 0:
        print('  ', names[key[0]], names[key[1]], ':', sp.factor(MIX[key]))

# Control 1: Isaacson mean of the in-in part, harmonic a(th) = alpha cos th, F1 a = -alpha sin th, F1^2 a = -a
th1, th2 = sp.symbols('theta1 theta2', real=True)
al = sp.symbols('al0:3'); be = sp.symbols('be0:3')
alt = sp.symbols('alt0:3'); bet = sp.symbols('bet0:3')
def wave_in(k):   # a_k = al_k cos th1 + alt_k sin th1
    return al[k] * sp.cos(th1) + alt[k] * sp.sin(th1)
def wave_out(k):
    return be[k] * sp.cos(th2) + bet[k] * sp.sin(th2)
sub = {}
for k in range(3):
    A = wave_in(k); B = wave_out(k)
    sub[a0[k]] = A; sub[a1[k]] = sp.diff(A, th1); sub[a2[k]] = sp.diff(A, th1, 2)
    sub[b0[k]] = B; sub[b1[k]] = sp.diff(B, th2); sub[b2[k]] = sp.diff(B, th2, 2)
inin_vv = split(R0[(1, 1)])[0]
mean_vv = sp.integrate(sp.integrate(inin_vv.subs(sub), (th1, 0, 2 * sp.pi)), (th2, 0, 2 * sp.pi)) / (4 * sp.pi ** 2)
F1W2 = sum(sp.diff(wave_in(k), th1) ** 2 for k in range(3))   # |F1 W|^2 in the orthonormal frame, angular
iso = -sp.Rational(1, 4) * sp.integrate(F1W2, (th1, 0, 2 * sp.pi)) / (2 * sp.pi)
print('\nControl, Isaacson mean of the vv component: computed', sp.simplify(mean_vv), ' expected', sp.simplify(iso),
      ' equal:', sp.simplify(mean_vv - iso) == 0)
others = [sp.simplify(sp.integrate(sp.integrate(split(R0[k])[0].subs(sub), (th1, 0, 2 * sp.pi)), (th2, 0, 2 * sp.pi)))
          for k in R0 if k != (1, 1)]
print('Control, other components of the in-in mean all zero:', all(o == 0 for o in others))

# Control 2 / cross-check: angular trace of the mixed part vs g0^(uv) F1F2 <W_in, W_out> = -(1/s) F1F2 sum a_k b_k
trace_mix = sum(MIX[(2 + k, 2 + k)] for k in range(3))
pred = -(1 / s) * sum(sp.diff(wave_in(k), th1) * sp.diff(wave_out(k), th2) for k in range(3))
tl = {al[2]: -al[0] - al[1], alt[2]: -alt[0] - alt[1], be[2]: -be[0] - be[1], bet[2]: -bet[0] - bet[1]}
print('Cross-check eq:two-dust-trace-mixed (q = 0), traceless waves: trace of mixed part minus',
      'g0^(uv) F1F2 <W_in,W_out> =', sp.simplify((trace_mix.subs(sub) - pred).subs(tl)))

# The actual waves: eq:waves in the frame (d theta, c dphi1, s dphi2): diag(-(p1+p2), p1, p2),
# p1 = (2c^2 G - s^2 F)/3, p2 = (2 s^2 F - c^2 G)/3, F = A h sin th, G = A h cos th (amplitude factors kept apart).
c2 = sp.symbols('c2', positive=True)   # c^2 = cos^2(theta), s^2 = 1 - c^2
def eig(th, amp):
    F = amp * sp.sin(th); G = amp * sp.cos(th); sq = 1 - c2
    p1 = (2 * c2 * G - sq * F) / 3; p2 = (2 * sq * F - c2 * G) / 3
    return [-(p1 + p2), p1, p2]
A1, A2 = sp.symbols('A1 A2', positive=True)
ain = eig(th1, A1); bout = eig(th2, A2)
subW = {}
for k in range(3):
    subW[a0[k]] = ain[k]; subW[a1[k]] = sp.diff(ain[k], th1); subW[a2[k]] = sp.diff(ain[k], th1, 2)
    subW[b0[k]] = bout[k]; subW[b1[k]] = sp.diff(bout[k], th2); subW[b2[k]] = sp.diff(bout[k], th2, 2)
print('\nMixed part of R^(0) for the waves of eq:waves (both families), with q = 0:')
nonzero = []
for key in sorted(MIX):
    val = sp.simplify(sp.expand(sp.expand_trig(MIX[key].subs(subW))))
    if val != 0:
        nonzero.append(key)
        print('  ', names[key[0]], names[key[1]], ':', sp.factor(val))
pt = {A1: 1, A2: 1, s: 1, c2: sp.Rational(1, 3), th1: sp.Rational(3, 10), th2: sp.Rational(7, 10)}
for key in nonzero:
    print('   value at a sample point', names[key[0]], names[key[1]], sp.N(MIX[key].subs(subW).subs(pt), 8))
print('RESULT: mixed part nonzero:', bool(nonzero))

# The torus-polarised waves of the n-family chapter (one null phase each, polarisation dphi1^2 - dphi2^2, one
# transverse orbit direction y1): a = (0, 2 xi cos th1, -2 xi cos th1), b = (0, 2 eta cos th2, -2 eta cos th2).
xi, eta = sp.symbols('xi eta', positive=True)
at = [sp.S(0), 2 * xi * sp.cos(th1), -2 * xi * sp.cos(th1)]
bt = [sp.S(0), 2 * eta * sp.cos(th2), -2 * eta * sp.cos(th2)]
subT = {}
for k in range(3):
    subT[a0[k]] = at[k]; subT[a1[k]] = sp.diff(at[k], th1); subT[a2[k]] = sp.diff(at[k], th1, 2)
    subT[b0[k]] = bt[k]; subT[b1[k]] = sp.diff(bt[k], th2); subT[b2[k]] = sp.diff(bt[k], th2, 2)
print('\nTorus-polarised pair, mixed part of R^(0) with q = 0:')
for key in sorted(MIX):
    val = sp.simplify(MIX[key].subs(subT))
    if val != 0:
        print('  ', names[key[0]], names[key[1]], ':', sp.factor(val))
print('expected from the exact torus metric (D = 0 there, its lam^2 term torus-only): uv component',
      '-2 xi eta sin th1 sin th2 (s = 1)')
