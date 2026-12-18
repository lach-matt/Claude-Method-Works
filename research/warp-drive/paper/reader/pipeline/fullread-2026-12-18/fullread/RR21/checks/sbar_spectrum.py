# Check of the 15x15 endomorphism S-bar of the Minkowski model (eq. iii-f-2-2) and its spectrum (eq. iii-f-3-1).
# Frame (dt_*, dx1..dx4) at the point x = (1,0,0,0), so rho = 1, d|x| = dx1, dtbar = dt_* + dx1.
import sympy as sp
from itertools import combinations_with_replacement

gC, vC, eC, gU, eU, nu = sp.symbols('gamma_C v_C e_C gamma_U e_U nu')
n = 5
g = sp.zeros(n); g[0,0] = -1; g[0,1] = g[1,0] = -1; g[1,1] = 0
for i in (2,3,4): g[i,i] = 1
gi = g.inv()
dts = sp.Matrix([1,0,0,0,0]); dr = sp.Matrix([0,1,0,0,0]); dtbar = dts + dr
X = gi*dts               # vector X = g^{-1} dt_*
Y = gi*dtbar             # vector Y = g^{-1} dtbar
cC = dtbar - vC*dr       # cbar_C / rho
cU = dtbar               # cbar_Upsilon / rho

def sym(a, b): return (a*b.T + b*a.T)/2
def tr(h): return (gi*h).trace()
def iota(V, h): return h*V            # (iota_V h)_mu = h_{mu nu} V^nu
def Gbar(h): return h - sp.Rational(1,2)*g*tr(h)
def ip(a, b): return (a.T*gi*b)[0,0]  # g^{-1}(a, b)
def EC(w): return gC*(2*sym(cC, w) - sp.Rational(2,3)*(1-eC)*g*ip(cC, w))
def EUG(h): return -gU*(2*iota(gi*cU, h) - eU*cU*tr(h))   # Ebar^Upsilon Gbar h, as stated in the proof of lem. iii-f-3-1

# check of the identity Gbar Ebar^C w = gamma_C(2 c (x)_s w - e_C g <c, w>)
w = sp.Matrix(sp.symbols('w0:5'))
assert sp.simplify(Gbar(EC(w)) - gC*(2*sym(cC, w) - eC*g*ip(cC, w))) == sp.zeros(5)

def Sbar(h): return -EC(iota(X, Gbar(h))) + sym(dts, EUG(h))
basis = []
for (i, j) in combinations_with_replacement(range(n), 2):
    E = sp.zeros(n); E[i,j] = 1; E[j,i] = 1; basis.append(((i, j), E))
def coords(h): return [h[i,j] for (i,j),_ in basis]
M = sp.Matrix([coords(Sbar(E)) for _, E in basis]).T
cp = sp.factor(M.charpoly(nu).as_expr())
print('det(nu - Sbar) =', cp)
expected = nu**5*(nu - 2*gC*(1-vC))*(nu - gC*(1-eC)*(1-vC))*(nu - gC*(1-vC))**3 \
         *(nu - 2*gU)*(nu - gU*(1-eU))*(nu - gU)**3
assert sp.expand(cp - expected) == 0
print('spectrum of eq. iii-f-3-1 confirmed')
