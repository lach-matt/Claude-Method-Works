"""Second reader, batch I, RR02-m2: the homogeneous stage estimates of Ch 9 with the corrected size of f.

The difference of the n-th and n'-th stage solutions solves eq:stage-estimates without forcing, with data at t_n
of size t_n^-1 (e, z, p) and O(1) (f); t = 1 + tau0 - tau runs from t_n down to t >= 1.
Assume e, z <= A/t_n, f <= B t/t_n, p <= D t^(-1/2) t_n^(-1/2) on [t, t_n] and compute what each line returns.
Each line must return its own size (times constants, plus factors that are small for t >= T0 large).
Negative control: with f of size O(1) (no decay in t_n) the p-line no longer tends to zero as t_n -> oo.
sympy, exact.  Run: python3 m2_feedback.py
"""
import sympy as sp

t, tn, s = sp.symbols('t t_n s', positive=True)
A, B, D, C, f0, e0 = sp.symbols('A B D C f_0 e_0', positive=True)
ok = True


def report(name, good):
    global ok
    ok &= bool(good)
    print(('ok      ' if good else 'FAIL    ') + name)


I = lambda expr: sp.integrate(expr.subs(t, s), (s, t, tn))
e_, z_, f_, p_ = A / tn, A / tn, B * t / tn, D * t**sp.Rational(-1, 2) * tn**sp.Rational(-1, 2)

# e-line: e <= e(t_n) + C int (t^-2 e + t^-3/2 z + t^-3 f)
e_line = e0 / tn + C * I(t**-2 * e_ + t**sp.Rational(-3, 2) * z_ + t**-3 * f_)
report('e-line returns O(1/t_n): t_n * (e-line) is bounded as t_n -> oo',
       sp.limit(tn * e_line, tn, sp.oo).is_finite)

# f-line: t^-3/2 f <= t_n^-3/2 f(t_n) + C int t^-3/2 e
f_line = t**sp.Rational(3, 2) * (tn**sp.Rational(-3, 2) * f0 + C * I(t**sp.Rational(-3, 2) * e_))
report('f-line returns O(t/t_n): (f-line)/(t/t_n) is bounded uniformly (t <= t_n)',
       sp.simplify(f_line / (t / tn) - (f0 * sp.sqrt(t / tn) + 2 * C * A * (1 - sp.sqrt(t / tn)))) == 0)
report('f-line is not O((t/t_n)^(3/2)): ratio unbounded as t_n -> oo at fixed t',
       sp.limit(f_line / (t / tn)**sp.Rational(3, 2), tn, sp.oo) == sp.oo)

# z-line: z <= z(t_n) + C int (t^-3/2 (z + e + p) + t^-5/2 f)
z_line = e0 / tn + C * I(t**sp.Rational(-3, 2) * (z_ + e_ + p_) + t**sp.Rational(-5, 2) * f_)
report('z-line returns O(1/t_n)', sp.limit(tn * z_line, tn, sp.oo).is_finite)

# p-line: t^(1/2) p <= t_n^(1/2) p(t_n) + C int t^(1/2) (t^-1 e + t^-2 f + t^-3/2 (z + p))
p_int = I(sp.sqrt(t) * (e_ / t + f_ / t**2 + t**sp.Rational(-3, 2) * (z_ + p_)))
p_line = (sp.sqrt(tn) * e0 / tn + C * p_int) / sp.sqrt(t)
report('p-line returns O(t^(-1/2) t_n^(-1/2)): sqrt(t t_n) * (p-line) bounded as t_n -> oo',
       sp.limit(sp.sqrt(t * tn) * p_line, tn, sp.oo).is_finite)
# the log term of the z + p part: int t^-1 A/t_n = (A/t_n) log(t_n/t), which is o(t_n^(-1/2))
report('the log term (A/t_n) log(t_n/t) is o(t_n^(-1/2))',
       sp.limit(sp.sqrt(tn) * (A / tn) * sp.log(tn / t), tn, sp.oo) == 0)

# negative control: f of size O(1) (B, not B t/t_n) in the p-line: no decay in t_n
p_ctrl = I(sp.sqrt(t) * (B / t**2)) / sp.sqrt(t)
report('control: f = O(1) gives a p-line term that does not tend to 0 as t_n -> oo (must be nonzero)',
       sp.limit(p_ctrl, tn, sp.oo) != 0)

print('PASS' if ok else 'FAIL')
