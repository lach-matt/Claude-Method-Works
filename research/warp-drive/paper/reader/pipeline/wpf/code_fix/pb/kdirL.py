"""PORT-B item Lambda1: k_dir^Lambda of eq:tl5-hflambda-kdir (chapter 87 at 6a21e38a, lines 11442-11446), enclosed on cells
from the 0-jets through pw.smooth (TMK arithmetic, outward), next to lf3.item3's k_dir of eq:tl5-hfpi-kdir (87:10718).

Definition (87:11442-11446, lem:tl5-hflambda-dir):
    k_l^Lambda := R^-2 e^(2(P+Q)) |dg^par|^2 k_E1 + k~_gamma tr M^-1,
    k_dir^Lambda := max(lambda_Lambda, lam_M^-1 k_gamma),
    lambda_Lambda := the larger eigenvalue of [[|T|^-2 k_gamma, |T|^-2 (1 - kap'/c)], [., |T|^-2 k~_gamma + k_l^Lambda]].
(b) of the lemma (87:11450): k_l^Lambda <= k_l and k_dir^Lambda <= k_dir.
Ingredients (pw.py's TMK closed forms): |T|^-2 = iT2, k_gamma = kgam, k~_gamma = kgt = 1 + kap'/c, k_E1 = kE1,
|dg^par|^2 = kap'^2 b2G, tr M^-1 = sum of ilam_terms, R^-2 e^(2(P+Q)) = ilam_terms[0] (pw: 1/eS2, eS2 = e^(-2(P+Q))),
lam_M^-1 = max of ilam_terms, 1 - kap'/c = 1 - kap' ic (one TMK, kap' = 1/100 exactly enclosed).
Enclosure: k_l^Lambda and the diagonal entry a22 = |T|^-2 k~ + k_l^Lambda are each ONE TMK (dependency kept); the
off-diagonal b is one TMK of either sign, and lambda_max depends on b only through b^2, so |b| is enclosed
(absb: [max(|lo|,|up|)] above, [0 or min(|lo|,|up|)] below); lambda_max is nondecreasing in a11, |b|, a22 (selftest),
so lf3.lmax2_ud (16U) gives the outward (upper, lower); lam_M^-1 k_gamma = max_i ilam_i kgam (three TMK products).
On the chart c >= (1 - 1/1.21)/2 > kap', so b > 0 there; the code does not rely on it.
The bound the ports use: k_dir^Lambda's upper; min(k_dir^Lambda upper, k_dir upper) is also valid, by (b).

usage: kdirL.py selftest | kdirL.py run SEED DOM [NSAMPLE]   (run: over the cells of sup_sSEED_DOM_o1.npz)"""
import sys, json, time, math
import numpy as np
import rnew as RN, pw, lf3
from ball import U as UR, ETA
from lf3 import _ul, rup, rdn, lmax2, lmax2_ud


def absb(b):
    """(upper, lower) of |b| from (upper, lower) of a signed b"""
    up, lo = np.asarray(b[0], float), np.asarray(b[1], float)
    au = np.maximum(np.abs(up), np.abs(lo))
    al = np.where(lo >= 0, lo, np.where(up <= 0, -up, 0.0))
    return au, al


def clip0(p):
    return np.asarray(p[0], float), np.maximum(np.asarray(p[1], float), 0.0)


def item3L(F, X, Uu):
    """dict name -> (upper, lower) per cell: kdirL (k_dir^Lambda), klL (k_l^Lambda), lamL (lambda_Lambda), rb
    (lam_M^-1 k_gamma), a11, a22, b (signed off-diagonal)"""
    ar = RN.ArRig
    S = pw.smooth(F, X, Uu, ar)
    k = ar.K(1, 100)
    iT2 = S['iT2']
    mx = S['ilam_terms'][0]                                        # R^-2 e^(2(P+Q))
    trMi = S['ilam_terms'][0] + S['ilam_terms'][1] + S['ilam_terms'][2]
    la = k * k * S['b2G'] * S['kE1']                                # |dg^par|^2 k_E1
    klL_t = mx * la + S['kgt'] * trMi
    a11 = clip0(_ul(iT2 * S['kgam']))
    a22 = clip0(_ul(iT2 * S['kgt'] + klL_t))
    b = _ul(iT2 * (1.0 - k * S['ic']))
    lamL = lmax2_ud(a11, absb(b), a22)
    rb_ = [_ul(S['kgam'] * z) for z in S['ilam_terms']]
    rb = (np.maximum.reduce([u for u, l in rb_]), np.maximum(np.maximum.reduce([l for u, l in rb_]), 0.0))
    kdirL = (np.maximum(lamL[0], rb[0]), np.maximum(lamL[1], rb[1]))
    return dict(kdirL=kdirL, klL=clip0(_ul(klL_t)), lamL=lamL, rb=rb, a11=a11, a22=a22, b=b)


