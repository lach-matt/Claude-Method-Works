#!/usr/bin/env python3
"""WP-DN1: Ricci tensor of the G-invariant double-null class, computed directly (sympy), and the structural
checks of eq:tl5-cip-ricci / lem:tl5-cip-jets (b) / eq:tl5-cip-shift that the N1 development side relies on.

Metric (coordinates u, v, x, p1, p2; fields functions of (u, v, x)):
  g_uu = e^{g1} b^2, g_uv = -2 e^{2W}, g_ux = -e^{g1} b, g_xx = e^{g1}, g_p1p1 = e^{g2}, g_p2p2 = e^{g3}
which is eq:tl5-metric with e^{g1} = G_x = R^2 e^{-2(P+Q)}/(4(1-x^2)), e^{g2} = R^2(1+x)e^{2P}/2,
e^{g3} = R^2(1-x)e^{2Q}/2, b = beta = (1-x^2) s.

Output: out/ricci_sym.pkl with the expressions (derivatives replaced by symbols f_<u^i v^j x^k>) of
  E5x = Ric_xx e^{-g1}, E51 = Ric_11 e^{-g2}, E52 = Ric_22 e^{-g3}, E6 = Ric(e3,e4), E3 = Ric_vx, E1 = Ric_vv,
  E3u = d_u Ric_vx,
and a check log. Run: python3 ricci_sym.py [--selftest]
"""
import sys, pickle, time, os
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')

u, v, x, p1, p2 = sp.symbols('u v x p1 p2')
X = (u, v, x, p1, p2)
FN = ['g1', 'g2', 'g3', 'W', 'b']
F = {n: sp.Function(n)(u, v, x) for n in FN}


def metric():
    g1, g2, g3, W, b = (F[n] for n in FN)
    G = sp.zeros(5, 5)
    G[0, 0] = sp.exp(g1) * b**2
    G[0, 1] = G[1, 0] = -2 * sp.exp(2 * W)
    G[0, 2] = G[2, 0] = -sp.exp(g1) * b
    G[2, 2] = sp.exp(g1)
    G[3, 3] = sp.exp(g2)
    G[4, 4] = sp.exp(g3)
    return G


def inverse(G):
    # closed form for the double-null class (checked below by G*Gi = 1)
    g1, g2, g3, W, b = (F[n] for n in FN)
    Gi = sp.zeros(5, 5)
    Gi[0, 1] = Gi[1, 0] = -sp.exp(-2 * W) / 2
    Gi[1, 1] = 0
    Gi[1, 2] = Gi[2, 1] = -sp.exp(-2 * W) * b / 2
    Gi[2, 2] = sp.exp(-g1)
    Gi[3, 3] = sp.exp(-g2)
    Gi[4, 4] = sp.exp(-g3)
    return Gi


