# Common machinery: the linearised Ricci tensor on five-dimensional Tangherlini, static chart (t, r, chi, th, ph),
# g = -f dt^2 + dr^2/f + r^2 (dchi^2 + sin^2 chi (dth^2 + sin^2 th dph^2)),  f = 1 - m0/r^2.
import sympy as sp

t, r, chi, th, ph = sp.symbols('t r chi theta phi')
m0 = sp.symbols('m_0', positive=True)
sigma = sp.symbols('sigma')
x = [t, r, chi, th, ph]
f = 1 - m0/r**2
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(chi)**2, r**2*sp.sin(chi)**2*sp.sin(th)**2)
gi = sp.simplify(g.inv())
N = 5
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
                         for d in range(N))/2) for c in range(N)] for b in range(N)] for a in range(N)]

def dGamma(h):
    """delta Gamma^a_bc = 1/2 g^{ad}(d_b h_dc + d_c h_db - d_d h_bc) - g^{ad} h_de Gamma^e_bc."""
    out = [[[0]*N for _ in range(N)] for _ in range(N)]
    for a in range(N):
        for b in range(N):
            for c in range(b, N):
                v = sum(gi[a, d]*(sp.diff(h[d, c], x[b]) + sp.diff(h[d, b], x[c]) - sp.diff(h[b, c], x[d]))
                        for d in range(N))/2
                v -= sum(gi[a, d]*h[d, e]*Gam[e][b][c] for d in range(N) for e in range(N))
                out[a][b][c] = out[a][c][b] = v
    return out

def dRic(h, comps):
    """linearisation of Ric_bc = d_a G^a_bc - d_c G^a_ab + G^a_ad G^d_bc - G^a_cd G^d_ab."""
    dG = dGamma(h)
    res = {}
    for (b, c) in comps:
        v = sum(sp.diff(dG[a][b][c], x[a]) for a in range(N)) - sum(sp.diff(dG[a][a][b], x[c]) for a in range(N))
        v += sum(Gam[a][a][d]*dG[d][b][c] + dG[a][a][d]*Gam[d][b][c] for a in range(N) for d in range(N))
        v -= sum(Gam[a][c][d]*dG[d][a][b] + dG[a][c][d]*Gam[d][a][b] for a in range(N) for d in range(N))
        res[(b, c)] = v
    return res

def sym2(n, entries):
    h = sp.zeros(n)
    for (i, j), v in entries.items():
        h[i, j] = v; h[j, i] = v
    return h
