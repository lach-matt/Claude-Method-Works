"""WPE-K selftests, each with a negative control.  FLOAT (the stub); what is tested is the code, not a bound.
usage: t_wpek.py [quick | kelley | wpd]      (quick skips the two that solve cell LPs; kelley, wpd run t_kelley, t_wpd alone)"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import ratetest, slabg
from slabg import down
RES = []


def check(name, ok, info=''):
    RES.append((name, bool(ok)))
    print('%-58s %s  %s' % (name, 'PASS' if ok else 'FAIL', info), flush=True)


def above(V, x, y, tol=1e-12):
    if x < V[0][0] - tol or y < V[-1][1] - tol:
        return False
    for (a0, b0), (a1, b1) in zip(V[:-1], V[1:]):
        if y < b0 + (b1 - b0) / (a1 - a0) * (x - a0) - tol * max(1, abs(y)):
            return False
    return True


def t_outer():
    tt = np.logspace(-4, 4, 4001); ts = np.logspace(-4, 4, 21)
    for nm, f in [('x y >= 1', lambda t: t ** -0.5), ('x + y >= 1', lambda t: 1 / (1 + t)), ('x >= 1, y >= 1', lambda t: np.maximum(1, 1 / t)),
                  ('x^2 y >= 1', lambda t: t ** (-1 / 3))]:
        V = outer_vertices(f(ts), ts)
        check('outer polygon contains the boundary of K: ' + nm, all(above(V, f(t), t * f(t)) for t in tt), '%d vertices' % len(V))
    f = lambda t: t ** -0.5
    I = polygon(f(ts), ts)
    check('negative control: the inner polygon is not outer (x y >= 1)', not all(above(I, f(t), t * f(t)) for t in tt))
    check('outer polygon of a K containing the origin is empty', outer_vertices(np.array([1.0, 0.0, 1.0]), np.array([0.1, 1, 10])) == [])


def t_cuts():
    rng = np.random.default_rng(3); d = 6; ts = np.logspace(-2, 2, 9)
    M = rng.uniform(0, 1, (2, 3, d, d)); M = M + np.swapaxes(M, -1, -2); idx = np.arange(d); M[..., idx, idx] = rng.uniform(-1, 2, (2, 3, d))
    Eo = rng.uniform(0.2, 2, (2, 3, d)); Ei = rng.uniform(0.2, 2, (2, 3, d)); Eo[..., 0] = 0; Ei[..., 1] = 0
    lam, cu = rays_cuts(M, Eo, Ei, ts)
    A, B = np.meshgrid(np.linspace(0, 30, 121), np.linspace(0, 30, 121)); A = A.ravel(); B = B.ravel()
    bad = 0; viol_adm = 0; tight = 0.0
    for i in range(2):
        adm = np.ones(len(A), bool)
        for p in range(3):
            w = np.linalg.eigvalsh(A[:, None, None] * np.diag(Eo[i, p])[None] + B[:, None, None] * np.diag(Ei[i, p])[None] - M[i, p][None])[:, 0]
            adm &= w >= -1e-12
        for q in range(len(ts)):
            e_o, e_i, mm = cu[q, i]
            ok = A * e_o + B * e_i >= mm - 1e-9
            viol_adm += int(np.sum(adm & ~ok))
            tight = max(tight, abs(lam[q, i] * (e_o + ts[q] * e_i) - mm) / max(mm, 1e-300))
        bad += int(np.sum(~adm & np.all([A * cu[q, i, 0] + B * cu[q, i, 1] >= cu[q, i, 2] - 1e-9 for q in range(len(ts))], 0)))
    check('tangent cuts: no admissible pair violates a cut', viol_adm == 0, '%d violations' % viol_adm)
    check('tangent cuts: tight at the ray points', tight < 1e-9, 'max rel %.1e' % tight)
    check('negative control: the cuts alone admit some inadmissible pairs (a relaxation)', bad > 0, '%d pairs' % bad)
    lam2 = lam.copy(); lam2[:, 0] *= 0.9
    pts = [(lam2[q, 0], ts[q] * lam2[q, 0]) for q in range(len(ts))]
    check('negative control: ray points moved inward violate their own cuts', all(pts[q][0] * cu[q, 0, 0] + pts[q][1] * cu[q, 0, 1] < cu[q, 0, 2] for q in range(len(ts)) if cu[q, 0, 2] > 0))


def t_intweights():
    rng = np.random.default_rng(1)
    for _ in range(5):
        kn = np.sort(np.concatenate([[-10.0], rng.uniform(-10, -2, 20)])); a = rng.uniform(0, 3, len(kn))
        hi = float(rng.uniform(-9, -1.5))
        # reference: dense trapezoid of the PL function (constant beyond the last knot)
        x = np.linspace(-10, hi, 400001); y = pl_eval(kn, a, x)
        ref = float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))
        got = float(int_weights(kn, -10.0, hi) @ a)
        check('int_weights against a dense trapezoid (rel err < 1e-8)', abs(got - ref) < 1e-8 * abs(ref), '%.3e' % abs(got - ref))
    check('negative control: int_weights with a shifted end differs', abs(float(int_weights(kn, -10.0, hi + 0.01) @ a) - got) > 1e-4)


def t_kappa():
    ratetest.set_kappa()
    ok0 = ratetest.KAP_LO == down(Fr(1, 100)) and ratetest.KAPP_LO == down(Fr(1, 100)) and slabg.KAP == Fr(1, 100) and slabg.KAPP == Fr(1, 100)
    check('set_kappa() reproduces the default (1/100, 1/100)', ok0)
    ratetest.set_kappa(Fr(1, 20), Fr(1, 8))
    ok1 = slabg.tau2(Fr(-5), Fr(1)) == 1 + Fr(5, 20) and slabg.tau1(Fr(-5), Fr(1)) == -5 + Fr(1, 16) and ratetest.KAP_LO == down(Fr(1, 20))
    check('set_kappa(1/20, 1/8) moves tau1, tau2 and the diagonal coefficient', ok1)
    ratetest.set_kappa()
    check('negative control: after the reset tau2 is the default one', slabg.tau2(Fr(-5), Fr(1)) == 1 + Fr(5, 100))


def t_vertices():
    import cand
    Z = load('1A'); kap = kapp = 0.01
    ko, ki = cand.make_knots(Z, 'n', kap, kapp)
    pu, pv = cand.vertices(Z, ko, ki, kap, kapp)
    uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0])
    t1 = pu + kapp * (pv - 0.5); t2 = pv + kap * (pu + 10)
    def on_line(u, v, a, b):
        return (np.min(np.abs(uu - u)) < 1e-9 or abs(u - ust) < 1e-9 or abs(u + 10) < 1e-9 or np.min(np.abs(vv - v)) < 1e-9
                or np.min(np.abs(ko - a)) < 1e-9 or abs(a - ust) < 1e-9 or np.min(np.abs(ki - b)) < 1e-9)
    ok = all(on_line(*q) for q in zip(pu, pv, t1, t2))
    inside = np.all((t1 <= ust + 1e-9) & (t2 <= VSTAR + 1e-9) & (pu >= -10 - 1e-9) & (pv >= 0.5 - 1e-9))
    # every knot line tau2 = v_k crosses each u-node line inside D^kappa at a vertex
    miss = 0
    for u in uu:
        for b in ki:
            v = b - kap * (u + 10)
            if 0.5 <= v <= VSTAR and u + kapp * (v - 0.5) <= ust:
                miss += int(np.min(np.abs(pu - u) + np.abs(pv - v)) > 1e-9)
    check('vertices lie on grid or knot lines, inside D^kappa, all tau2-knot crossings', ok and inside and miss == 0, '%d points, %d missed' % (len(pu), miss))
    rng = np.random.default_rng(2); ru = rng.uniform(-9.9, -2.1, 50); rv = rng.uniform(0.6, 3.4, 50)
    check('negative control: random points are not on those lines', sum(on_line(u, v, u + kapp * (v - .5), v + kap * (u + 10)) for u, v in zip(ru, rv)) == 0)


def t_r1():
    import cand
    rec, (ko, ao, ki, ai) = cand.build('1A', 'R1', write=False, verbose=False)
    nu, tao, nv, tai = r1_rates('1A', 't')
    d = max(np.max(np.abs(ao - tao) / np.maximum(tao, 1e-300)), np.max(np.abs(ai - tai) / np.maximum(tai, 1e-300)))
    check('cand R1 reproduces WPE r1/phi_1A_t (rates)', d == 0.0, 'max rel diff %.2e' % d)
    check('cand R1 node lambda = 0.998783 (WPE M3)', abs(rec['node_lam'] - 0.998783) < 5e-7, '%.7f' % rec['node_lam'])
    rec2, (ko2, ao2, ki2, ai2) = cand.build('1A', 'R1+ch0', write=False, verbose=False)
    sec = [ai2[k] - (ai2[k - 1] * (ki2[k + 1] - ki2[k]) + ai2[k + 1] * (ki2[k] - ki2[k - 1])) / (ki2[k + 1] - ki2[k - 1]) for k in range(1, len(ki2) - 1)]
    check('chord rows with eps = 0: a_i concave on its knots', min(sec) > -1e-9 * max(ai2), 'min %.2e' % min(sec))
    check('negative control: without them R1 has strict local minima in a_i', rec['ai_locmin'] > 0, '%d' % rec['ai_locmin'])
    rec3, _ = cand.build('1A', 'R1@1.01', write=False, verbose=False)
    check('margin 1.01 at the nodes: node lambda <= 1/1.01', rec3['node_lam'] <= 1 / 1.01 + 1e-7, '%.7f' % rec3['node_lam'])


def t_r1c():
    import r1ca
    rec, (ko, ao, ki, ai), (C, leaves, lam) = r1ca.run('1A', d0=1, dmax=1, rounds=1, write=False, verbose=False, outer=True)
    w = np.load(S + '/wpe/r1/phi_1A_c1.npz'); Z = load('1A')
    kk = int(np.argmin(np.abs(w['pairs'][:, 0] - Z['t1']) + np.abs(w['pairs'][:, 1] - Z['t2'])))
    d = max(np.max(np.abs(ao - w['tao_%d' % kk]) / np.maximum(w['tao_%d' % kk], 1e-300)), np.max(np.abs(ai - w['tai_%d' % kk]) / np.maximum(w['tai_%d' % kk], 1e-300)))
    j = json.load(open(S + '/wpe/m/r1c_1A_d1.json'))
    check('r1ca at d0 = dmax = 1 reproduces WPE R1c depth 1 (rates)', d < 1e-12, 'max rel diff %.2e' % d)
    check('... and its R2 maximum (0.9970788)', abs(lam.max() - j['test_max']) < 1e-12 and len(leaves) == j['n_cells'], '%.9f, %d cells' % (lam.max(), len(leaves)))
    lb = rec['lower_bound']['obj']; v = rec['final']['obj']
    check('tangent-cut LP value (lower bound) <= inner LP value', lb <= v, 'outer %.5f inner %.5f' % (lb, v))
    import ratetest as rt
    from ratetest import RateTest
    P, _ = provider('1A', rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, Z['C'].shape[0] - 1, MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), USTAR['1A'])
    r = T.test(C, leaves, scale=lb / v * 0.999)
    check('negative control: those rates scaled below the outer bound fail R2', r['lam'].max() > 1, 'max lam %.4f' % r['lam'].max())
    nu, tao, nv, tai = r1_rates('1A', 't')
    P1, _ = provider('1A', rates=(nu, tao, nv, tai), Z=Z)
    T1 = RateTest(P1, Z['C'].shape[0] - 1, MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), USTAR['1A'])
    r1 = T1.test(C, leaves)
    check('negative control: R1 (pointwise) fails R2 on depth 1', r1['lam'].max() > 1, 'max lam %.4f, %d cells fail' % (r1['lam'].max(), int(np.sum(r1['lam'] > 1))))


def t_kelley():
    """Kelley's cutting planes on the uniform depth-1 cover of (1, D_A), node knots"""
    import r1ca
    from ratetest import RateTest
    rec, (ko, ao, ki, ai), (C, leaves, lam) = r1ca.kelley_run('1A', d=1, knots='n', rounds=8, write=False, verbose=True)
    h = rec['hist']; f = rec['final']
    check('kelley round 0 = the tangent bound of r1ca --outer (20.28397)', abs(h[0]['bound'] - 20.28397) < 2e-5, '%.6f' % h[0]['bound'])
    check('kelley: LP bounds nondecreasing over the rounds', all(b['bound'] >= a['bound'] - 1e-9 * a['bound'] for a, b in zip(h[:-1], h[1:])),
          ' '.join('%.5f' % x['bound'] for x in h))
    check('kelley: the final rates pass R2 on every cell', f['fail'] == 0 and f['lam_max'] <= 1, 'max lam %.9f, %d cells' % (f['lam_max'], f['cells']))
    check('kelley: objective >= LP bound (the gap is >= 0)', f['obj'] >= f['bound'], 'obj %.5f bound %.5f gap %.4f %%' % (f['obj'], f['bound'], 100 * f['gap']))
    Z = load('1A')
    P, _ = provider('1A', rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, Z['C'].shape[0] - 1, MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), USTAR['1A'])
    r = T.test(C, leaves, scale=f['bound'] / f['obj'] * 0.999)
    check('negative control: those rates scaled below the LP bound fail R2', r['lam'].max() > 1, 'max lam %.4f, %d cells' % (r['lam'].max(), int(np.sum(r['lam'] > 1))))
    j = json.load(open(S + '/wpe/m/r1c_1A_d1.json'))
    print('    (kelley d1 Phi %.5f against WPE R1c d1 %.5f)' % (f['Phi'], j['Phi_o_end'] + j['Phi_i_end']))