# ------------------------------------------------------------------ float forms (selftest)
def float_forms(c, O2, R, P, Q, b2G, kap=0.01):
    """the text's k_dir (eq:tl5-hfpi-kdir) and k_dir^Lambda (eq:tl5-hflambda-kdir) in float, from the fields"""
    iT2 = 1 / (4 * c * O2)
    kgt = 1 + kap / c
    kgam = kgt + kap ** 2 * b2G / ((c + kap) * O2)
    kE1 = (1 / c + 1 / kap) / (4 * O2)
    il = np.array([R ** -2 * np.exp(2 * (P + Q)), R ** -2 * np.exp(-2 * P), R ** -2 * np.exp(-2 * Q)])
    ilam = il.max(axis=0); trMi = il.sum(axis=0)
    la = kap ** 2 * b2G * kE1
    kl = ilam * la + kgt * trMi
    kT = iT2 * (kgam + kgt); kR = ilam * kgam + kl
    kdir = lmax2(kT, np.sqrt(iT2 * kgt * kl), kR)
    klL = il[0] * la + kgt * trMi
    lamL = lmax2(iT2 * kgam, np.abs(iT2 * (1 - kap / c)), iT2 * kgt + klL)
    return dict(kdir=kdir, kl=kl, kdirL=np.maximum(lamL, ilam * kgam), klL=klL, iT2=iT2, kgam=kgam, kgt=kgt, kE1=kE1,
                ilam=ilam, trMi=trMi, la=la)


def mono_ok(fn, n=20000, seed=5, signed_b=False):
    """is fn(a, b, d) nondecreasing in a, d and in |b| on random inputs?"""
    rng = np.random.default_rng(seed)
    a, b, d = rng.uniform(0, 3, (3, n))
    if signed_b: b = b * rng.choice([-1.0, 1.0], n)
    base = fn(a, b, d)
    for i in range(3):
        v = [a, b, d]; v[i] = v[i] * rng.uniform(1, 2, n)
        if not np.all(fn(*v) >= base * (1 - 1e-14) - 1e-300): return False
    return True


