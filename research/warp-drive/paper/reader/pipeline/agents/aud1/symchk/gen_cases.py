"""RIG-AUD1 check 3: random quadratic fields and rational points; writes cases.json and the Wolfram input wl.txt"""
import json, random
from fractions import Fraction as Fr
random.seed(20261205)
MON = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]
def rq(a, b, den=20): return Fr(random.randint(int(a*den), int(b*den)), den)
cases = []
for fs in range(6):
    co = {}
    for k in 'RmnWs':
        c = [rq(-0.3, 0.3) for _ in MON]
        if k == 'R': c[0] = rq(4, 12)
        if k in 'mn': c = [rq(-0.6, 0.6) for _ in MON]
        co[k] = c
    pts = []
    for p in range(5):
        u = Fr(random.randint(-90, -12), 10); v = Fr(random.randint(6, 34), 10); x = Fr(random.randint(-95, 95), 100)
        pts.append((u, v, x))
    # near-axis points
    pts.append((Fr(-2), Fr(17, 10), 1 - Fr(1, 10**12)))
    pts.append((Fr(-11, 10), Fr(9, 5), -1 + Fr(1, 10**12)))
    cases.append(dict(co={k: [str(q) for q in v] for k, v in co.items()}, pts=[[str(q) for q in p] for p in pts]))
json.dump(cases, open('cases.json', 'w'), indent=0)
def wl(q): q = Fr(q); return '(%d/%d)' % (q.numerator, q.denominator)
lines = []
lines.append('mons = {1, u, v, x, u^2, u v, u x, v^2, v x, x^2};')
lines.append('X = {u, v, x, p1, p2};')
lines.append('''rnorm[coef_, pt_] := Module[{R, m, n, W, s, P, Q, w, Gx, b, g, dg, ddg, rule, gp, gpi, dgp, ddgp, dgi, Gam, dGam, Rup, Rlo, cc, Om, T, E0, kinv, prec = 120},
  {R, m, n, W, s} = coef . mons;
  P = (2 (1 + x) m - (1 - x) n)/3; Q = (2 (1 - x) n - (1 + x) m)/3; w = 1 - x^2;
  Gx = R^2 Exp[-2 (P + Q)]/(4 w); b = w s;
  g = ConstantArray[0, {5, 5}];
  g[[1, 2]] = -2 Exp[2 W]; g[[2, 1]] = -2 Exp[2 W];
  g[[1, 1]] = Gx b^2; g[[1, 3]] = -Gx b; g[[3, 1]] = -Gx b; g[[3, 3]] = Gx;
  g[[4, 4]] = R^2 (1 + x) Exp[2 P]/2; g[[5, 5]] = R^2 (1 - x) Exp[2 Q]/2;
  dg = Table[D[g, X[[d]]], {d, 5}];
  ddg = Table[D[g, X[[d]], X[[e]]], {d, 5}, {e, 5}];
  rule = Thread[{u, v, x} -> pt];
  gp = N[g /. rule, prec]; dgp = N[dg /. rule, prec]; ddgp = N[ddg /. rule, prec];
  gpi = Inverse[gp];
  dgi = Table[-gpi . dgp[[d]] . gpi, {d, 5}];
  (* second-kind Christoffels and their derivatives *)
  Gam = Table[1/2 Sum[gpi[[a, e]] (dgp[[cI, e, bI]] + dgp[[bI, e, cI]] - dgp[[e, bI, cI]]), {e, 5}], {a, 5}, {bI, 5}, {cI, 5}];
  dGam = Table[1/2 Sum[dgi[[d, a, e]] (dgp[[cI, e, bI]] + dgp[[bI, e, cI]] - dgp[[e, bI, cI]]) + gpi[[a, e]] (ddgp[[d, cI, e, bI]] + ddgp[[d, bI, e, cI]] - ddgp[[d, e, bI, cI]]), {e, 5}], {d, 5}, {a, 5}, {bI, 5}, {cI, 5}];
  (* R^a_bcd = d_c Gam^a_db - d_d Gam^a_cb + Gam^a_ce Gam^e_db - Gam^a_de Gam^e_cb *)
  Rup = Table[dGam[[cI, a, dI, bI]] - dGam[[dI, a, cI, bI]] + Sum[Gam[[a, cI, e]] Gam[[e, dI, bI]] - Gam[[a, dI, e]] Gam[[e, cI, bI]], {e, 5}], {a, 5}, {bI, 5}, {cI, 5}, {dI, 5}];
  Rlo = Table[Sum[gp[[a, e]] Rup[[e, bI, cI, dI]], {e, 5}], {a, 5}, {bI, 5}, {cI, 5}, {dI, 5}];
  cc = N[(1 - 1/pt[[1]]^2)/2, prec]; Om = Exp[W /. rule]; Om = N[Om, prec];
  T = {cc, 1, cc (b /. rule), 0, 0}; T = N[T, prec];
  E0 = T/(2 Sqrt[cc] Om);
  kinv = gpi + 2 Outer[Times, E0, E0];
  N[Sum[Rlo[[a, bI, cI, dI]] Rlo[[a2, b2, c2, d2]] kinv[[a, a2]] kinv[[bI, b2]] kinv[[cI, c2]] kinv[[dI, d2]], {a, 5}, {a2, 5}, {bI, 5}, {b2, 5}, {cI, 5}, {c2, 5}, {dI, 5}, {d2, 5}], 40]];''')
calls = []
for c in cases:
    coef = '{' + ','.join('{' + ','.join(wl(q) for q in c['co'][k]) + '}' for k in 'RmnWs') + '}'
    for p in c['pts']:
        calls.append('rnorm[%s, {%s}]' % (coef, ','.join(wl(q) for q in p)))
lines.append('res = {' + ', '.join(calls) + '};')
lines.append('ToString[CForm /@ res]')
open('wl.txt', 'w').write('\n'.join(lines))
print(len(calls), 'calls')