def t_wpd():
    """the per-cell budget of wpd.py (Lemma 8 of WPE-K.md): on 250 cells of V0 x 1.01's own cover at (1, D_A), widening Mbar by
    0.999 delta |Mbar| keeps lambda_max <= 1 on every piece, and E short by 0.999 (1 - lam) likewise; on the pieces where Mbar >= 0
    entrywise the budget is exact, so (negative controls) 1.001 delta, and a shortfall 1.001 (1 - lam), fail there"""
    from ratetest import RateTest, mbar, diag_lo
    from r2check import rates_of, own
    case = '1A'; Z = load(case); N = Z['C'].shape[0] - 1
    (ko, ao, ki, ai), d = rates_of(case, W + '/r/cov_1A_cand_1A_VL4~kc_x1.npz')
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(float(Z['t1'])), Fr(float(Z['t2'])), USTAR[case])
    C, ids = own(T, d); sub = ids[::max(1, len(ids) // 250)][:250]
    Mb = mbar(lambda nm: P.cell(nm, C, sub).hi, N, T.names, T.mu)
    al, be = T.rates_on(C, sub)
    D = diag_lo(lambda nm: P.cell(nm, C, sub).lo, N, al * 1.01, be * 1.01)
    s = 1 / np.sqrt(D); G = s[..., :, None] * Mb * s[..., None, :]; A = np.abs(G)
    lm = np.linalg.eigvalsh(G)[..., -1]; rh = np.linalg.eigvalsh(A)[..., -1]; de = (1 - lm) / rh
    lw = np.linalg.eigvalsh(G + 0.999 * de[..., None, None] * A)[..., -1]
    le = np.linalg.eigvalsh(G / (1 - 0.999 * (1 - lm))[..., None, None])[..., -1]
    check('wpd: Mbar + 0.999 delta |Mbar| passes on every piece', lw.max() <= 1, 'max %.9f over %d pieces' % (lw.max(), lw.size))
    check('wpd: E short by 0.999 (1 - lam) passes on every piece', le.max() <= 1, 'max %.9f' % le.max())
    pos = np.all(Mb >= 0, axis=(-1, -2))
    lw2 = np.linalg.eigvalsh(G + 1.001 * de[..., None, None] * A)[..., -1]
    le2 = np.linalg.eigvalsh(G / (1 - 1.001 * (1 - lm))[..., None, None])[..., -1]
    check('negative control: 1.001 delta fails where Mbar >= 0 (budget exact there)', pos.sum() > 0 and np.all(lw2[pos] > 1),
          '%d of %d pieces with Mbar >= 0' % (pos.sum(), pos.size))
    check('negative control: a shortfall 1.001 (1 - lam) fails on every piece', np.all(le2 > 1), 'min %.9f' % le2.min())


if __name__ == '__main__':
    t0 = time.process_time()
    if 'kelley' not in sys.argv:
        t_outer(); t_cuts(); t_intweights(); t_kappa(); t_vertices(); t_r1()
    if 'kelley' in sys.argv:
        RES.clear(); t_kelley()
    elif 'wpd' in sys.argv:
        RES.clear(); t_wpd()
    elif 'quick' not in sys.argv:
        t_r1c()
    n = sum(1 for _, ok in RES if ok)
    print('%d of %d PASS, cpu %.1f s, VmHWM %d MB' % (n, len(RES), time.process_time() - t0, hwm()))
    sys.exit(0 if n == len(RES) else 1)
