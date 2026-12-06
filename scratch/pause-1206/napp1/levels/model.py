"""S-APP size model (computed from the measured rates; the model itself is deduced).

Printed object: for each element e and field F, the integers z_ijk = round(C_ijk / delta_eF) over the 'printed set'
{|C_ijk| >= delta/2} (a staircase in (i, j, k)); everything else is zero.  The approximant is the printed one.

Coefficient model per element and field (rates.py): |C_ijk| = A 10^dq rho_t^-i rho_s^-j rho_x^-k.

Error budget.  A coefficient error e_ijk (rounding, at most delta/2; or omission, |C_ijk|) moves the residual f_ab,
measured as G0 measures it at level 3, by at most kappa * w_ijk * |e_ijk|, where
  w_ijk = W_Ric(i, j, k) * W_Gam(i, j, k),
  W_Ric = max(1, T''_i(1) st^2, T''_j(1) ss^2, (k sx)^2, T'_i T'_j st ss, T'_i k st sx, T'_j k ss sx)
          (two derivatives in curvature units: st = L_c |dt/du| / (2 Omega^2), ss = L_c 2/dv, sx = 0.69 R; L_c = R^2/72^(1/4);
           in x the frame field is sqrt(1-x^2) d/dx, so the growth is k, not k^2),
  W_Gam = max_{l=0..3} mu^(l/2) max(T^(l)_i(1) gt^l, T^(l)_j(1) gs^l, (2k)^l)
          (the level-3 commutation fields with G0's level weights mu^|I|: gt = |dt/du|/2, gs = 2/dv),
  T^(l)_n(1) = prod_{r<l} (n^2 - r^2)/(2r + 1)  (Markov: the endpoint value, sharp for the sup norm),
and kappa = 2 (sensitivity of f_ab to a field's 2-jet, deduced from eq:tl5-components, rounded up).
Conservative rule (worst case): sum_ijk min(|C_ijk|, delta/2) w_ijk * kappa <= f_e / 5 (five fields share f_e).
Expected rule (rounding errors independent, uniform): omission + (delta/sqrt 12) sqrt(sum w^2) * kappa <= f_e / 5.

Residual target per element: f_e = f (uniform) or f * exp(min_e phi / 2) (allocated by the weight of G0's eps_w).

Output: per layout and target, the printed entries, digits, characters and pages.
usage: model.py rates_json mu umax [scenario]   scenario: 'meas' (measured rates) or 'slow' (ln rho * 0.7)"""
import sys, json, math, numpy as np
G0 = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0/'
A_CH = 0.002
KAPPA = 2.0
NF = 5

def cumtrap(y, x):
    out = np.zeros_like(y); out[1:] = np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x)); return out

def phi_fn(umax, mu, L3=None):
    """G0's level-3 phi at this mu (seed 1's D* approximant restricted to u <= umax); if L3 (G0b's log10 F^2 for the
    case) is given, phi is rescaled so that log10(2 e^phi*) = L3 at the far corner (shape borrowed from G0)."""
    f = 'mu_appD_appC_R528_264_40_48.npz_%.2f_%s.npz' % (umax, {1e-5: '1e-05', 1e-4: '0.0001', 1e-3: '0.001'}[mu])
    Z = np.load(G0 + f); u, v = Z['u'], Z['v']
    A = cumtrap(Z['a_o'], u); B = cumtrap(Z['a_i'], v)
    sc = 1.0
    if L3 is not None:
        sc = (L3 - math.log10(2)) * math.log(10) / (A[-1] + B[-1])
    return lambda uu, vv: sc * (np.interp(uu, u, A) + np.interp(vv, v, B))

def Tder(n, l):
    out = np.ones_like(n, dtype=float)
    for r in range(l):
        out = out * (n * n - r * r) / (2 * r + 1)
    return np.maximum(out, 0.0)

