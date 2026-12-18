"""RR53 check c03: lem:edge-next-family, by running the recursion (R) from c_(1,0) with mu0 = m^2 general.

Uses the rows of Q and q derived from the metric in c02 (run c02_seed_rows.py first; it writes c02_rows.pkl),
the transport operator T of eq:layer-components, Pol and Pol+ of eq:layer-pol-plus.  Solves each transport
exactly (sums of powers of r), and compares every displayed intermediate of the proof (c_(2,0), c_(3,0),
(Q c_(2,0))_v, the rows of Q c_(3,0), [D_X H_3]_(0,r), I, J, G(r0), G(1), t1..t4) and the final
c_(4,0),vv(sqrt(mu0)) = A mu0^(-9/4) omega_k (alpha4 - k beta4) with the chapter.  Then step (7) in exact
rationals.  sympy 1.14.
"""
import os, pickle
import sympy as sp
from sympy import Rational as R_

here = os.path.dirname(os.path.abspath(__file__))
r, r0, s = sp.symbols('r r0 s', positive=True)
m = sp.symbols('m', positive=True)
k, A = sp.symbols('k A')
th = sp.symbols('theta')
I = sp.I
mu0 = m**2
F = 1 - mu0/r**2

raw = pickle.load(open(os.path.join(here, 'c02_rows.pkl'), 'rb'))
ns = {}
exec('from sympy import *', ns)
rows = {kk: eval(vv, ns) for kk, vv in raw.items()}
# rename symbols of c02 (r, m, k, theta are created there without assumptions for r) to ours
sym_r = [x for x in set().union(*[e.free_symbols for e in rows.values()]) if x.name == 'r'][0]
sym_m = [x for x in set().union(*[e.free_symbols for e in rows.values()]) if x.name == 'm'][0]
sym_k = [x for x in set().union(*[e.free_symbols for e in rows.values()]) if x.name == 'k'][0]
names = ['fvv', 'fvr', 'frr', 'fv', 'fr', 'fP', 'fS']
FN = {n: sp.Function(n)(sym_r) for n in names}
comp = ['vv', 'vr', 'rr', 'v', 'r', 'P', 'S']

def apply_row(row, c):
    e = row
    for n, cc in zip(names, comp):
        e = e.subs(FN[n], c[cc].subs(r, sym_r))
    e = e.doit().subs({sym_r: r, sym_m: m, sym_k: k})
    return e

# qt in the saved form still carries removable theta; evaluate at a fixed angle after checking independence
def Qop(c):
    return {cc: sp.simplify(apply_row(rows['Q'+cc], c)) for cc in comp}

_th = sp.Symbol('theta')
QT_ROW = sp.simplify(rows['qt'].subs(_th, sp.pi/4))
assert sp.simplify(rows['qt'].subs(_th, sp.pi/6) - QT_ROW) == 0     # the q_t row does not depend on theta
assert sp.simplify(sp.expand_trig(rows['qt'] - QT_ROW)) == 0               # at every angle

def qop(c):
    out = {cc: sp.simplify(apply_row(rows['q'+cc], c)) for cc in ('v', 'r')}
    out['t'] = sp.simplify(apply_row(QT_ROW, c))
    return out

def Top(c):
    L = R_(3, 2)/r
    d = lambda f: sp.diff(f, r)
    return {'vv': -I*(d(c['vv']) + L*c['vv'] + 2*mu0*c['vr']/r**3),
            'vr': -I*(d(c['vr']) + L*c['vr'] + mu0*c['rr']/r**3),
            'rr': -I*(d(c['rr']) + L*c['rr']),
            'v': -I*(d(c['v']) + c['v']/(2*r) + mu0*c['r']/r**3),
            'r': -I*(d(c['r']) + c['r']/(2*r)),
            'P': -I*(d(c['P']) - c['P']/(2*r)),
            'S': -I*(d(c['S']) - c['S']/(2*r))}

def Pol(c):
    return {'v': -(F*c['rr'] + 3*c['P']/r**2)/2, 'r': c['rr'], 't': c['r']}

def Polplus(V):
    return {'vv': V['r']/4, 'vr': -V['r']/2, 'rr': V['r'], 'v': -V['t']/2, 'r': V['t'],
            'P': -(F*V['r'] + 2*V['v'])*r**2/3, 'S': sp.Integer(0)}

