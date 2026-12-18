"""Check of Steps 2-3 of the strong-trapping proposition (Ch 29): the null frame e_2 and the grading table.

Covectors in the frame (e0, v1, v2, v3, e2); the inverse metric has Gram matrix Gi with Gi(e0,e2) = -1, Gi(vi,vi) = 1.
Symmetric 2-tensors are symmetric 5x5 coefficient matrices h with h = sum_ab h[a,b] e_a (x) e_b;
a (x)_s b := (a(x)b + b(x)a)/2, so e_a e_b has entries 1/2 at (a,b),(b,a) for a != b and 1 at (a,a).
Run: python3 grading.py   (sympy)
"""
import sympy as sp

# --- Step 2: e_2 := a tau + a' e_0 is null and pairs to -1 with e_0 (generic Lorentzian data, g^-1(e0,e0) = 0)
A, B = sp.symbols('A B', nonzero=True)          # A = g^-1(tau,tau), B = g^-1(tau,e0)
a = -1/B
ap = -a*A/(2*B)
pair_e0_e2 = a*B                                   # g^-1(e0, a tau + a' e0) = a B + a' * 0
pair_e2_e2 = a**2*A + 2*a*ap*B                     # g^-1(e2,e2), g^-1(e0,e0)=0
assert sp.simplify(pair_e0_e2 + 1) == 0
assert sp.simplify(pair_e2_e2) == 0
print("Step 2: g^-1(e0,e2) = -1 and g^-1(e2,e2) = 0  OK")

# --- Step 3
n = 5
E0, V1, V2, V3, E2 = range(5)
wt = [0, 1, 1, 1, 2]
Gi = sp.zeros(n)
Gi[E0, E2] = Gi[E2, E0] = -1
for i in (V1, V2, V3):
    Gi[i, i] = 1
g = Gi.inv()                                       # metric coefficients in the dual frame
assert g == Gi                                     # Gram matrix is its own inverse

def vec(i):
    v = sp.zeros(n, 1); v[i] = 1; return v

def sym(u, w):                                     # u (x)_s w for covectors u, w (column vectors)
    return (u*w.T + w*u.T)/2

def mono(i, j):
    return sym(vec(i), vec(j))

T = mono(V1, V1) + mono(V2, V2) + mono(V3, V3)
assert g == -2*mono(E0, E2) + T                    # g = -2 e0e2 + T
print("g = -2 e0e2 + T  OK")

def iota_E2(h):                                    # iota_{E2} h = h(E2, .) = sum_b h[2,b] e_b
    return h[E2, :].T

def tr(h):                                         # g^-1 trace
    return sum(Gi[i, j]*h[i, j] for i in range(n) for j in range(n))

def pair(u, w):                                    # <u, w> := g^-1(u, w)
    return (u.T*Gi*w)[0, 0]

assert iota_E2(g) == -vec(E0)                      # iota_{E2} g = -e0
eC = sp.symbols('e_C')

def J(h):
    return -iota_E2(h) - sp.Rational(1, 2)*tr(h)*vec(E0)

def Phi(h):
    Jh = J(h)
    return 2*sym(vec(E2), Jh) - sp.Rational(2, 3)*(1 - eC)*g*pair(vec(E2), Jh)

def EC(c, om):                                     # E^C_(c) omega / gamma_C with c_C = c
    return 2*sym(c, om) - sp.Rational(2, 3)*(1 - eC)*g*pair(c, om)

# monomial table as printed
z = sp.zeros(n)
checks = {
    'e0^2': (mono(E0, E0), z),
    'e0 v1': (mono(E0, V1), z),
    'e0e2': (mono(E0, E2), z),
    'v1v2': (mono(V1, V2), z),
    'v1^2': (mono(V1, V1), -sp.Rational(1, 3)*(1 + 2*eC)*mono(E0, E2) - sp.Rational(1, 3)*(1 - eC)*T),
    'e2 v1': (mono(E2, V1), -mono(E2, V1)),
    'e2^2': (mono(E2, E2), -2*mono(E2, E2)),
    'T': (T, -(1 + 2*eC)*mono(E0, E2) - (1 - eC)*T),
    'v1^2-v2^2': (mono(V1, V1) - mono(V2, V2), z),
}
for k, (h, expect) in checks.items():
    d = (Phi(h) - expect).applyfunc(sp.simplify)
    assert d == z, (k, d)
print("Phi table (e0^2, e0v, e0e2, v_iv_j, v_i^2, e2v, e2^2, T, v_i^2-v_j^2)  OK")
assert J(mono(E0, E2)) == sp.zeros(n, 1)
assert J(mono(V1, V1)) == -sp.Rational(1, 2)*vec(E0)
assert J(mono(E2, V1)) == -sp.Rational(1, 2)*vec(V1)
assert J(mono(E2, E2)) == -vec(E2)
print("J(e0e2)=0, J(v^2)=-e0/2, J(e2 v)=-v/2, J(e2^2)=-e2  OK")

# weight claims: J lowers wt by 2; E^C_(e_mu) o J changes wt by wt(e_mu) - 2
def weights_of_tensor(h):
    return {wt[i] + wt[j] for i in range(n) for j in range(n) if sp.simplify(h[i, j]) != 0}

def weights_of_cov(u):
    return {wt[i] for i in range(n) if sp.simplify(u[i]) != 0}

pairs = [(i, j) for i in range(n) for j in range(i, n)]
for (i, j) in pairs:
    h = mono(i, j); w = wt[i] + wt[j]
    Jh = J(h)
    assert weights_of_cov(Jh) <= {w - 2}, (i, j)
    for mu in range(n):
        out = EC(vec(mu), Jh)
        assert weights_of_tensor(out) <= {w - 2 + wt[mu]}, (i, j, mu)
print("J lowers wt by 2; E^C_(e_mu) o J shifts wt by wt(e_mu) - 2  OK")

# D_= scalars on the pieces RT, e2 (x) V, e2^2 (coefficient of the piece itself in Phi), times 2 gamma_C c_2
gC, c2 = sp.symbols('gamma_C c_2')
sc_T = sp.simplify((Phi(T)[V1, V1]))               # coefficient of T is the v1v1 entry of the T-part
assert sp.simplify(sc_T - (-(1 - eC))) == 0
print("scalars: RT ->", sp.simplify(2*gC*c2*sc_T), "; e2V ->", -2*gC*c2, "; e2^2 ->", -4*gC*c2)

# Omega T = 0 for skew Omega acting as a derivation on V
w = sp.symbols('w12 w13 w23')
Om = sp.zeros(n)
Om[V1, V2], Om[V2, V1] = -w[0], w[0]
Om[V1, V3], Om[V3, V1] = -w[1], w[1]
Om[V2, V3], Om[V3, V2] = -w[2], w[2]
def der(M, h):                                     # derivation action on symmetric 2-tensors (coefficient matrices)
    return M*h + h*M.T
assert der(Om, T).applyfunc(sp.simplify) == z
print("Omega T = 0 for skew Omega  OK")
# W values of the seven pieces: W = 2 wt + s
print("W: e0^2 0, e0V 2, e0e2 4, RT 5, S2_0V 5, e2V 6, e2^2 8 =",
      [2*0, 2*1, 2*2, 2*2 + 1, 2*2 + 1, 2*3, 2*4])
print("ALL OK")
