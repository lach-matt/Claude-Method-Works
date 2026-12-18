"""RR38 check c03b: all roots of det N^y_l (explicit indicial family, c03_blocks.Nmat) at l = 0, 2, 4, set against the
root locations lem:rb-roots-point states; and the c_k sums to more digits (the text prints them truncated)."""
import sympy as sp
from mpmath import mp, mpf, polyroots
import importlib.util, sys, os, io, contextlib
spec = importlib.util.spec_from_file_location('c03', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c03_blocks.py'))
c03 = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(c03)
iota = c03.iota
mp.dps = 80
for l in [0, 2, 4]:
    M, keep, kap = c03.Nmat(l, iota)
    d = sp.Poly(sp.expand(M.det()), iota)
    cs = [mpf(sp.Rational(c).p)/sp.Rational(c).q for c in d.all_coeffs()]
    rts = polyroots(cs, maxsteps=500, extraprec=400)
    rts = sorted(rts, key=lambda z: (mp.re(z)))
    print(f"l={l}: degree {d.degree()}, leading coefficient {d.LC()}")
    for z in rts:
        print("    ", mp.nstr(z, 20))
mp.dps = 50
data = {'C': (['1.4948443959375e-4', '-1.999957171827171875', '-2.999994234375e-6', '-1e-12'], '7.474375e-5', '7.474385e-5'),
        'P2': (['1.131875750625e-9', '-3.9186117873477253125e-4', '2.000144656033436956015625', '-1.999958171536796769234375'],
               '2.93235e-6', '2.93245e-6'),
        'P4': (['1.4261642521875e-8', '-8.7661649198425078125e-4', '2.000224654883184362015625', '-1.999958171408796889734375'],
               '1.692235e-5', '1.692245e-5')}
from mpmath import findroot
for k, (cs, em, ep) in data.items():
    c = [mpf(x) for x in cs]
    s = lambda e: c[0] + c[1]*e + c[2]*e**2 + c[3]*e**3
    print(k, mp.nstr(s(mpf(em)), 12), mp.nstr(s(mpf(ep)), 12), "root eps of cubic:", mp.nstr(findroot(s, mpf(em)), 20))

# P_l and C rebuilt from their roots (the roots of det N^y_l identified above, plus 1) and leading coefficients
# -h^3 = -1e-18 and -h^2 = -1e-12 ([[prop:np-10-12]] (iii) as the text quotes it); set against the printed values.
mp.dps = 80
def rebuild(l, which):
    M, keep, kap = c03.Nmat(l, iota)
    d = sp.Poly(sp.expand(M.det()), iota)
    cs = [mpf(sp.Rational(c).p)/sp.Rational(c).q for c in d.all_coeffs()]
    rts = [mp.re(z) for z in polyroots(cs, maxsteps=500, extraprec=400)]
    if which == 'C':
        sel = [z for z in rts if z < -1000 or abs(z - 1) < 1e-3]
        lc = mpf('-1e-12')
    else:
        sel = [z for z in rts if z < -1000 or (0.5 < z < 2.5 and abs(z - 2) > 1e-9 and abs(z) > 1e-9)]
        lc = mpf('-1e-18')
    sel = [z + 1 for z in sel]
    return (lambda x: lc*mp.fprod([mpf(x) - z for z in sel])), sel
C, sC = rebuild(0, 'C'); print("C roots:", [mp.nstr(z, 15) for z in sC])
print("C(2) =", mp.nstr(C(2), 15), " C(-1.5e6) =", mp.nstr(C(mpf('-1.5e6')), 8), "(printed -3.7505...e5)")
for l, pr in [(2, ('4.2193e17', '-4.0028e8', '0.2498', '-2.1037e-4', '1.131875750625e-9')),
              (4, ('4.2193e17', '-4.0028e8', '0.2496', '-6.1511e-4', '1.4261642521875e-8'))]:
    P, sP = rebuild(l, 'P')
    print(f"P_{l} roots:", [mp.nstr(z, 15) for z in sP])
    print(f"   P_{l}(-1.5e6)={mp.nstr(P(mpf('-1.5e6')), 8)}, P(-999980)={mp.nstr(P(-999980), 8)}, P(5/2)={mp.nstr(P(mpf(5)/2), 8)}, "
          f"P(3)={mp.nstr(P(3), 8)}, P(2)={mp.nstr(P(2), 15)}; printed {pr}")