def integ(expr, lo, hi):
    """integral over s from lo to hi of a finite sum of c * s^p."""
    expr = sp.expand(expr)
    tot = 0
    for term in sp.Add.make_args(expr):
        cf, p = term.as_coeff_exponent(s)
        assert not cf.has(s), term
        if p == -1:
            tot += cf*(sp.log(hi) - sp.log(lo))
        else:
            tot += cf*(hi**(p + 1) - lo**(p + 1))/(p + 1)
    return tot

def solve_first(a, g, f0):
    """f' + (a/r) f = g, f(r0) = f0."""
    return sp.expand(r**(-a)*(r0**a*f0 + integ((s**a*g.subs(r, s)), r0, r)))

def step(c):
    dc = {cc: sp.diff(c[cc], r0) for cc in comp}
    Tdc = Top(dc)
    Qc = Qop(c)
    rhs = {cc: sp.expand(I*Tdc[cc] - Qc[cc]) for cc in comp}       # T c_next = rhs
    Pd = Pol(dc); qc = qop(c)
    V = {key: (Pd[key] + qc[key]).subs(r, r0) for key in ('v', 'r', 't')}
    data = {cc: sp.expand(I*val.subs(r, r0)) for cc, val in Polplus(V).items()}
    n = {}
    # T rows: -i(f' + a f/r + coupling) = rhs  ->  f' + a f/r = i rhs - coupling
    n['rr'] = solve_first(R_(3, 2), I*rhs['rr'], data['rr'])
    n['vr'] = solve_first(R_(3, 2), I*rhs['vr'] - mu0*n['rr']/r**3, data['vr'])
    n['vv'] = solve_first(R_(3, 2), I*rhs['vv'] - 2*mu0*n['vr']/r**3, data['vv'])
    n['r'] = solve_first(R_(1, 2), I*rhs['r'], data['r'])
    n['v'] = solve_first(R_(1, 2), I*rhs['v'] - mu0*n['r']/r**3, data['v'])
    n['P'] = solve_first(R_(-1, 2), I*rhs['P'], data['P'])
    n['S'] = solve_first(R_(-1, 2), I*rhs['S'], data['S'])
    # residual check of the transport and of the data
    Tn = Top(n)
    for cc in comp:
        assert sp.simplify(Tn[cc] - rhs[cc]) == 0, ('transport', cc)
        assert sp.simplify(n[cc].subs(r, r0) - data[cc]) == 0, ('data', cc)
    return n, Qc, qc

def same(a, b):
    return sp.simplify(sp.expand(a - b)) == 0

w = R_(2, 3)*k*(k - 3)       # omega_k
w1 = R_(2, 3)*(3 - k)        # omega_(1,k)
c1 = {cc: sp.Integer(0) for cc in comp}; c1['S'] = A*sp.sqrt(r)
c2, Qc1, qc1 = step(c1)
c3, Qc2, qc2 = step(c2)
c4, Qc3, qc3 = step(c3)
print('recursion run (mu0 = m^2); every transport and every datum re-checked')

# ---- compare with the chapter at mu0 = 1
one = {m: 1}
beta2 = -1/(2*r0) + (r**-3 - r0**-3)/3
res = []
def chk(name, got, want):
    ok = same(got.subs(one), want.subs(one))
    res.append(ok); print(f'  {name:36s}', 'agree' if ok else 'DIFFER')
    if not ok:
        print('     got :', sp.factor(got.subs(one))); print('     want:', sp.factor(want))
print('c_(2,0) and step (5):')
chk('(Q c1)_S', Qc1['S'], A*((4*k - 13)*r**2 + 9)/(8*r**R_(7, 2)))
chk('(q c1)_t', qc1['t'], A*w1*r**R_(-3, 2))
chk('c2 f_r', c2['r'], I*A*w1*r**R_(-3, 2))
chk('c2 f_v', c2['v'], I*A*w1*r**R_(-1, 2)*beta2)
chk('c2 f_S', c2['S'], -I*A*(r - r0)*((4*k - 13)*r**2*r0**2 + 3*(r**2 + r*r0 + r0**2))/(8*r**R_(5, 2)*r0**3))
for cc in ('vv', 'vr', 'rr', 'P'):
    chk('c2 f_'+cc+' = 0', c2[cc], sp.Integer(0))