def geometry(el, Z):
    u, v = Z['u'], Z['v']
    iu = (u >= el['u'][0] - 1e-9) & (u <= el['u'][1] + 1e-9); jv = (v >= el['v'][0] - 1e-9) & (v <= el['v'][1] + 1e-9)
    R = Z['R'][np.ix_(iu, jv)]; O2 = np.exp(2 * Z['W'][np.ix_(iu, jv)])
    Rmax = float(R.max()); O2min = float(O2.min())
    Lc = Rmax ** 2 / 72 ** 0.25
    hxi = (el['xi'][1] - el['xi'][0]) / 2
    dtdu = 1.0 / (hxi * math.sqrt((1 + el['u'][1]) ** 2 + A_CH ** 2))      # largest at the end nearest the horizon
    dv = el['v'][1] - el['v'][0]
    return dict(st=Lc * dtdu / (2 * O2min), ss=Lc * 2 / dv, sx=0.69 * Rmax, gt=dtdu / 2, gs=2 / dv, Rmax=Rmax)

def lattice(A, lr, cut):
    """all (i, j, k) with log|C| >= log(cut); returns i, j, k, logC"""
    a, b, c = lr; L = math.log(A / cut)
    I, J, K, LC = [], [], [], []
    for i in range(int(L / a) + 1):
        jm = int((L - i * a) / b)
        j = np.arange(jm + 1)
        rem = L - i * a - j * b
        km = (rem / c).astype(int)
        tot = int((km + 1).sum())
        jj = np.repeat(j, km + 1)
        kk = np.concatenate([np.arange(m + 1) for m in km])
        I.append(np.full(tot, i)); J.append(jj); K.append(kk)
        LC.append(math.log(A) - i * a - jj * b - kk * c)
    return np.concatenate(I), np.concatenate(J), np.concatenate(K), np.concatenate(LC)

LEVEL = {"N": 3}
WMODE = {'mode': 'markov', 'eta': 0.1}
AMP = {}   # amplitude factors per field (seed subtraction: R 0.03, W 0.2, measured in seedsub.py)

def Tgrowth(n, l):
    """derivative growth of T_n on the part of the element where it is used: the endpoint (Markov) value, or, when
    each element is used only on |t| <= 1 - eta (overlapping elements blended by a partition of unity), the interior
    bound |T_n^(l)| <= (n / sqrt(1 - t^2))^l ... <= (n / sqrt(2 eta - eta^2))^l (Bernstein's inequality, iterated)."""
    if WMODE['mode'] == 'markov':
        return Tder(n, l)
    e = WMODE['eta']
    return np.minimum(Tder(n, l), (n / math.sqrt(2 * e - e * e)) ** l)

def weights(i, j, k, g, mu):
    Tder_ = Tder
    i = i.astype(float); j = j.astype(float); k = k.astype(float)
    st, ss, sx = g['st'], g['ss'], g['sx']
    T = Tgrowth
    WR = np.maximum.reduce([np.ones_like(i), T(i, 2) * st ** 2, T(j, 2) * ss ** 2, (k * sx) ** 2,
                            T(i, 1) * T(j, 1) * st * ss, T(i, 1) * k * st * sx, T(j, 1) * k * ss * sx])
    WG = np.ones_like(i)
    for l in range(1, LEVEL["N"] + 1):
        WG = np.maximum(WG, mu ** (l / 2) * np.maximum.reduce([T(i, l) * g['gt'] ** l, T(j, l) * g['gs'] ** l, (2 * k) ** l]))
    return KAPPA * WR * WG

