import sympy as sp, pickle, itertools
exec(open('g1_frame.py').read().split("# check the transport equations")[0])
R44 = Ricf(e4, e4); R33 = Ricf(e3, e3); R34 = Ricf(e3, e4)
R41 = Ricf(e4, e1); R31 = Ricf(e3, e1); R11 = Ricf(e1, e1)
RC = dict(chi=chi, chib=chib, eta=eta, etab=etab, om=om, omb=omb)
names = list(RC)
quad = [(p, q) for p, q in itertools.combinations_with_replacement(names, 2)]
ric = dict(R44=R44, R33=R33, R34=R34, R41=R41, R31=R31, R11=R11)
# also allow derivative terms e1(eta), e1(etab), e1(om) etc for dropped equations
d1 = {('e1', n): der(e1, RC[n]) for n in names}

def fit(lhs, allow_d1=False, lin=True):
    coeffs = []
    basis = []
    for p, q in quad:
        basis.append((f'{p}*{q}', RC[p]*RC[q]))
    for k, val in ric.items():
        basis.append((k, val))
    if allow_d1:
        for (op, n), val in d1.items():
            basis.append((f'e1({n})', val))
    syms = sp.symbols('k0:%d' % len(basis))
    expr = sp.expand(sp.simplify(lhs - sum(s*bv for s, (nm, bv) in zip(syms, basis))))
    # collect over derivative monomials
    expr = sp.expand(expr*sp.exp(4*a))  # clear exponentials somewhat
    # substitute random-ish replacement of functions by polynomials to get linear equations
    import random
    eqs = []
    random.seed(1)
    for trial in range(60):
        subsd = {}
        pa = sum(random.randint(-3, 3)*m for m in [1, u, v, th, u*v, u*th, v*th, u**2, v**2, th**2, u*v*th])
        pc = sum(random.randint(-3, 3)*m for m in [1, u, v, th, u*v, u*th, v*th, u**2, v**2, th**2])
        pb = sum(random.randint(-3, 3)*m for m in [1, u, v, th, u*v, u*th, v*th, u**2, v**2, th**2])
        e = expr.subs({a: pa, c: pc, b: pb}).doit()
        pt = {u: sp.Rational(random.randint(-5, 5), 7), v: sp.Rational(random.randint(-5, 5), 7), th: sp.Rational(random.randint(-5, 5), 7)}
        eqs.append(sp.nsimplify(e.subs(pt)))
    sol = sp.solve(eqs, syms, dict=True)
    if not sol:
        return None
    s = sol[0]
    out = {nm: s.get(sy, sy) for sy, (nm, bv) in zip(syms, basis)}
    return {k: vv for k, vv in out.items() if vv != 0}

targets = {
  'e4 eta': der(e4, eta), 'e3 etab': der(e3, etab), 'e3 om': der(e3, om), 'e4 omb': der(e4, omb),
  'e4 etab': der(e4, etab), 'e3 eta': der(e3, eta),
}
for k, val in targets.items():
    print(k, fit(val))
for k, val in {'e3 chi': der(e3, chi), 'e4 chib': der(e4, chib)}.items():
    print(k, fit(val, allow_d1=True))