print('c_(3,0):')
chk('c3 f_rr', c3['rr'], -A*w*r**R_(-7, 2))
chk('c3 f_vr', c3['vr'], -A*w*r**R_(-5, 2)*beta2)
chk('c3 f_vv', c3['vv'], -A*w*r**R_(-3, 2)*beta2**2)
chk('c3 f_P', c3['P'], -A*w*(3*r**3*r0**2 + 2*r**3 - 3*r**2*r0**3 + r0**3)/(9*r**R_(7, 2)*r0**3))
chk('c3 trace F f_rr + 2 f_vr + 3 f_P/r^2', (F*c3['rr'] + 2*c3['vr'] + 3*c3['P']/r**2), sp.Integer(0))
chk('c3 f_r', c3['r'], -A*(k - 3)*(12*k*r**3*r0**2 - 12*k*r**2*r0**3 - 9*r**3*r0**2 + 29*r**3 + 3*r**2*r0**3
                                    - 17*r0**3)/(36*r**R_(9, 2)*r0**3))
chk('c3 f_r = i (q c2)_t', c3['r'], I*qc2['t'])
chk('(Q c2)_v', Qc2['v'], I*A*(k - 3)*(12*k*r**5*r0**2 + 8*k*r**5 - 8*k*r**2*r0**3 - 3*r**5*r0**2 - 2*r**5
                                       - 45*r**3*r0**2 - 30*r**3 + 98*r**2*r0**3 - 66*r0**3)/(72*r**R_(15, 2)*r0**3))
chk('c3 f_v', c3['v'], A*(k - 3)*(36*k*r**6*r0**4 + 24*k*r**6*r0**2 - 36*k*r**5*r0**5 - 24*k*r**5*r0**3
                                   - 24*k*r**3*r0**5 + 24*k*r**2*r0**6 - 27*r**6*r0**4 + 45*r**6*r0**2 - 22*r**6
                                   + 9*r**5*r0**5 + 6*r**5*r0**3 + 63*r**3*r0**5 - 28*r**3*r0**3 - 78*r**2*r0**6
                                   + 50*r0**6)/(216*r**R_(13, 2)*r0**6))
print('step (6):')
chk('(Q c3)_vv', Qc3['vv'], -A*w*(36*k*r**8*r0**4 + 48*k*r**8*r0**2 + 16*k*r**8 - 48*k*r**5*r0**5
     - 32*k*r**5*r0**3 + 16*k*r**2*r0**6 + 27*r**8*r0**4 + 36*r**8*r0**2 + 12*r**8 + 81*r**6*r0**4
     + 108*r**6*r0**2 + 36*r**6 - 612*r**5*r0**5 - 408*r**5*r0**3 + 1152*r**4*r0**6 + 468*r**3*r0**5
     + 312*r**3*r0**3 - 1908*r**2*r0**6 + 804*r0**6)/(288*r**R_(23, 2)*r0**6))
chk('(Q c3)_vr', Qc3['vr'], -A*w*(36*k*r**6*r0**4 + 24*k*r**6*r0**2 - 72*k*r**5*r0**5 - 48*k*r**5*r0**3
     - 24*k*r**3*r0**5 + 48*k*r**2*r0**6 + 27*r**6*r0**4 + 117*r**6*r0**2 + 2*r**6 - 54*r**5*r0**5
     - 36*r**5*r0**3 + 234*r**3*r0**5 + 86*r**3*r0**3 - 1044*r**2*r0**6 + 920*r0**6)/(144*r**R_(19, 2)*r0**6))
chk('(Q c3)_rr', Qc3['rr'], A*w*(24*k*r**3*r0**2 - 36*k*r**2*r0**3 + 42*r**3*r0**2 + 98*r**3 - 27*r**2*r0**3
     - 365*r0**3)/(24*r**R_(15, 2)*r0**3))
chk('(q c3)_r', qc3['r'], A*w*(12*k*r**3*r0**2 - 12*k*r**2*r0**3 + 21*r**3*r0**2 + 49*r**3 - 9*r**2*r0**3
     - 73*r0**3)/(24*r**R_(13, 2)*r0**3))
