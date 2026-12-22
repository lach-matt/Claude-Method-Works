"""WPE-K step 2: node-type rate programs whose constraint set is chosen so that admissibility holds between the nodes
(FLOAT: the constraint data are the evaluator's node values and the stub's interpolants; the PL rates themselves are exact
rationals of the LP's floats).

usage: cand.py CASE SPEC [SPEC ...]      SPEC = <points>[@<margin>][+ch<eps>][~k<knots>][^kap<k>,<k'>]
  points:  R1      the nodes of D^kappa with the evaluator's ray data ar0 (WPE's R1: reproduces r1/phi_<case>_t.npz exactly)
           V       the vertices of the arrangement of the grid lines (u = u_i, v = v_j, and u = u* where the grid stops short)
                   and the knot lines (tau1 = a knot of a_o or u*, tau2 = a knot of a_i), inside D^kappa: the nodes, every point
                   where tau1 or tau2 crosses a knot on a grid line, every crossing of two knot lines, and the boundary points
           L<s>    a s x s lattice per grid rectangle and the strip (R1m's points, no margin unless @)
           VL<s>   V and L<s> together
  @m       the ray points multiplied by m (lambda <= 1/m at every constraint point)
  +ch<e>   smoothness rows: every interior knot of a_i at least (1 - e) x the chord of its two neighbours (no sawtooth deeper
           than e); +cho<e> the same on a_o as well
  ~k<n>    knots: 'n' the evaluator's nodes (default); 'm' the nodes and the midpoints; 'c' the nodes and, for a_i, the tau2-values
           v_j + kap (u_N + 10) of the last u node (where R1's binding constraints read), for a_o, u_i + kap' (v* - 1/2)
  ^kap<k>,<k'>  kappa, kappa' (default the evaluator's 1/100, 1/100): the domain D^kappa, tau and the tilt all move with it
  !t       the tangent cuts of wk.rays_cuts in place of the polygons: a relaxation (lower bound), much tighter than !o
  !k       Kelley's cutting planes on '!t' (rounds at the points where the rates violate admissibility): the bound rises to the
           exact optimum of the pointwise program at these points, a floor for every cover (Prop. 6 in WPE-K.md)
  !o       the OUTER polygons (wk.outer_vertices) in place of the inner ones: a relaxation, whose value is a lower bound on Phi for
           every rate on these knots that passes R2 on any cover (lem. in WPE-K.md); its rates are not admissible
Writes r/cand_<case>_<SPEC>.npz (ko, ao, ki, ai: the rates that enter phi for the chosen pair; hat = (1 - t) x those),
r/phi_<case>_<SPEC>.npz (the WPE_PHI format, every pair with the same hat rates), and a line in out/cand.tsv."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
import re
KEL_ROUNDS = 8


def parse(spec):
    m = re.match(r'^(R1|V|L\d+|VL\d+)(@[0-9.]+)?(\+cho?[0-9.]+)?(~k[nmc])?(\^kap[0-9./]+,[0-9./]+)?(![otk])?$', spec)
    assert m, spec
    pts, mg, ch, kn, kp, ou = m.groups()
    margin = float(mg[1:]) if mg else 1.0
    smooth = None
    if ch:
        smooth = ('cho' if ch.startswith('+cho') else 'chord', float(ch[4:] if ch.startswith('+cho') else ch[3:]))
    knots = kn[2] if kn else 'n'
    kap = kapp = None
    if kp:
        a, b = kp[4:].split(','); kap, kapp = float(Fr(a)), float(Fr(b))
    return pts, margin, smooth, knots, kap, kapp, {None: 'inner', '!o': 'outer', '!t': 'tangent', '!k': 'kelley'}[ou]


def make_knots(Z, how, kap, kapp):
    uu, vv = Z['uu'], Z['vv']
    if how == 'n':
        return uu.copy(), vv.copy()
    if how == 'm':
        return np.sort(np.concatenate([uu, 0.5 * (uu[1:] + uu[:-1])])), np.sort(np.concatenate([vv, 0.5 * (vv[1:] + vv[:-1])]))
    if how == 'c':
        ki = np.unique(np.concatenate([vv, np.minimum(vv + kap * (uu[-1] + 10), VSTAR)]))
        ko = np.unique(np.concatenate([uu, np.minimum(uu + kapp * (VSTAR - 0.5), uu[-1])]))
        ki = ki[np.concatenate([[True], np.diff(ki) > 1e-9])]; ko = ko[np.concatenate([[True], np.diff(ko) > 1e-9])]
        return ko, ki
    raise ValueError(how)


def vertices(Z, ko, ki, kap, kapp, tol=1e-12):
    """the vertices of the arrangement of grid lines and knot lines in D^kappa (u, v arrays)"""
    uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0])
    ug = list(uu) + ([ust] if ust > uu[-1] + 1e-12 else [])
    t1k = list(ko) + ([ust] if ust > ko[-1] + 1e-12 else [])
    t2k = list(ki)
    P = []
    for u in ug:
        for v in vv: P.append((u, v))
        for t in t2k: P.append((u, t - kap * (u + 10)))
        for t in t1k: P.append((u, (t - u) / kapp + 0.5))
    for v in vv:
        for t in t1k: P.append((t - kapp * (v - 0.5), v))
        for t in t2k: P.append(((t - v) / kap - 10, v))
    det = 1 - kap * kapp
    for a in t1k:
        for b in t2k:
            # u + kapp (v - 1/2) = a, v + kap (u + 10) = b  =>  v (1 - kap kapp) = b - kap (a + 10) - kap kapp / 2
            v = (b - kap * (a + 10) - kap * kapp * 0.5) / det
            u = a - kapp * (v - 0.5)
            P.append((u, v))
    P = np.array(P)
    u, v = P[:, 0], P[:, 1]
    t1 = u + kapp * (v - 0.5); t2 = v + kap * (u + 10)
    ok = (u >= -10 - tol) & (u <= ust + tol) & (v >= 0.5 - tol) & (v <= VSTAR + tol) & (t1 <= ust + tol) & (t2 <= VSTAR + tol)
    P = P[ok]
    P[:, 0] = np.clip(P[:, 0], -10, ust); P[:, 1] = np.clip(P[:, 1], 0.5, VSTAR)
    P = np.unique(np.round(P, 13), axis=0)
    return P[:, 0], P[:, 1]


def lattice_pts(Z, SUB, kap, kapp):
    uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0])
    us = np.unique(np.concatenate([uu[i] + (uu[i + 1] - uu[i]) * np.arange(SUB) / SUB for i in range(len(uu) - 1)] + [uu[-1:]]))
    if ust > uu[-1] + 1e-12:
        h = (uu[-1] - uu[-2]) / SUB; us = np.concatenate([us, np.arange(uu[-1] + h, ust + 1e-12, h), [ust]])
    vs = np.unique(np.concatenate([vv[j] + (vv[j + 1] - vv[j]) * np.arange(SUB) / SUB for j in range(len(vv) - 1)] + [vv[-1:]]))
    U, V = np.meshgrid(np.unique(us), vs, indexing='ij'); U = U.ravel(); V = V.ravel()
    t1 = U + kapp * (V - 0.5); t2 = V + kap * (U + 10)
    ins = (t1 <= ust + 1e-12) & (t2 <= VSTAR + 1e-12)
    return U[ins], V[ins]


def build(case, spec, Z=None, P=None, write=True, verbose=True):
    t0 = time.process_time()
    Z = load(case) if Z is None else Z
    pts, margin, smooth, knots, kap, kapp, poly = parse(spec)
    kap = float(Z['KAP'][0]) if kap is None else kap; kapp = kap if kapp is None else kapp
    uu, vv = Z['uu'], Z['vv']; ust = float(Z['ust'][0]); N = Z['C'].shape[0] - 1
    t1, t2 = Z['t1'], Z['t2']
    ko, ki = make_knots(Z, knots, kap, kapp)
    if pts == 'R1':
        U2, V2 = np.meshgrid(uu, vv, indexing='ij')
        ins = (U2 + kapp * (V2 - 0.5) <= ust + 1e-12) & (V2 + kap * (U2 + 10) <= VSTAR + 1e-12)
        I, J = np.nonzero(ins); pu, pv = uu[I], vv[J]; ar = Z['ar0'][:, I, J]
    else:
        if P is None:
            P, _ = provider(case, Z=Z)
        CUTS = []
        def rays(key, pu, pv):
            # the ray points depend on the points only (not on the rates, knots or margin): cached per point set
            fn = '%s/r/rays_%s_%s_k%s%s.npz' % (W, case, key, ('%.6g_%.6g' % (kap, kapp)), '_cuts' if poly in ('tangent', 'kelley') else '')
            if os.path.exists(fn):
                d = np.load(fn)
                if len(d['pu']) == len(pu) and np.array_equal(d['pu'], pu) and np.array_equal(d['pv'], pv):
                    if poly in ('tangent', 'kelley'):
                        CUTS.append(d['cuts'])
                    return d['ar']
            if poly in ('tangent', 'kelley'):
                ar, cu = ray_points_cuts(P, pu, pv, N, MU_EXACT[case], Z['RTS'])
                np.savez(fn, pu=pu, pv=pv, ar=ar, cuts=cu); CUTS.append(cu)
            else:
                ar = ray_points(P, pu, pv, N, MU_EXACT[case], Z['RTS'])
                np.savez(fn, pu=pu, pv=pv, ar=ar)
            return ar
        kk = '' if knots == 'n' else knots
        if pts.startswith('VL'):
            a, b = vertices(Z, ko, ki, kap, kapp); c, d = lattice_pts(Z, int(pts[2:]), kap, kapp)
            ar = np.concatenate([rays('V' + kk, a, b), rays(pts[1:], c, d)], 1); pu = np.concatenate([a, c]); pv = np.concatenate([b, d])
        elif pts == 'V':
            pu, pv = vertices(Z, ko, ki, kap, kapp); ar = rays('V' + kk, pu, pv)
        else:
            pu, pv = lattice_pts(Z, int(pts[1:]), kap, kapp); ar = rays(pts, pu, pv)
    t_ray = time.process_time() - t0
    co = int_weights(ko, -10.0, float(uu[-1])) / (1 - t1); ci = int_weights(ki, 0.5, VSTAR) / (1 - t2)
    cuts = np.concatenate(CUTS, 1) if (pts != 'R1' and poly in ('tangent', 'kelley')) else None
    kel = None
    if poly == 'kelley':
        # WPE-K: Kelley's cutting planes on the pointwise program: round 0 is '!t'; each round adds, at every point where the
        # rates' own pair (A_o, A_i) violates admissibility, the cut there.  Every LP is a relaxation (its value a lower bound
        # on Phi for every rate on these knots admissible at these points, hence -- cells imply points -- for every rate on
        # these knots that passes R2 on any cover); the bound rises to the program's exact optimum.
        kel = []; extra = [[] for _ in range(len(pu))]
        t1p = pu + kapp * (pv - 0.5); t2p = pv + kap * (pu + 10)
        for rnd in range(KEL_ROUNDS + 1):
            K = max(len(e) for e in extra); cc = cuts
            if K:
                add = np.zeros((K, len(pu), 3))
                for l, e in enumerate(extra):
                    for q, c in enumerate(e):
                        add[q, l] = c
                cc = np.concatenate([cuts, add], 0)
            eo, ei, nr, res = lp_points(ar, Z['RTS'], pu, pv, ko, ki, kap, kapp, co, ci, margin=margin, smooth=smooth, poly='tangent', cuts=cc)
            lamp, cup = point_cuts_at(P, pu, pv, N, MU_EXACT[case], pl_eval(ko, eo, t1p), pl_eval(ki, ei, t2p), kap, kapp)
            bad = np.nonzero(lamp > 1 + 1e-9)[0]
            kel.append(dict(round=rnd, bound=float(res.fun), lam_max=float(lamp.max()), n_viol=int(len(bad)), rows=int(nr)))
            if verbose:
                print('   kelley r%d rows %d | LP bound %.5f | max lam at the points %.6f, %d > 1' % (rnd, nr, res.fun, lamp.max(), len(bad)), flush=True)
            if lamp.max() <= 1 + 2e-4 or rnd == KEL_ROUNDS:
                break
            for l in bad:
                extra[l].append(cup[l])
        # negative control: any rate on these knots with objective below the bound is inadmissible at some point; the final
        # rates scaled to 0.999 x bound / objective must fail
        obj = float(np.dot(co, eo) + np.dot(ci, ei)); f = 0.999 * kel[-1]['bound'] / obj
        lamn, _ = point_cuts_at(P, pu, pv, N, MU_EXACT[case], f * pl_eval(ko, eo, t1p), f * pl_eval(ki, ei, t2p), kap, kapp)
        kel.append(dict(negctl_scale=f, negctl_lam_max=float(lamn.max()), negctl_fail=int(np.sum(lamn > 1)), obj=obj))
        if verbose:
            print('   kelley negative control: rates x %.6f (objective 0.999 x bound): max lam %.6f, %d points > 1 (%s)' % (
                f, lamn.max(), int(np.sum(lamn > 1)), 'PASS' if lamn.max() > 1 else 'FAIL'), flush=True)
    else:
        eo, ei, nr, res = lp_points(ar, Z['RTS'], pu, pv, ko, ki, kap, kapp, co, ci, margin=margin, smooth=smooth, poly=poly, cuts=cuts)
    ao, ai = eo / (1 - t1), ei / (1 - t2)
    L, lmax, ins = node_lam(Z, ko, ao, ki, ai, kap, kapp)
    pe = phi_ends(Z, ko, ao, ki, ai)
    rec = dict(case=case, spec=spec, n_points=int(len(pu)), n_rows=int(nr), n_knots=[len(ko), len(ki)], kap=kap, kapp=kapp, margin=margin,
               node_lam=lmax, Phi_o_end=pe[0], Phi_i_end=pe[1], Phi_sum=pe[0] + pe[1], lp_obj=float(res.fun),
               ai_locmin=int(np.sum((ai[1:-1] < ai[:-2]) & (ai[1:-1] < ai[2:]))), ao_locmin=int(np.sum((ao[1:-1] < ao[:-2]) & (ao[1:-1] < ao[2:]))),
               cpu_ray=t_ray, cpu=time.process_time() - t0, kelley=kel)
    if write:
        tagf = spec.replace('/', '_')
        np.savez('%s/r/cand_%s_%s.npz' % (W, case, tagf), ko=ko, ao=ao, ki=ki, ai=ai, pu=pu, pv=pv, kap=kap, kapp=kapp)
        phi_file(case, ko, ao, ki, ai, '%s/r/phi_%s_%s.npz' % (W, case, tagf))
        with open(W + '/out/cand.tsv', 'a') as f:
            f.write('\t'.join(str(rec[k]) for k in ('case', 'spec', 'n_points', 'n_rows', 'n_knots', 'kap', 'kapp', 'margin', 'node_lam', 'Phi_o_end', 'Phi_i_end', 'Phi_sum', 'ai_locmin', 'cpu')) + '\n')
    if verbose:
        print('%s %-14s pts %6d rows %7d knots %s kap %.4g/%.4g | node lam %.6f | Phi ends %.4f + %.4f = %.4f | a_i strict loc.min %d | cpu %.1f (rays %.1f) VmHWM %d' % (
            case, spec, rec['n_points'], nr, rec['n_knots'], kap, kapp, lmax, pe[0], pe[1], pe[0] + pe[1], rec['ai_locmin'], rec['cpu'], t_ray, hwm()), flush=True)
    return rec, (ko, ao, ki, ai)


if __name__ == '__main__':
    case = sys.argv[1]
    Z = load(case); P, _ = provider(case, Z=Z)
    for spec in sys.argv[2:]:
        build(case, spec, Z=Z, P=P)
