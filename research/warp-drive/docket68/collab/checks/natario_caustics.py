"""Independent check of the collaboration's Natario screen tidal projection, Jacobi sign and caustics (PR #6).

Metric of `natario_null_geodesics.py`: ds^2 = -dt^2 + sum (dx^i - X^i dt)^2, stationary, with the Gaussian profile
f = exp(-r^2/R^2) and X = v f (-2 + 2(y^2+z^2)/R^2, -2xy/R^2, -2xz/R^2), i.e. their X_x = -2vf - v(y^2+z^2)f'/r and
X_{y,z} = v x{y,z} f'/r. Christoffel symbols and their first derivatives are exact (sympy, lambdified); the Riemann
tensor is assembled from them, MTW convention R^a_bcd = d_c G^a_db - d_d G^a_cb + G^a_ce G^e_db - G^a_de G^e_cb.

Two routes to the screen Jacobi map J_ab = g(e_a, xi_b), both with scipy DOP853 at rtol 1e-12:
  C  curvature: D^2 xi/dl^2 = -R^a_bcd k^b xi^c k^d  (MTW geodesic deviation);
  V  variational: the coordinate linearisation of the geodesic equation, d^2 dx/dl^2 = -dG(dx) k k - 2 G k d(dx)/dl,
     which uses no curvature and no sign convention at all.
Initial data are the collaboration's plane-wave congruence: xi_b = (0, e_b), dk_b = (0, (grad X) e_b).
python3 natario_caustics.py [COLLAB_DIR]   (with COLLAB_DIR, their Christoffels, FD Riemann and screen tidal matrix
are compared at points of the ray; exits 1 if the two routes disagree on the caustics or any comparison fails)"""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

V_S, RAD = 0.2, 5.0
START, DIRECTION, LAMBDA_END = (0.0, -5.0, 0.8, 0.6), (1.0, 0.0, 0.0), 16.0

x, y, z = sp.symbols("x y z", real=True)
v, R = sp.Rational(1, 5), sp.Integer(5)
f = sp.exp(-(x**2 + y**2 + z**2)/R**2)
X = [v*f*(-2 + 2*(y**2 + z**2)/R**2), -2*v*f*x*y/R**2, -2*v*f*x*z/R**2]
div = sp.simplify(sum(sp.diff(X[i], c) for i, c in enumerate((x, y, z))))
coords = [sp.Symbol("t"), x, y, z]
g = sp.zeros(4, 4)
g[0, 0] = -1 + sum(q**2 for q in X)
for i in range(3):
    g[0, i+1] = g[i+1, 0] = -X[i]
    g[i+1, i+1] = 1
gi = sp.zeros(4, 4)
gi[0, 0] = -1
for i in range(3):
    gi[0, i+1] = gi[i+1, 0] = -X[i]
    for j in range(3):
        gi[i+1, j+1] = (1 if i == j else 0) - X[i]*X[j]
assert sp.simplify(g*gi - sp.eye(4)) == sp.zeros(4, 4)
dg = [[[sp.diff(g[b, c], coords[a]) for c in range(4)] for b in range(4)] for a in range(4)]
Gam = [[[sp.expand(sum(gi[a, d]*(dg[b][d][c] + dg[c][d][b] - dg[d][b][c]) for d in range(4))/2)
         for c in range(4)] for b in range(4)] for a in range(4)]
dGam = [[[[sp.diff(Gam[a][b][c], coords[e]) for c in range(4)] for b in range(4)] for a in range(4)] for e in range(4)]
G_fn = sp.lambdify((x, y, z), Gam, "numpy")
dG_fn = sp.lambdify((x, y, z), dGam, "numpy")
g_fn = sp.lambdify((x, y, z), g.tolist(), "numpy")
gradX_fn = sp.lambdify((x, y, z), [[sp.diff(X[i], c) for c in (x, y, z)] for i in range(3)], "numpy")
X_fn = sp.lambdify((x, y, z), X, "numpy")


def G(p):
    return np.array(G_fn(*p[1:4]), dtype=float)


def dG(p):
    return np.array(dG_fn(*p[1:4]), dtype=float)                   # dG[e][a][b][c] = d_e Gamma^a_bc


