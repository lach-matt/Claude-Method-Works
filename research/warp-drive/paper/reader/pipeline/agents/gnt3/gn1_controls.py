"""GN1 controls with exact random rational jets (fast).  Imports the machinery of gn1_jets.py."""
import random, sympy as sp
import gn1_jets as J
from gn1_jets import u, v, th, X

random.seed(11)
def rr(lo=-9, hi=9, den=7):
    return sp.Rational(random.randint(lo, hi), random.randint(3, den))

def numlin(c0):
    return c0 + rr()*u/5 + rr()*v/5 + rr()*th/5

def run(trial):
    W = numlin(sp.Rational(1, 2) + abs(rr())/10); G = numlin(25 + abs(rr())); B = numlin(rr()/10)
    C = numlin(20 + abs(rr())); E = numlin(3 + abs(rr()))
    f1v = -sp.Rational(random.randint(5, 15), 10)
    sub = {J.f1: f1v, J.f2: rr()/3, J.f3: rr()/3}
    old_F = J.F
    J.F = old_F.subs(sub)
    g = J.metric(W, G, B, C, E)
    base = J.leaf_identity(g)
    def chk(res, label):
        sg = -1  # sign(f1) < 0
        d_out = sp.N(res['Hgeom'] - res['out']['HL'], 30)
        d_in = sp.N(res['Hgeom'] - sg*res['in']['HL'], 30)
        print(f'  [{label}]  H_geom - H_L[out] = {sp.N(d_out, 4)},  H_geom + H_L[in] = {sp.N(d_in, 4)}')
    print(f'trial {trial}')
    chk(base, 'formal')
    Gp = sp.Matrix(5, 5, lambda i, j: rr() if i <= j else 0); Gp = Gp + Gp.T
    keepTheta = {'out': base['box']['out'], 'in': base['box']['in']}
    chk(J.leaf_identity(g + u**2*Gp, keepTheta), 'g + u^2 G, Theta formal  (expect 0)')
    Gq = sp.zeros(5, 5); Gq[2, 2] = rr(); Gq[4, 4] = rr(); Gq[0, 1] = Gq[1, 0] = rr()
    chk(J.leaf_identity(g + u*Gq, keepTheta), 'g + u G, Theta formal  (expect nonzero)')
    r4 = J.leaf_identity(g + u*Gq)
    chk(J.leaf_identity(g + u*Gq, {'out': r4['out']['thetaS'], 'in': r4['in']['thetaS']}),
        'g + u G, Theta := theta_S[p; g+uG]  (iff criterion: expect 0)')
    # Theta off by a constant at S (0-jet of Theta not formal): expect nonzero
    chk(J.leaf_identity(g, {'out': base['box']['out'] + sp.Rational(1, 100), 'in': base['box']['in'] + sp.Rational(1, 100)}),
        'Theta + 0.01  (expect nonzero)')
    # Non-adapted slicing: T = v - F - u0... T restricted to C_out depends on th: T = v - F - s*th^2
    # then S_tau = Sigma cap C_out is not a double-null sphere; dv^Sigma is not conormal to S_tau.
    J.F = old_F

for t in range(3):
    run(t)

# non-adapted slicing: T = v - eps*th^2 - F;  on u=0 the slice meets C_out in {v = tau + eps th^2},
# which is a level set of u (in Sigma) but not of v: p_in = dv restricted to T S_tau is eps*2 th dth != 0.
print('non-adapted slicing: dv restricted to T(Sigma cap C_out) = d(eps th^2) = 2 eps th dth != 0 off the axis,')
print('  so dv^Sigma is not conormal to the face section and the in-family leaf through its axis point is a')
print('  different surface (it is {v = const} cap Sigma, which crosses {u = 0} cap Sigma).')
