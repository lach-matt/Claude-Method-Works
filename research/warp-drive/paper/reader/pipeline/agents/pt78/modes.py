"""Check the mode operator of the Minkowski model of the gauge potential operator.

ḡ = -dt^2 + dx^2 on R^{1+4}, c̄ = r^{-1} dt, Ē h = -γ(2 ι_{ḡ^{-1}c̄} h - (2/3)(1-e) c̄ tr h),
Ḡ h = h - ½ ḡ tr h, δ̄ h = -∇^μ h_{μν}, δ̄* ω = sym ∂ω, □̄^Υ = 2(δ̄ + Ē) Ḡ δ̄*.
For ω = e^{-iσt}(φ dt + Σ ω_i dx^i) compare with
  time:   (Δ-σ²)φ - 2iσγ(2-e)φ/r + (2γe/r) div ω
  space:  (Δ-σ²)ω_i - 2iσγ ω_i/r + (2γ/r) ∂_i φ
with Δ = -Σ ∂_i².
"""
import sympy as sp

t = sp.symbols('t', real=True)
xs = sp.symbols('x1:5', real=True)
X = (t,) + xs
gam, e, sig = sp.symbols('gamma e sigma')
r = sp.sqrt(sum(x**2 for x in xs))
eta = sp.diag(-1, 1, 1, 1, 1)
etainv = eta

phi = sp.Function('phi')(*xs)
om = [sp.Function('w%d' % i)(*xs) for i in range(1, 5)]
E = sp.exp(-sp.I*sig*t)
w = [E*phi] + [E*o for o in om]  # covector components


def dsym(w):
    return sp.Matrix(5, 5, lambda a, b: sp.Rational(1, 2)*(sp.diff(w[b], X[a]) + sp.diff(w[a], X[b])))


def tr(h):
    return sum(etainv[a, a]*h[a, a] for a in range(5))


def G(h):
    return h - sp.Rational(1, 2)*eta*tr(h)


def div(h):  # δ̄ h = -∂^μ h_{μν}
    return [-sum(etainv[m, m]*sp.diff(h[m, n], X[m]) for m in range(5)) for n in range(5)]


cbar = [1/r, 0, 0, 0, 0]
cbar_up = [etainv[a, a]*cbar[a] for a in range(5)]


def Ebar(h):
    trh = tr(h)
    return [-gam*(2*sum(cbar_up[m]*h[m, n] for m in range(5)) - sp.Rational(2, 3)*(1 - e)*cbar[n]*trh)
            for n in range(5)]


h = dsym(w)
Gh = G(h)
op = [2*(a + b) for a, b in zip(div(Gh), Ebar(Gh))]
op = [sp.simplify(o/E) for o in op]

Lap = lambda f: -sum(sp.diff(f, x, 2) for x in xs)
divom = sum(sp.diff(om[i], xs[i]) for i in range(4))
tgt = [Lap(phi) - sig**2*phi - 2*sp.I*sig*gam*(2 - e)*phi/r + 2*gam*e/r*divom]
tgt += [Lap(om[i]) - sig**2*om[i] - 2*sp.I*sig*gam*om[i]/r + 2*gam/r*sp.diff(phi, xs[i]) for i in range(4)]
for k in range(5):
    print(k, sp.simplify(sp.expand(op[k] - tgt[k])))