chk('Pol(d_r0 c3)_r = 0', sp.diff(c3['rr'], r0), sp.Integer(0))
F1 = 1 - 1/r**2
LL = lambda Z: Z['vv'] + F1*Z['vr'] + F1**2*Z['rr']/4
Iexpr = (-(108*k*r0**4 + 96*k*r0**2 + 16*k + 81*r0**4 + 270*r0**2 + 16)*r**8
         + (216*k*r0**5 + 96*k*r0**3 + 234*r0**5 + 366*r0**3)*r**7
         - (108*k*r0**6 - 72*k*r0**4 - 48*k*r0**2 + 81*r0**6 + 27*r0**4 - 126*r0**2 + 32)*r**6
         - (192*k*r0**5 + 64*k*r0**3 + 216*r0**5 + 424*r0**3)*r**5 + (120*k*r0**6 + 3*r0**6)*r**4
         + (24*k*r0**5 + 126*r0**5 + 154*r0**3)*r**3 - (28*k*r0**6 - 89*r0**6)*r**2 - 59*r0**6)
Qc3_1 = {cc: Qc3[cc].subs(one) for cc in comp}
chk('r^(3/2)(Q c3)(L,L) = A w I/(288 r^10 r0^6)', r**R_(3, 2)*LL(Qc3_1), A*w*Iexpr/(288*r**10*r0**6))
Jexpr = ((34020*k*r0**4 + 30240*k*r0**2 + 5040*k + 25515*r0**4 + 85050*r0**2 + 5040)*r**8
         - (34020*k*r0**5 + 15120*k*r0**3 + 36855*r0**5 + 57645*r0**3)*r**7
         + (11340*k*r0**6 - 7560*k*r0**4 - 5040*k*r0**2 + 8505*r0**6 + 2835*r0**4 - 13230*r0**2 + 3360)*r**6
         + (15120*k*r0**5 + 5040*k*r0**3 + 17010*r0**5 + 33390*r0**3)*r**5 - (7560*k*r0**6 + 189*r0**6)*r**4
         - (1260*k*r0**5 + 6615*r0**5 + 8085*r0**3)*r**3 + (1260*k*r0**6 - 4005*r0**6)*r**2 + 2065*r0**6)
G = Jexpr/(90720*r**9*r0**6)
chk("I has no r^9 term", sp.Poly(Iexpr, r).coeff_monomial(r**9), sp.Integer(0))
chk("G' = I/(288 r^10 r0^6)", sp.diff(G, r), Iexpr/(288*r**10*r0**6))
chk('G(r0)', G.subs(r, r0), (11340*k*r0**6 + 15120*k*r0**4 + 5040*k*r0**2 - 2835*r0**6 + 47061*r0**4
     + 14580*r0**2 - 2660)/(90720*r0**9))
chk('G(1)', G.subs(r, 1), (2520*k*r0**6 - 10080*k*r0**5 + 13230*k*r0**4 - 5040*k*r0**3 + 12600*k*r0**2
     + 2520*k + 3188*r0**6 - 13230*r0**5 + 14175*r0**4 - 16170*r0**3 + 35910*r0**2 + 4200)/(45360*r0**6))
t4 = I*A*w*(G.subs(r, r0) - G.subs(r, 1))
chk('t4', t4, -I*A*w*(r0 - 1)*(5040*k*r0**8 - 15120*k*r0**7 + 11340*k*r0**6 - 10080*k*r0**5 + 15120*k*r0**4
     + 5040*k*r0**2 + 6376*r0**8 - 20084*r0**7 + 8266*r0**6 - 21239*r0**5 + 50581*r0**4 + 3520*r0**3
     + 11920*r0**2 - 2660*r0 - 2660)/(90720*r0**9))