def selftest(n=20000, seed=7):
    rng = np.random.default_rng(seed)
    out = {}
    # (1) monotonicity of the combination used: lambda_max in a11, |b|, a22 (b of either sign: lambda_max sees b^2)
    assert mono_ok(lmax2) and mono_ok(lambda a, b, d: lmax2(a, np.abs(b), d), signed_b=True)
    a, b, d = rng.uniform(0, 3, (3, n))
    assert np.allclose(lmax2(a, -b, d), lmax2(a, b, d), rtol=0, atol=0)
    out['monotone'] = 'lambda_max nondecreasing in a11, |b|, a22 (b of either sign)'
    # negative control 1: the smaller eigenvalue is NOT nondecreasing in |b|, and the check must say so
    lmin2 = lambda a, b, d: 0.5 * (a + d) - np.sqrt(0.25 * (a - d) ** 2 + b * b)
    assert not mono_ok(lmin2), 'negative control: the monotonicity check accepted lambda_min'
    out['neg_mono'] = 'rejected: lambda_min (decreasing in |b|)'
    # (2) the evaluator's bisection (levelM_dz 304-313) equals the text's closed form of k_dir (87:10718):
    # min_th max(A0 + a/th, B0 + b/(1-th)) = lambda_max [[A0 + a, (ab)^1/2], [., B0 + b]]
    A0, a_, B0, b_ = rng.uniform(0.01, 5, (4, n))
    lo = np.zeros(n); hi = np.ones(n)
    for _ in range(80):
        m = 0.5 * (lo + hi); up = (A0 + a_ / m) > (B0 + b_ / (1 - m)); lo = np.where(up, m, lo); hi = np.where(up, hi, m)
    m = 0.5 * (lo + hi); bis = np.maximum(A0 + a_ / m, B0 + b_ / (1 - m))
    cf = lmax2(A0 + a_, np.sqrt(a_ * b_), B0 + b_)
    r = bis / cf - 1
    assert np.all(np.abs(r) < 1e-12), float(np.abs(r).max())
    out['bisection_eq_closed_form'] = 'max rel dev %.2e over %d random inputs' % (float(np.abs(r).max()), n)
    # (3) (b) of lem:tl5-hflambda-dir on random fields: k_l^Lambda <= k_l, k_dir^Lambda <= k_dir
    c = rng.uniform(0.02, 0.5, n); O2 = np.exp(rng.uniform(-6, 6, n)); R = np.exp(rng.uniform(-1.5, 1.5, n))
    P, Q = rng.uniform(-2, 2, (2, n)); b2G = np.exp(rng.uniform(-8, 8, n))
    f = float_forms(c, O2, R, P, Q, b2G)
    assert np.all(f['klL'] <= f['kl'] * (1 + 1e-14)) and np.all(f['kdirL'] <= f['kdir'] * (1 + 1e-13))
    rr = f['kdirL'] / f['kdir']
    out['b_holds'] = 'k_dir^Lambda/k_dir in [%.4g, %.4g] over %d random fields' % (rr.min(), rr.max(), n)
    # the sign of the off-diagonal is not what (b) rests on: with |T|^-2 (1 + kap'/c) there, (b) still held at every field
    # tried (reported, not asserted; a finding about the lemma's margin, not part of the port)
    lamW = lmax2(f['iT2'] * f['kgam'], f['iT2'] * (1 + 0.01 / c), f['iT2'] * f['kgt'] + f['klL'])
    out['wrong_sign_info'] = '(b) with |T|^-2(1+kap/c) off the diagonal fails at %d of %d fields' % (
        int((np.maximum(lamW, f['ilam'] * f['kgam']) > f['kdir'] * (1 + 1e-12)).sum()), n)
    # negative control 2: k_l^Lambda with the weight tr M^-1 in place of R^-2 e^(2(P+Q)) must violate k_l^Lambda <= k_l
    klW = f['trMi'] * f['la'] + f['kgt'] * f['trMi']
    badl = klW > f['kl'] * (1 + 1e-12)
    out['neg_klweight'] = 'tr M^-1 weight violates k_l^Lambda <= k_l at %d of %d fields (must be > 0)' % (int(badl.sum()), n)
    assert badl.any(), 'negative control: a wrong k_l^Lambda was not detected'
    # negative control 3: |T|^-2 k~_gamma left in the (1,1) entry (k_dir's kappa_T entry) must violate (b) somewhere
    lamW3 = lmax2(f['iT2'] * (f['kgam'] + f['kgt']), np.abs(f['iT2'] * (1 - 0.01 / c)), f['iT2'] * f['kgt'] + f['klL'])
    bad3 = np.maximum(lamW3, f['ilam'] * f['kgam']) > f['kdir'] * (1 + 1e-12)
    out['neg_a11'] = 'k~_gamma kept in a11 violates (b) at %d of %d fields (must be > 0)' % (int(bad3.sum()), n)
    assert bad3.any(), 'negative control: a wrong k_dir^Lambda was not detected'
    # (4) the TMK path on thin cells: kdirL's enclosure contains the float form at the same points
    return out


