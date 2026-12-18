"""Ricci tensor of the double-null class metric (eq:loc-double-null, chapter 83), scratch for GN4-3.

    g = -2 Om^2 (du dv + dv du) + gam (dth - b du)^2 + e^{2 A_c} dp1^2 + e^{2 A_s} dp2^2

Axis-regular variables (S-T3, T3-0):  A_c = log cos th + a,  A_s = log sin th + s,
with Om, gam, a, s even and b odd at th = 0 (axis 2), and the conical condition
e^{2 s} = gam at th = 0; at th = pi/2 (axis 1) the same with the roles of (a, cos) and
(s, sin) exchanged.

The module builds the five 'evolution' components on C_out = {u = 0}, normalised as
frame components that are smooth through the axes:
    E_uv  = Ric(d_u, d_v)
    E_uth = Ric(d_u, d_th)
    E_thth= Ric(d_th, d_th)
    E_1   = e^{-2 A_c} Ric(d_p1, d_p1)
    E_2   = e^{-2 A_s} Ric(d_p2, d_p2)
The adapted dusts T = q_in dv^2 + q_out du^2 have no component in any of these.
"""
import sympy as sp
import pickle, os, time

u, v, th, p1, p2 = sp.symbols('u v th p1 p2')
X = [u, v, th, p1, p2]
NAMES = ['Om', 'gam', 'b', 'a', 's']


def build(regular=True):
    F = {n: sp.Function(n)(u, v, th) for n in NAMES}
    Om, gam, b, a, s = (F[n] for n in NAMES)
    if regular:
        Ac = sp.log(sp.cos(th)) + a
        As = sp.log(sp.sin(th)) + s
    else:
        Ac, As = a, s
    g = sp.zeros(5, 5)
    g[0, 1] = g[1, 0] = -2 * Om**2
    g[0, 0] = gam * b**2
    g[0, 2] = g[2, 0] = -gam * b
    g[2, 2] = gam
    g[3, 3] = sp.exp(2 * Ac)
    g[4, 4] = sp.exp(2 * As)
    # inverse by hand (block structure): (u, v, th) block and the two circles
    gi = sp.zeros(5, 5)
    gi[0, 1] = gi[1, 0] = -1 / (2 * Om**2)
    gi[1, 2] = gi[2, 1] = -b / (2 * Om**2)
    gi[2, 2] = 1 / gam
    gi[3, 3] = sp.exp(-2 * Ac)
    gi[4, 4] = sp.exp(-2 * As)
    assert sp.simplify(g * gi - sp.eye(5)) == sp.zeros(5, 5)
    dg = [[[sp.diff(g[i, j], X[c]) for c in range(5)] for j in range(5)] for i in range(5)]
    Gam = [[[sp.expand(sum(gi[aa, d] * (dg[d][bb][c] + dg[d][c][bb] - dg[bb][c][d]) for d in range(5)) / 2)
             for c in range(5)] for bb in range(5)] for aa in range(5)]

    def ric(i, j):
        r = 0
        for aa in range(5):
            r += sp.diff(Gam[aa][i][j], X[aa]) - sp.diff(Gam[aa][i][aa], X[j])
            for d in range(5):
                r += Gam[aa][aa][d] * Gam[d][i][j] - Gam[aa][j][d] * Gam[d][i][aa]
        return r

    E = {
        'uv': ric(0, 1),
        'uth': ric(0, 2),
        'thth': ric(2, 2),
        'E1': sp.exp(-2 * Ac) * ric(3, 3),
        'E2': sp.exp(-2 * As) * ric(4, 4),
        'vv': ric(1, 1),
        'vth': ric(1, 2),
        'uu': ric(0, 0),
    }
    return F, E


def cached(regular=True):
    fn = os.path.join(os.path.dirname(__file__), f'ricci_{"reg" if regular else "raw"}.pkl')
    if os.path.exists(fn):
        with open(fn, 'rb') as fh:
            return pickle.load(fh)
    t = time.time()
    F, E = build(regular)
    E = {k: sp.expand(sp.powsimp(sp.expand(vv))) for k, vv in E.items()}
    with open(fn, 'wb') as fh:
        pickle.dump((F, E), fh)
    print(f'built Ricci ({"regular" if regular else "raw"} variables) in {time.time() - t:.1f}s')
    return F, E


if __name__ == '__main__':
    for reg in (False, True):
        F, E = cached(reg)
        print({k: sp.count_ops(vv) for k, vv in E.items()})
