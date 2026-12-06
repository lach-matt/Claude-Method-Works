import numpy as np, math, os, sys
src = open(sys.argv[1]).read()
a = src.index("PF_TAU = set("); b = src.index("def cummax_v(a3):")
g = dict(np=np, math=math, os=os); exec(src[a:b], g)
rng = np.random.default_rng(1)
uu = np.sort(np.concatenate([[-10.0], rng.uniform(-10, -2.03, 30), [-2.0228]])); vv = np.linspace(0.5, 3.5, 21)
A = rng.normal(size=(len(uu), len(vv))) + 0.8 * uu[:, None]
# zero shifts, x-max at last node: slab max of the face max, m = 1, equals max of neighbouring face maxima
fm = A.max(axis=1)
ed = g['pf_edges'](uu, 1)
M = g['pf_taumax'](uu, A.T, np.zeros(len(vv)), np.full(len(vv), uu[-1]), ed)
print('zero shift == neighbour max:', np.allclose(M, np.maximum(fm[:-1], fm[1:])))
Mw = g['pf_windowmax'](uu, fm[None], ed, 0.0)[0]
print('windowmax d=0 equal:', np.allclose(Mw, M))
# upper sum with large m tends to the integral of the piecewise-linear exp
ed8 = g['pf_edges'](uu, 64); M8 = g['pf_windowmax'](uu, fm[None], ed8, 0.0)[0]
tr = np.log(np.trapezoid(np.exp(fm), uu)); print('m=64 upper sum vs trapezoid (log):', g['pf_logsum'](M8, np.diff(ed8)) - tr)
# shifted columns: tau max >= window max? window with d = KAP (v* - 1/2) is an upper bound of the tau sup
KAP = 0.01; sh = KAP * (vv - 0.5); Mt = g['pf_taumax'](uu, A.T, sh, np.full(len(vv), uu[-1]), ed8)
Mw2 = g['pf_windowmax'](uu, fm[None], ed8, KAP * 3.0)[0]
print('tau <= window bound everywhere:', bool(np.all(Mt <= Mw2 + 1e-9)), 'sum diff (log)', g['pf_logsum'](Mt, np.diff(ed8)) - g['pf_logsum'](Mw2, np.diff(ed8)))
xs, Ge = g['pf_ext'](uu, fm[None], -2.0); print('ext', xs[-1], Ge.shape)
