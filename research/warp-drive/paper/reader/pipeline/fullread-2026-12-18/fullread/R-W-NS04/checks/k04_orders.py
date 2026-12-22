"""k04: orders and the absorption of the second form. Exact (sympy)."""
import sympy as sp
s, m, dl, d0, rho, C, eta, cl = sp.symbols('s m delta delta_0 rho C eta c_ell', real=True)
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
k = s - (m - 1)/2                                   # order of a-check (the commutant), kk = s - (m-1)/2
o_a2 = 2*k; o_ups = -1 + dl; o_q = o_a2 + o_ups; o_ql = o_q + m
o_Ups = k + o_ups + k + m                            # A* Op(upsilon) A L
ok('O1 order of q_eps = a^2 upsilon is 2s - m + delta', sp.simplify(o_q - (2*s - m + dl)) == 0)
ok('O2 order of q_eps ell is 2s + delta', sp.simplify(o_ql - (2*s + dl)) == 0)
ok('O3 order of Upsilon_eps = A* Op(upsilon) A L is 2s + delta', sp.simplify(o_Ups - (2*s + dl)) == 0)
ok('O4 Op(q_eps ell) - Upsilon_eps: q_eps (ell_f - ell) has order 2s - 1 + delta', sp.simplify(o_q + (m - 1) - (2*s - 1 + dl)) == 0)
ok('O5 an operator of order 2s - 1 + delta pairs within C||w||^2_(s - 1/2 + delta)',
   sp.simplify(2*(s - sp.Rational(1, 2) + dl) - (2*s - 1 + dl) - dl) == 0)
# Step 2: A maps H^(s-1+delta) to H^((m-1)/2 - 1 + delta), Op(upsilon)* maps that to H^((m-1)/2)
ok('O6 Step 2 mapping: (s - 1 + delta) - kk = (m-1)/2 - 1 + delta', sp.simplify((s - 1 + dl) - k - ((m - 1)/2 - 1 + dl)) == 0)
ok('O7 Step 2 mapping: ((m-1)/2 - 1 + delta) - (-1 + delta) = (m-1)/2', sp.simplify(((m - 1)/2 - 1 + dl) - o_ups - (m - 1)/2) == 0)
ok('O8 pairing H^((1-m)/2) x H^((m-1)/2) is the L^2 duality', sp.simplify((1 - m)/2 + (m - 1)/2) == 0)
# absorption: ||v||_(s-1+delta) <= C ||v||_(s-1/2+delta_0) iff delta <= 1/2 + delta_0; delta in (0, 1/4], delta_0 in (0, 1/4]
for dv in [sp.Rational(1, 100), sp.Rational(1, 4)]:
    for d0v in [sp.Rational(1, 100), sp.Rational(1, 4)]:
        ok(f'O9 absorption at delta = {dv}, delta_0 = {d0v}', (s - 1 + dv) - (s - sp.Rational(1, 2) + d0v) <= 0)
# Step 1: Op(upsilon)* has order -1 + delta <= 0, so it is bounded on H^((m-1)/2) and keeps strong convergence
ok('O10 order of Op(upsilon)* is <= 0 for delta <= 1/4', (-1 + sp.Rational(1, 4)) <= 0)
# mu rho^m = rho
mm = sp.symbols('mm', positive=True); rp = sp.symbols('rp', positive=True)
ok('O11 mu rho^m = rho for mu = rho^(-(m-1))', sp.simplify(rp**(-(mm - 1))*rp**mm - rp) == 0)
# rho log(1/rho) lies in S^(-1+delta) for every delta > 0 and not in S^(-1): lam = 1/rho -> oo
lam = sp.symbols('lam', positive=True); dp = sp.symbols('dp', positive=True)
ok('O12 lam^(-1) log lam / lam^(-1+delta) -> 0 for delta > 0', sp.limit(lam**(-1)*sp.log(lam)/lam**(-1 + dp), lam, sp.oo) == 0)
ok('N12 control: lam^(-1) log lam / lam^(-1) -> oo (not order -1)', sp.limit(sp.log(lam), lam, sp.oo) == sp.oo)
# perturbation: with c_ell/2 and eta_ell/2 the retraction length bound is unchanged: (eta/2) * (C/(c/2)) = C eta / c
ok('O13 perturbed length bound (eta/2)(C/(c/2)) = C eta / c', sp.simplify((eta/2)*(C/(cl/2)) - C*eta/cl) == 0)
# negative controls
ok('N1 control: FINDINGS order 2kk - m + delta equals 2s - m + delta only at m = 1',
   sp.solve(sp.Eq(2*k - m + dl, 2*s - m + dl), m) == [1])
ok('N2 control: delta = 1 is not absorbed for delta_0 <= 1/4', not ((s - 1 + 1) - (s - sp.Rational(1, 2) + sp.Rational(1, 4)) <= 0))
ok('N3 control: an order-0 upsilon (dropping rho log) would give Upsilon of order 2s + 1, not absorbed',
   sp.simplify((k + 0 + k + m) - (2*s + 1)) == 0)
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