def ricci(G, Gi):
    n = 5
    dG = [[[sp.diff(G[a, b], X[c]) for c in range(n)] for b in range(n)] for a in range(n)]
    Gam = [[[0] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(b, n):
                s = 0
                for d in range(n):
                    if Gi[a, d] != 0:
                        s += Gi[a, d] * (dG[d][c][b] + dG[d][b][c] - dG[b][c][d])
                s = sp.expand(s / 2)
                Gam[a][b][c] = Gam[a][c][b] = s
    Ric = {}
    for (b, c) in [(0, 0), (0, 1), (1, 1), (1, 2), (0, 2), (2, 2), (3, 3), (4, 4)]:
        s = 0
        for a in range(n):
            s += sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
            for d in range(n):
                s += Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a]
        Ric[(b, c)] = sp.expand(s)
    return Gam, Ric


def dsym(name, i, j, k):
    if i == j == k == 0:
        return sp.Symbol(name)
    return sp.Symbol(name + '_' + 'u' * i + 'v' * j + 'x' * k)


def to_symbols(expr):
    rep = {}
    for d in expr.atoms(sp.Derivative):
        f = d.expr
        cnt = {u: 0, v: 0, x: 0}
        for var, m in d.variable_count:
            cnt[var] += m
        rep[d] = dsym(f.func.__name__, cnt[u], cnt[v], cnt[x])
    e = expr.xreplace(rep)
    e = e.xreplace({F[n]: sp.Symbol(n) for n in FN})
    return e


def main():
    t0 = time.time()
    log = []
    G = metric()
    Gi = inverse(G)
    chk = sp.simplify(G * Gi - sp.eye(5))
    assert chk == sp.zeros(5, 5), 'inverse wrong'
    log.append('inverse: G*Gi = 1 (symbolic)')
    Gam, Ric = ricci(G, Gi)
    log.append('ricci computed in %.1f s' % (time.time() - t0))
    g1, g2, g3, W, b = (F[n] for n in FN)
    E = {}
    E['E5x'] = sp.expand(Ric[(2, 2)] * sp.exp(-g1))
    E['E51'] = sp.expand(Ric[(3, 3)] * sp.exp(-g2))
    E['E52'] = sp.expand(Ric[(4, 4)] * sp.exp(-g3))
    E['E6'] = sp.expand(Ric[(0, 1)] + b * Ric[(1, 2)])
    E['E3'] = Ric[(1, 2)]
    E['E1'] = Ric[(1, 1)]
    E['E3u'] = sp.expand(sp.diff(Ric[(1, 2)], u))
    S = {k: sp.expand(to_symbols(e)) for k, e in E.items()}
    log.append('symbols done %.1f s' % (time.time() - t0))
    # structural checks (lem:tl5-cip-jets (b)): which u-derivatives occur
    def uders(e):
        return sorted(str(s) for s in e.free_symbols if '_' in str(s) and 'u' in str(s).split('_')[1])
    for k in ['E5x', 'E51', 'E52', 'E6', 'E3', 'E1', 'E3u']:
        log.append('%s u-derivatives: %s' % (k, uders(S[k])))
    # line 1 of eq:tl5-cip-ricci: Ric(e4,e4) = -d_v trchi + 2 d_vW trchi - |chi|^2, trchi=(g1_v+g2_v+g3_v)/2,
    # |chi|^2 = (g1_v^2+g2_v^2+g3_v^2)/4
    sy = lambda n: sp.Symbol(n)
    trchi = (sy('g1_v') + sy('g2_v') + sy('g3_v')) / 2
    line1 = -(sy('g1_vv') + sy('g2_vv') + sy('g3_vv')) / 2 + 2 * sy('W_v') * trchi \
        - (sy('g1_v')**2 + sy('g2_v')**2 + sy('g3_v')**2) / 4
    log.append('line 1 (Ric_vv) residual: %s' % sp.simplify(S['E1'] - line1))
    # line 3 with A = x: zeta_x = e^{-2W} e^{g1} b_v/4, chi_x^x = g1_v/2, chi_1^1 = g2_v/2, chi_2^2 = g3_v/2,
    # (div chi)_x = d_x chi_x^x + sum_C Gamma^C_Cx chi_x^x - sum_C Gamma^C_Cx chi_C^C, Gamma^C_Cx = d_x g_C/2
    zeta = sp.exp(-2 * sy('W')) * sp.exp(sy('g1')) * sy('b_v') / 4
    zeta_v = sp.diff(zeta, sy('W')) * sy('W_v') + sp.diff(zeta, sy('g1')) * sy('g1_v') + sp.diff(zeta, sy('b_v')) * sy('b_vv')
    k = [sy('g1_x') / 2, sy('g2_x') / 2, sy('g3_x') / 2]
    cv = [sy('g1_v') / 2, sy('g2_v') / 2, sy('g3_v') / 2]
    divchi = sy('g1_vx') / 2 + (k[0] + k[1] + k[2]) * cv[0] - (k[0] * cv[0] + k[1] * cv[1] + k[2] * cv[2])
    trchi_x = (sy('g1_vx') + sy('g2_vx') + sy('g3_vx')) / 2
    line3 = zeta_v + trchi * zeta - sy('W_vx') + trchi * sy('W_x') + divchi - trchi_x
    log.append('line 3 (Ric_vx) residual: %s' % sp.simplify(sp.expand(S['E3'] - line3)))
    with open(os.path.join(OUT, 'ricci_sym.pkl'), 'wb') as fh:
        pickle.dump({k: sp.srepr(e) for k, e in S.items()}, fh)
    log.append('total %.1f s' % (time.time() - t0))
    for k2, e in S.items():
        log.append('%s: %d terms' % (k2, len(sp.Add.make_args(e))))
    with open(os.path.join(OUT, 'ricci_sym.log'), 'w') as fh:
        fh.write('\n'.join(log) + '\n')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
