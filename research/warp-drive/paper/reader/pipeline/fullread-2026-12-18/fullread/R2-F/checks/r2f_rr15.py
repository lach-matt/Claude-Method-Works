#!/usr/bin/env python3
"""R2-F second reading of RR15 (Ch 21): every chart coordinate of eq iii-b-2-2 under the lift of
Phi_m : t -> t - T (T = T_m(|x|), x and omega fixed), compared with the list in the proof of Lemma iii-b-3-5 (c)
as printed and as patched; and the Leibniz sign of Step 3 of Lemma iii-a-3-2. Exact (sympy). Exit 1 on a failure.
Run: python3 -I r2f_rr15.py"""
import sys
import sympy as sp

fails = 0
def check(name, ok):
    global fails
    ok = bool(ok)
    print(("PASS " if ok else "FAIL ") + name)
    fails += (not ok)

t, r, T = sp.symbols('t r T', real=True)          # r = |x| > 0
pull = lambda e: sp.simplify(e.subs(t, t - T))
same = lambda a, b: sp.simplify(a - b) == 0
t0 = t - r
charts = {   # chart: {coordinate name: expression in (t, r)}
    'interior I0':   {'tau': t / r, 'rho': 1 / r},
    'I0 cap Scri':   {'rho0': 1 / (r - t + 2), 'rhoI': (r - t + 2) / r},
    'interior Scri': {'t0': t0, 'rhoI': 1 / r},
    'Scri cap iota': {'rhoI': (t - r + 2) / r, 'rhop': 1 / (t - r + 2)},
    'interior iota': {'rhop': 1 / r, 'v': t0 / r},
    'iota cap K':    {'rhop': 1 / r, 'rhoK': r / t0},
    'interior K':    {'rhoK': 1 / t0},     # and x, fixed
}
rho = 1 / r
# the list after the patch: chart -> {coordinate: image}; everything not listed is fixed
C = charts
patched = {
    'interior I0':   {'tau': C['interior I0']['tau'] - rho * T},
    'I0 cap Scri':   {'rho0': C['I0 cap Scri']['rho0'] / (1 + C['I0 cap Scri']['rho0'] * T),
                      'rhoI': C['I0 cap Scri']['rhoI'] * (1 + C['I0 cap Scri']['rho0'] * T)},
    'interior Scri': {'t0': t0 - T},
    'Scri cap iota': {'rhop': C['Scri cap iota']['rhop'] / (1 - C['Scri cap iota']['rhop'] * T),
                      'rhoI': C['Scri cap iota']['rhoI'] * (1 - C['Scri cap iota']['rhop'] * T)},
    'interior iota': {'v': C['interior iota']['v'] - C['interior iota']['rhop'] * T},
    'iota cap K':    {'rhoK': C['iota cap K']['rhoK'] / (1 - C['iota cap K']['rhop'] * C['iota cap K']['rhoK'] * T)},
    'interior K':    {'rhoK': C['interior K']['rhoK'] / (1 - C['interior K']['rhoK'] * T)},
}
# the list as printed (no rho_I entries, no v entry; "the other coordinates fixed")
printed = {k: {c: e for c, e in d.items() if not (c == 'rhoI' and k in ('I0 cap Scri', 'Scri cap iota'))
               and not (c == 'v')} for k, d in patched.items()}
for name, coords in charts.items():
    okp, okq = True, True
    for c, e in coords.items():
        img = pull(e)
        okp &= same(img, patched[name].get(c, e))
        okq &= same(img, printed[name].get(c, e))
    check("chart %-14s: patched list exact" % name, okp)
    print("      chart %-14s: printed list %s" % (name, "exact" if okq else "WRONG (a coordinate it calls fixed moves)"))
    if name in ('I0 cap Scri', 'Scri cap iota', 'interior iota'):
        check("chart %-14s: printed list is wrong here (negative control)" % name, not okq)
    else:
        check("chart %-14s: printed list is right here" % name, okq)
# rho_+ = 1/|x| is fixed in the charts near the interior of iota+ and near iota+ cap K+ (the printed entry
# rho_+ -> rho_+(1 - rho_+ T)^-1 belongs to the chart near Scri cap iota+ only)
check("rho_+ = 1/|x| is fixed in the two charts where it is 1/|x|",
      same(pull(charts['interior iota']['rhop']), charts['interior iota']['rhop']))
check("rho_+ -> rho_+(1 - rho_+ T)^-1 would be wrong for rho_+ = 1/|x|",
      not same(pull(1 / r), (1 / r) / (1 - T / r)))
# the factors are 1 + O(rho): rho = |x|^-1 in each chart, and T in rho C^infty, so rho0 T, rho_+ T are O(rho rho0), O(rho rho_+)
a = sp.symbols('a')    # T = rho * a with a smooth
check("rho = rho0 rhoI near I0 cap Scri", same(C['I0 cap Scri']['rho0'] * C['I0 cap Scri']['rhoI'], rho))
check("rho = rhoI rho_+ near Scri cap iota+", same(C['Scri cap iota']['rhoI'] * C['Scri cap iota']['rhop'], rho))
check("1/t0 = rho_+ rho_K near iota+ cap K+", same(C['iota cap K']['rhop'] * C['iota cap K']['rhoK'], 1 / t0))

# Step 3 of Lemma iii-a-3-2: (x d_x - y d_y)(psi(y) u) = psi (x d_x - y d_y)u - y psi'(y) u
x, y = sp.symbols('x y', positive=True)
U = sp.Function('U')(x, y); psi = sp.Function('psi')(y)
L = lambda w: x * sp.diff(w, x) - y * sp.diff(w, y)
check("Step 3: (x d_x - y d_y)(psi u) = psi L u - y psi' u", same(L(psi * U), psi * L(U) - y * sp.diff(psi, y) * U))
check("Step 3: the printed + sign is wrong (negative control)", not same(L(psi * U), psi * L(U) + y * sp.diff(psi, y) * U))
# and the integral formula: F(x,y) = int_y^1 f(xy/s, s) ds/s solves L F = f (checked for a polynomial f)
s = sp.symbols('s', positive=True)
f = lambda X, Y: X**2 * Y**3 + 3 * X * Y + Y**5
F = sp.integrate(f(x * y / s, s) / s, (s, y, 1))
check("Step 3: L(int_y^1 f(xy/s, s) ds/s) = f for a test polynomial f", same(L(F), f(x, y)))

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