def solve(A, lr, g, mu, budget, rule):
    """largest delta with error(delta) <= budget; returns delta, entries, digits"""
    # initial guess: delta ~ budget / (w at the degrees where |C| = budget)
    d = budget * 1e-6
    for _ in range(3):
        i, j, k, lc = lattice(A, lr, d * 1e-7)
        w = weights(i, j, k, g, mu); C = np.exp(lc)
        def err(delta):
            om = C < delta / 2
            e_om = (C[om] * w[om]).sum()
            if rule == 'cons':
                return e_om + (delta / 2) * w[~om].sum()
            return e_om + (delta / math.sqrt(12)) * math.sqrt((w[~om] ** 2).sum())
        lo, hi = math.log(d * 1e-5), math.log(A * 10)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if err(math.exp(mid)) <= budget:
                lo = mid
            else:
                hi = mid
        delta = math.exp(lo)
        if delta > d * 1e-3 * 1.0001 or delta > A:
            break
        d = delta * 1e-2
    keep = C >= delta / 2
    z = C[keep] / delta
    digits = np.floor(np.log10(np.maximum(z, 0.5)) + 1e-12) + 1
    return delta, int(keep.sum()), float(digits.sum()), int(i[keep].max()) if keep.any() else 0, int(j[keep].max()) if keep.any() else 0, int(k[keep].max()) if keep.any() else 0

def run(rates_json, mu, umax, scenario='meas', rule='cons', alloc=False, targets=(1e-15, 1e-20, 1e-25, 1e-30), verbose=False, L3=None, runfile='d1_M24_264.npz'):
    E = json.load(open(rates_json))
    Z = np.load(G0 + 'runs/' + runfile); Z = {k: Z[k] for k in ('u', 'v', 'R', 'W')}
    phi = phi_fn(umax, mu, L3)
    res = {}
    for f in targets:
        tot_n = 0; tot_d = 0.0; maxdeg = [0, 0, 0]; per = []
        for el in E:
            g = geometry(el, Z)
            # weight of eps_w: the smallest phi on the element (its corner nearest the data)
            fe = f * (math.exp(phi(el['u'][0], el['v'][0]) / 2) if alloc else 1.0)
            en = 0; ed = 0.0
            for F, d in el['fields'].items():
                A = d['A'] * 10 ** d['dq'] * AMP.get(F, 1.0)
                lr = [math.log(r) * (0.7 if scenario == 'slow' else 1.0) for r in d['rho']]
                delta, n, dig, mi, mj, mk = solve(A, lr, g, mu, fe / NF, rule)
                en += n; ed += dig
                maxdeg = [max(maxdeg[0], mi), max(maxdeg[1], mj), max(maxdeg[2], mk)]
                if verbose:
                    print('   u[%6.3f,%6.3f] v[%.2f,%.2f] %s delta %.1e n %d digits %.0f degs (%d, %d, %d)' % (el['u'][0], el['u'][1], el['v'][0], el['v'][1], F, delta, n, dig, mi, mj, mk))
            per.append((el['u'], el['v'], en, ed))
            tot_n += en; tot_d += ed
        res[f] = dict(entries=tot_n, digits=tot_d, maxdeg=maxdeg, per=per)
    return res

def pages(entries, digits, chars_per_page):
    # an entry is its digits, a sign for about half of them, and one separating space; 3 % for row checks and headings
    chars = (digits + 0.5 * entries + entries) * 1.03
    return chars, chars / chars_per_page

if __name__ == '__main__':
    rj = sys.argv[1]; mu = float(sys.argv[2]); umax = float(sys.argv[3]); sc = sys.argv[4] if len(sys.argv) > 4 else 'meas'
    for rule in ('cons', 'rms'):
        for alloc in (False, True):
            r = run(rj, mu, umax, sc, rule, alloc)
            for f, d in r.items():
                ch, pg = pages(d['entries'], d['digits'], 79 * 121)
                print('%s %s %-4s alloc=%d f=%.0e: entries %9d digits %11.0f (%.1f per entry) max degrees %s  pages(79x121) %7.0f' %
                      (rj, sc, rule, alloc, f, d['entries'], d['digits'], d['digits'] / max(d['entries'], 1), d['maxdeg'], pg), flush=True)