# ------------------------------------------------------------------ run over a lookup table's cover
def run(seed, dom, nsample=120, chunk=1024):
    import cells as CL, cells3 as C3, tmk as TK, progx as PXF
    TK.set_order(3)
    bg = CL.Background(seed)
    z = np.load('sup_s%d_%s_o1.npz' % (seed, dom))
    bx = z['boxes']
    T0 = time.time()
    names = ('kdirL', 'kdir', 'klL', 'kl', 'lamL', 'rb')
    V = {k: (np.full(len(bx), np.nan), np.full(len(bx), np.nan)) for k in names}
    nfail = [0]
    def ev(b0, b1):
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, bx[b0:b1], 0)
            I3 = lf3.item3(F, Xt, Ut); IL = item3L(F, Xt, Ut)
            for k in names:
                src = IL if k in IL else I3
                for i in range(2):
                    V[k][i][b0:b1] = np.ravel(np.broadcast_to(np.asarray(src[k][i], float), (b1 - b0,)))
        except AssertionError:
            if b1 - b0 == 1:
                nfail[0] += 1; return
            h = (b0 + b1) // 2; ev(b0, h); ev(h, b1)
    for b0 in range(0, len(bx), chunk):
        ev(b0, min(b0 + chunk, len(bx)))
    tc = time.time() - T0
    ok = np.isfinite(V['kdirL'][0]) & np.isfinite(V['kdir'][0])
    q = lambda a: [float(v) for v in np.quantile(a[ok], [0, 0.01, 0.1, 0.5, 0.9, 0.99, 1])]
    rU = V['kdirL'][0] / V['kdir'][0]
    res = dict(seed=seed, dom=dom, cells=int(len(bx)), enclosed=int(ok.sum()), failed=nfail[0], time_s=tc,
               ratio_up_over_up=q(rU), frac_up_le_up=float(np.mean(V['kdirL'][0][ok] <= V['kdir'][0][ok])),
               frac_up_le_lo=float(np.mean(V['kdirL'][0][ok] <= V['kdir'][1][ok])),
               klL_over_kl_up=q(V['klL'][0] / V['kl'][0]),
               Rblock_leads=float(np.mean(V['rb'][0][ok] >= V['lamL'][0][ok])),
               sup_kdir=float(np.nanmax(V['kdir'][0])), sup_kdirL=float(np.nanmax(V['kdirL'][0])),
               sup_min=float(np.nanmax(np.minimum(V['kdirL'][0], V['kdir'][0]))),
               rel_width_kdirL=q((V['kdirL'][0] - V['kdirL'][1]) / V['kdirL'][0]))
    json.dump(res, open('kdirL_s%d_%s.json' % (seed, dom), 'w'), indent=1)
    # nodes: the evaluator's float at every node of its own grid (levelM_dz 74: 48 x 37 Chebyshev-Lobatto in t, sigma and
    # 15 Gauss in x) that lies in a cell, against that cell's proved bound
    tg, sg, xg = PXF.egrid()
    qn = PXF.nodes(seed, tg, sg, xg)
    KJ = PXF.kdir_joint(qn); KB = PXF.kdir_bisect(qn); KW = PXF.kdir_joint(qn, sign=+1.0)
    cg = PXF.cell_grid(bx, tg, sg, xg)
    rJ = []; rB = []; rL = []; wrongsign = 0; hit = np.zeros(KJ.size, bool); ncell = 0
    for i, ix in enumerate(cg):
        if len(ix) == 0 or not ok[i]: continue
        ncell += 1; hit[ix] = True
        rJ.append(V['kdirL'][0][i] / KJ[ix]); rB.append(V['kdir'][0][i] / KB[ix]); rL.append(V['kdirL'][1][i] / KJ[ix])
        wrongsign += int(np.sum(KW[ix] > V['kdirL'][0][i]))
    rJ = np.concatenate(rJ); rB = np.concatenate(rB); rL = np.concatenate(rL)
    res['nodes'] = dict(grid='48 x 37 x 15 (levelM_dz 74)', cells_with_nodes=ncell, node_cell_pairs=int(rJ.size),
                        distinct_nodes=int(hit.sum()),
                        joint_up_over_float=[float(rJ.min()), float(np.median(rJ)), float(rJ.max())],
                        violations_joint=int(np.sum(rJ < 1)), lower_over_float_max=float(rL.max()),
                        lower_violations=int(np.sum(rL > 1)),
                        kdir_up_over_bisect=[float(rB.min()), float(np.median(rB)), float(rB.max())], violations_kdir=int(np.sum(rB < 1)),
                        wrong_sign_float_exceeds_bound_at=wrongsign)
    # points: thin enclosures at grid nodes (degenerate boxes) contain the evaluator's float (to its own 1e-12); the float
    # raised by 1e-7, and the wrong-sign variant, must lie outside them (negative controls)
    sel = np.nonzero(hit)[0]
    sel = sel[np.random.default_rng(100 * seed + ord(dom)).choice(len(sel), min(400, len(sel)), replace=False)]
    I, J, K = np.unravel_index(sel, (len(tg), len(sg), len(xg)))
    pts = np.stack([np.stack([tg[I], tg[I]], -1), np.stack([sg[J], sg[J]], -1), np.stack([xg[K], xg[K]], -1)], 1)
    KJs = KJ[sel]; KWs = KW[sel]
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, pts, 0)
    IL = item3L(F, Xt, Ut)
    up, lo = (np.ravel(np.broadcast_to(a, (len(pts),))) for a in IL['kdirL'])
    cont = (KJs <= up * (1 + 1e-12)) & (KJs >= lo * (1 - 1e-12))
    neg = (KJs * (1 + 1e-7) <= up) & (KJs * (1 + 1e-7) >= lo)
    res['points'] = dict(n=int(len(pts)), contained=int(cont.sum()), max_rel_width=float(np.max((up - lo) / up)),
                         max_rel_dev=float(np.max(np.abs(KJs / (0.5 * (up + lo)) - 1))),
                         neg_float_times_1p1e7_accepted=int(neg.sum()),
                         neg_wrong_sign_accepted=int(np.sum((KWs <= up * (1 + 1e-12)) & (KWs >= lo * (1 - 1e-12)))))
    res['total_s'] = time.time() - T0
    return res


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        print(json.dumps(selftest(), indent=1))
    elif sys.argv[1] == 'run':
        SEED, DOM = int(sys.argv[2]), sys.argv[3]
        ns = int(sys.argv[4]) if len(sys.argv) > 4 else 120
        r = run(SEED, DOM, ns)
        json.dump(r, open('kdirL_s%d_%s.json' % (SEED, DOM), 'w'), indent=1)
        print(json.dumps(r, indent=1))
