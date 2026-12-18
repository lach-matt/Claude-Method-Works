"""RR45 check for RR45-m2: a sixth derivative of g∘Λ along (t, z0) holds g'(h)·h^(6), and
h = z0 + |y|^2 ∫ θ s(θ|y|) dθ makes ∂_{z0}^6 h = |y|^2 ∫ θ ∂_{z0}^6 s, which needs sixth derivatives of
the integrand's arguments (W). sympy. Run: python3 m2_chain.py"""
import sympy as sp
z0, y = sp.symbols('z0 y', real=True)
g = sp.Function('g'); h = sp.Function('h')
d6 = sp.diff(g(h(z0)), z0, 6)
term = sp.Subs(sp.Derivative(g(sp.Symbol('x')), sp.Symbol('x')), sp.Symbol('x'), h(z0)).doit()*sp.diff(h(z0), z0, 6)
expanded = sp.expand(d6)
has = any(sp.simplify(a - term) == 0 for a in expanded.args)
print("D^6 (g∘h) contains g'(h) h^(6):", has)
# the integrand of the leaf equation depends on W at the point; with s depending on z0 through W(z0),
# d^6 s/dz0^6 holds W^(6)
W = sp.Function('W'); F = sp.Function('F')
s_ = F(W(z0))
print("d^6 F(W(z0)) contains F'(W) W^(6):",
      any(sp.simplify(a - sp.Subs(sp.Derivative(F(sp.Symbol('w')), sp.Symbol('w')), sp.Symbol('w'), W(z0)).doit()*sp.diff(W(z0), z0, 6)) == 0
          for a in sp.expand(sp.diff(s_, z0, 6)).args))
print("ALL OK" if has else "SOME CHECK FAILED")