# t1, t2, t3 from the computed c3
DXH3r = (Pol({cc: sp.diff(c3[cc], r0) for cc in comp})['r'] + qc3['r']).subs(one)
t1 = I*r0**R_(-5, 2)*DXH3r.subs(r, r0)/4
d3 = {cc: sp.diff(c3[cc], r0).subs(one) for cc in comp}
t2 = -I*r0**R_(3, 2)*LL(d3).subs(r, r0)
t3 = I*d3['vv'].subs(r, 1)
chk('t1', t1, I*A*w*(r0**2 - 2)/(8*r0**9))
chk('t2', t2, -I*A*w*(r0**2 + 2)/(2*r0**7))
chk('t3', t3, -I*A*w*(r0**2 + 2)*(2*r0**3 - 3*r0**2 - 2)/(6*r0**7))
# t4 directly from the computed Q c3
t4c = I*integ((s**R_(3, 2)*LL(Qc3_1)).subs(r, s), 1, r0)
chk('t4 from the computed Q c3', t4c, t4)
alpha4 = lambda x: -I*(6376*x**9 - 26460*x**8 + 58590*x**7 - 74865*x**6 + 132300*x**5 - 122661*x**4 + 8400*x**3
                       + 4320*x**2 + 25340)/(90720*x**9)
beta4 = lambda x: I*(x - 1)*(2*x**3 - 3*x**2 - 2)**2/(72*x**7)
chk('t1+t2+t3+t4 = A w (alpha4 - k beta4)', t1 + t2 + t3 + t4, A*w*(alpha4(r0) - k*beta4(r0)))
chk('1260 identity', 5040*r0**8 - 15120*r0**7 + 11340*r0**6 - 10080*r0**5 + 15120*r0**4 + 5040*r0**2,
    1260*r0**2*(2*r0**3 - 3*r0**2 - 2)**2)
# the null-component identity of step (4) at mu0 general, and the final claim with mu0 = m^2
rho = r0/m
final = c4['vv'].subs(r, m)
ok = same(final, A*mu0**R_(-9, 4)*w*(alpha4(rho) - k*beta4(rho)))
res.append(ok)
print(f'  {"c4_vv(sqrt mu0) = A mu0^(-9/4) w (a4 - k b4), mu0 = m^2":36s}', 'agree' if ok else 'DIFFER')
if not ok:
    print(sp.factor(sp.simplify(final/(A*w*m**R_(-9, 2)))))

# ---- step (7), exact rationals
x = sp.symbols('x')
nn = (6376*x**9 - 26460*x**8 + 58590*x**7 - 74865*x**6 + 132300*x**5 - 122661*x**4 + 8400*x**3 + 4320*x**2 + 25340)
pp = 2*x**3 - 3*x**2 - 2
ident = sp.expand(-nn - 216*x**9*(366*x**2 - 153*x - 934) - pp*(-39528*x**8 - 42768*x**7 + 33532*x**6 + 24000*x**5
                  - 36063*x**4 + 16870*x**3 - 16845*x**2 + 12670))
print('step (7):')
print('  identity -n - 216 x^9 (366x^2-153x-934) = p * (...):', ident == 0)
a, b = R_(180644, 100000), R_(180645, 100000)
pa, pb = pp.subs(x, a), pp.subs(x, b)
print('  p(1.80644) =', float(pa), ' < -3e-5:', pa < R_(-3, 100000))
print('  p(1.80645) =', float(pb), ' > 5e-5:', pb > R_(5, 100000))
qa, qb = (366*x**2 - 153*x - 934).subs(x, a), (366*x**2 - 153*x - 934).subs(x, b)
print('  q(1.80644) =', float(qa), ' > -16.04480:', qa > R_(-1604480, 100000))
print('  q(1.80645) =', float(qb), ' < -16.03310:', qb < R_(-1603310, 100000))
print('  -16.04480/420 > -0.038203:', R_(-1604480, 100000)/420 > R_(-38203, 1000000),
      '  -16.03310/420 < -0.038174:', R_(-1603310, 100000)/420 < R_(-38174, 1000000))
print('  -16.03310/420 =', float(R_(-1603310, 100000)/420))
root = sp.nsolve(pp, x, 1.8, prec=40)
print('  rho* =', root, '  (366 rho*^2 - 153 rho* - 934)/420 =', sp.N((366*root**2 - 153*root - 934)/420, 20))
print('  alpha4(rho*)*420/i/216*90720/(...)  check:', sp.N(alpha4(root)/I - (366*root**2 - 153*root - 934)/420, 20))
print('\nALL AGREE' if all(res) else '\nSOME DIFFER')