def riemann(p):
    gam, dgam = G(p), dG(p)
    # R^a_bcd = d_c G^a_db - d_d G^a_cb + G^a_ce G^e_db - G^a_de G^e_cb
    term1 = np.einsum("cadb->abcd", dgam)
    term2 = np.einsum("dacb->abcd", dgam)
    quad = np.einsum("ace,edb->abcd", gam, gam) - np.einsum("ade,ecb->abcd", gam, gam)
    return term1 - term2 + quad


def rhs(_, s):
    p, k = s[0:4], s[4:8]
    e = [s[8:12], s[12:16]]
    xi = [s[16:20], s[24:28]]
    vv = [s[20:24], s[28:32]]
    dx = [s[32:36], s[40:44]]
    dk = [s[36:40], s[44:48]]
    gam, dgam, riem = G(p), dG(p), riemann(p)
    out = [k, -np.einsum("abc,b,c->a", gam, k, k)]
    out += [-np.einsum("abc,b,c->a", gam, k, ei) for ei in e]
    for i in range(2):                                              # route C: D xi = V, D V = -R(.,k,xi,k)
        out += [vv[i] - np.einsum("abc,b,c->a", gam, k, xi[i]),
                -np.einsum("abcd,b,c,d->a", riem, k, xi[i], k) - np.einsum("abc,b,c->a", gam, k, vv[i])]
    for i in range(2):                                              # route V: coordinate linearisation
        out += [dk[i], -np.einsum("eabc,e,b,c->a", dgam, dx[i], k, k) - 2*np.einsum("abc,b,c->a", gam, k, dk[i])]
    return np.concatenate(out)


p0 = np.array(START)
d = np.array(DIRECTION)
k0 = np.concatenate([[1.0], np.array(X_fn(*p0[1:4])) + d])
ref = min(np.eye(3), key=lambda a: abs(a @ d))
e1s = np.cross(d, ref); e1s /= np.linalg.norm(e1s)
e2s = np.cross(d, e1s); e2s /= np.linalg.norm(e2s)
state = [p0, k0, np.concatenate([[0.0], e1s]), np.concatenate([[0.0], e2s])]
gx = np.array(gradX_fn(*p0[1:4]))
xis, dks = [], []
for es in (e1s, e2s):
    xi0 = np.concatenate([[0.0], es])
    dk0 = np.concatenate([[0.0], gx @ es])
    xis.append(xi0); dks.append(dk0)
for xi0, dk0 in zip(xis, dks):
    state += [xi0, dk0 + np.einsum("abc,b,c->a", G(p0), xi0, k0)]   # V = dk + Gamma(xi, k)
for xi0, dk0 in zip(xis, dks):
    state += [xi0, dk0]
sol = solve_ivp(rhs, (0.0, LAMBDA_END), np.concatenate(state), method="DOP853", rtol=1e-12, atol=1e-14,
                dense_output=True)
assert sol.success, sol.message


def screen_J(lam, route):
    s = sol.sol(lam)
    gm = np.array(g_fn(*s[1:4]))
    e = [s[8:12], s[12:16]]
    cols = (s[16:20], s[24:28]) if route == "C" else (s[32:36], s[40:44])
    return np.array([[e[a] @ gm @ cols[b] for b in range(2)] for a in range(2)])


def scaled_det(lam, route):
    J = screen_J(lam, route)
    m = np.abs(J).max()
    return np.linalg.det(J/m)


ok = True
print(f"div X = {div}   (Natario's divergence-free shift)")
grid = np.linspace(0.0, LAMBDA_END, 3201)
roots = {}
for route in ("C", "V"):
    vals = [scaled_det(l, route) for l in grid]
    roots[route] = [brentq(scaled_det, grid[i], grid[i+1], args=(route,), xtol=1e-13)
                    for i in range(len(grid) - 1) if vals[i]*vals[i+1] < 0]
    print(f"route {route}: det J sign changes at lambda = {[round(r, 10) for r in roots[route]]}")
same = len(roots["C"]) == len(roots["V"]) and all(abs(a - b) < 1e-7 for a, b in zip(roots["C"], roots["V"]))
print("routes C and V agree on the caustics:", same); ok &= same
jdiff = max(np.abs(screen_J(l, "C") - screen_J(l, "V")).max() for l in grid[::40])
print(f"max |J_C - J_V| on 81 samples: {jdiff:.2e}")
for r in roots["C"]:
    J = screen_J(r, "C")
    sv = np.linalg.svd(J, compute_uv=False)
    print(f"  at lambda {r:.8f}: singular values {sv[0]:.4e}, {sv[1]:.4e} (kernel dimension 1: {sv[1]/sv[0] < 1e-7})")
    # near-contacts: local minima of the smaller singular value that do not change det sign
smin = [np.linalg.svd(screen_J(l, "C"), compute_uv=False) for l in grid]
ratio = [s[1]/s[0] for s in smin]
touch = [grid[i] for i in range(1, len(grid)-1) if ratio[i] < ratio[i-1] and ratio[i] < ratio[i+1] and ratio[i] < 1e-2
         and not any(abs(grid[i] - r) < 0.02 for r in roots["C"])]
print("non-sign-changing near-contacts (sigma_min/sigma_max < 1e-2, away from roots):", touch or "none")
# null and screen checks along the ray
worst_null = max(abs(sol.sol(l)[4:8] @ np.array(g_fn(*sol.sol(l)[1:4])) @ sol.sol(l)[4:8]) for l in grid[::40])
print(f"max |g(k,k)| along the ray: {worst_null:.1e};  final position {np.round(sol.sol(LAMBDA_END)[0:4], 8)}")

if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
    from computational.natario_null_geodesics import christoffel_symbols
    from computational.natario_curvature import riemann_tensor
    from computational.natario_symplectic_transfer import screen_tidal_matrix
    worst_g = worst_r2 = worst_r4 = worst_h = worst_tr = 0.0
    for lam in np.linspace(0.0, LAMBDA_END, 9):
        s = sol.sol(lam)
        p, k = s[0:4], s[4:8]
        e = (s[8:12], s[12:16])
        worst_g = max(worst_g, np.abs(np.array(christoffel_symbols(tuple(p), V_S, RAD)) - G(p)).max())
        Rx = riemann(p)
        scale = max(np.abs(Rx).max(), V_S**2/RAD**2)
        worst_r2 = max(worst_r2, np.abs(np.array(riemann_tensor(tuple(p), V_S, RAD, 1e-3, 2)) - Rx).max()/scale)
        worst_r4 = max(worst_r4, np.abs(np.array(riemann_tensor(tuple(p), V_S, RAD, 1e-3, 4)) - Rx).max()/scale)
        gm = np.array(g_fn(*p[1:4]))
        Rlow = np.einsum("am,mbcd->abcd", gm, Rx)
        H = np.array([[np.einsum("a,abcd,b,c,d->", e[i], Rlow, k, k, e[j]) for j in range(2)] for i in range(2)])
        theirs = np.array(screen_tidal_matrix({"position": tuple(p), "tangent": tuple(k),
                                               "screen_vectors": (tuple(e[0]), tuple(e[1]))},
                                              V_S, RAD, 1e-3, 2)["matrix"])
        worst_h = max(worst_h, np.abs(theirs - H).max()/max(np.abs(H).max(), V_S**2/RAD**2))
        ric = np.einsum("abad->bd", Rx)
        worst_tr = max(worst_tr, abs(np.trace(H) + k @ ric @ k)/max(abs(k @ ric @ k), V_S**2/RAD**2))
    print(f"their Christoffels vs exact: max abs diff {worst_g:.1e}")
    print(f"their FD Riemann (h = 1e-3) vs exact, relative to max(|R|, v^2/R^2): order 2 {worst_r2:.1e}, "
          f"order 4 {worst_r4:.1e}")
    print(f"their screen tidal matrix vs exact H = R(e_a,k,k,e_b): relative {worst_h:.1e}")
    print(f"tr H + R_ab k^a k^b (exact; must vanish, so tr H = -R_kk): relative {worst_tr:.1e}")
    ok &= worst_g < 1e-12 and worst_r4 < 1e-6 and worst_h < 1e-4 and worst_tr < 1e-10
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
