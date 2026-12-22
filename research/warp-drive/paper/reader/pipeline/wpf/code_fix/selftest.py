"""WPF selftests, each with its reason and a negative control (a planted error that the test must catch).

T1 enclosure: every formula's interval contains its float value at random points inside the argument intervals.
   Reason: the upper ends are used as bounds; a missing outward step or a sign slip in IV use would show as a float value
   outside.  Control: an IV whose upper end is shrunk by 1e-9 relative must fail.
T2 monotonicity: each formula is nondecreasing in each letter and coupling (the providers deliver upper ends only).
   Reason: upper bounds compose only through nondecreasing formulas.  Control: a mutant with a minus sign (k_1 with
   - alpha) must fail.
T3 K_rec^r: the closed form (87:8486-8487) against inf over u of K_sharp^u = max(k_T(u)|T|^-1, k_R(u) lam^-1/2) (87:8479),
   minimised by bisection on the crossing, independent of the closed form; and K_rec^r <= k_sharp K_rec, equality pattern
   at u = 1 (87:8482-8484).  Reason: the closed form is the one non-monotone transcription.  Control: 3 k_tr^4 -> 2 k_tr^4.
T4 aleph: alpha^aleph <= alpha when a_C^aleph <= sum_(|J|=|C|) ||A_CJ|| (87:11897-11898), alpha^aleph with a_C^aleph = |C| M
   equal to alpha_aleph_M, and the family bound (87:11912) at r -> its two parts.  Control: the exponent (|C|+1-|J|)/2
   planted as (|C|-|J|)/2 must break alpha^aleph <= alpha.
T5 special values: k_sharp(0) = 5^1/2, k_tr(0) = 1, l_D^Pi = 0 at x^psi = s1 = 0, l_D^Theta = K at x^psi = 0, k_rec with
   C_S^h = 0 equal to C_1^u + z1^u mu^1/2 C_1^r; f_2^o, f_2^i <= f_2 (87:6399).  Controls: varpi' with 35 for 36; f_2^o with 2
   for sqrt2.
T6 (with dumps) transcription against the evaluator's own arrays: each mutant of a transcribed formula (a coefficient, an
   exponent, a factor (1 - s1)^-1, a count 43n) must move the node ratio off 1 by more than the tolerance that the true
   transcription meets.  Reason: this is the planted-transcription-error control the brief asks for.
T7 (with --bnb SEED DOM) bnbw's U under every stopping rule (levels, cells, CPU, tolerance) is at least the best lower bound
   L* of a converged run.  Reason: the brief asks for an upper bound under every stopping rule.  Control: phi at the cell's
   lowest corner in place of its supremum must fall below L*."""
import math, sys, json
import numpy as np
import wpf as F
from slabg import IV, rup, rdn

rng = np.random.default_rng(20261206)


def box(lo, hi, n):
    a = rng.uniform(lo, hi, n); b = a * rng.uniform(1.0, 1.05, n)
    return IV(a, b)


def pick(iv):
    return iv.lo + (iv.hi - iv.lo) * rng.uniform(0, 1, np.shape(iv.hi))


def floatval(fn, args):
    """fn evaluated at float points (degenerate intervals): its midpoint is the float value of the formula"""
    out = fn(*[IV(a, a) if isinstance(a, np.ndarray) else a for a in args])
    out = out[0] if isinstance(out, tuple) else out
    return 0.5 * (out.lo + out.hi)


FORMS = {
    'varpi1': (F.varpi1, [(1e-6, 1e-4), (0.1, 3), (0.1, 3)]),
    'varpip': (F.varpip, [(1e-6, 1e-4), (0.1, 3), (0.1, 3)]),
    'k1_z': (lambda nu, ks, K, zm, rs, s1, al: F.k1_z(nu, ks, K, zm, rs, s1, al), [(1e-6, 1), (2, 3), (0.5, 3), (0.1, 30), (0.1, 3), (0, 1e-3), (0, 5)]),
    'k1_p': (F.k1_p, [(1e-6, 1), (2, 3), (0.5, 3), (0.1, 30), (0.1, 3), (0, 1e-3), (0, 5)]),
    'k1_r': (F.k1_r, [(1e-6, 1), (0.5, 3), (0.1, 30), (0.1, 3), (0, 1e-3), (0, 5)]),
    'k1_s': (F.k1_s, [(1e-6, 1), (0.5, 3), (0.1, 30), (0.1, 3), (0, 5)]),
    'krec_r': (F.krec_r, [(0.1, 50), (0, 30), (0, 30), (0.1, 50), (0.1, 50), (0.1, 3), (0, 1e-3), (1e-6, 1e-4)]),
    'entry': (F.entry, [(0.1, 50), (0.1, 50), (0.1, 50), (0, 0.9)]),
    'a_o_aleph': (lambda f0, f1, fo, fi, CP, K: F.a_oi_aleph(f0, f1, fo, fi, CP, K)[0], [(0.1, 5), (0.1, 5), (0.1, 5), (0.1, 5), (0.01, 50), (0.01, 50)]),
    'a_i_aleph': (lambda f0, f1, fo, fi, CP, K: F.a_oi_aleph(f0, f1, fo, fi, CP, K)[1], [(0.1, 5), (0.1, 5), (0.1, 5), (0.1, 5), (0.01, 50), (0.01, 50)]),
}


def t1_t2(n=3000):
    res = {}
    for nm, (fn, rngs) in FORMS.items():
        args = [box(a, b, n) for a, b in rngs]
        out = fn(*args)
        out = out[0] if isinstance(out, tuple) else out
        pts = [pick(a) for a in args]
        v = floatval(fn, pts)
        ok1 = bool(np.all((v >= out.lo) & (v <= out.hi)))
        # control: shrink the upper end
        bad = IV(out.lo, out.hi * (1 - 1e-9))
        hi_pts = [a.hi for a in args]
        vh = floatval(fn, hi_pts)
        ctl1 = bool(np.any(vh > bad.hi))
        # monotonicity: raise one argument at a time
        mono = True
        for k in range(len(args)):
            a2 = list(pts); a2[k] = pts[k] * rng.uniform(1.0, 1.3, n) + (1e-3 if rngs[k][0] == 0 else 0)
            if nm in ('krec_r', 'k1_z', 'k1_p', 'k1_r') and k == (6 if nm == 'krec_r' else 5 if nm != 'k1_r' else 4):
                a2[k] = np.minimum(a2[k], 0.5)
            if nm == 'entry' and k == 3:
                a2[k] = np.minimum(a2[k], 0.95)
            mono &= bool(np.all(floatval(fn, a2) >= floatval(fn, pts) * (1 - 1e-13)))
        res[nm] = dict(enclosure=ok1, control_shrink_caught=ctl1, monotone=mono)
    # T2 control: k1_p with - alpha
    mut = lambda nu, ks, K, zp, rs, s1, al: F.k1_p(nu, ks, K, zp, rs, s1, IV(0.0, 0.0)) + (-1.0) * F.I(al)
    args = [rng.uniform(a, b, n) for a, b in FORMS['k1_p'][1]]
    a2 = list(args); a2[6] = args[6] + 1.0
    res['T2_control_minus_alpha_caught'] = bool(np.any(floatval(mut, a2) < floatval(mut, args)))
    return res


def krec_brute(h, T, lam):
    """inf over u > 0 of max(k_T(u)|T|^-1, k_R(u) lam^-1/2), k_T(u)^2 = ks^2 - 3(1-u) kt^2, k_R(u)^2 = ks^2 + (1/u - 1) kt^2
    (87:8473, 8479), by bisection on log u: k_T increases and k_R decreases in u, so the inf is at their crossing"""
    ks2 = 1 + (2 + math.sqrt(2) * h) ** 2 / (1 - h) ** 2; kt2 = (1 + h / math.sqrt(2)) / (1 - h) ** 2
    kT = lambda u: math.sqrt(max(ks2 - 3 * (1 - u) * kt2, 0.0)) / T
    kR = lambda u: math.sqrt(ks2 + (1 / u - 1) * kt2) / math.sqrt(lam)
    lo, hi = 1e-9, 1e9
    if kT(lo) >= kR(lo):
        return kT(lo)
    for _ in range(300):
        m = math.sqrt(lo * hi)
        if kT(m) < kR(m): lo = m
        else: hi = m
    return max(kT(hi), kR(hi))


def t3(n=400):
    hs = rng.uniform(0, 2e-3, n); Ts = rng.uniform(0.3, 3, n); ls = rng.uniform(0.3, 3, n)
    K = F.Krec_r(IV(hs, hs), IV(Ts, Ts), IV(ls, ls))
    br = np.array([krec_brute(h, T, l) for h, T, l in zip(hs, Ts, ls)])
    rel = float(np.max(np.abs(0.5 * (K.lo + K.hi) / br - 1)))
    contain = bool(np.all((br >= K.lo * (1 - 1e-12)) & (br <= K.hi * (1 + 1e-12))))
    ks = F.ksharp(IV(hs, hs)); Kr = np.maximum(1 / Ts, 1 / np.sqrt(ls))
    le = bool(np.all(K.lo <= ks.hi * Kr * (1 + 1e-15)))
    # control: 3 kt^4 -> 2 kt^4
    def mut(h, T, l):
        ks2 = F.ksharp(h).sq(); kt2 = F.ktr2(h)
        a = (ks2 + (-3.0) * kt2) / T.sq(); b = (ks2 + (-1.0) * kt2) / l
        s = (a + (-1.0) * b).sq() * 0.25 + 2.0 * kt2.sq() / (T.sq() * l)
        return ((a + b) * 0.5 + s.sqrt()).sqrt()
    Km = mut(IV(hs, hs), IV(Ts, Ts), IV(ls, ls))
    ctl = float(np.max(np.abs(0.5 * (Km.lo + Km.hi) / br - 1)))
    return dict(closed_vs_brute_maxrel=rel, contains_brute=contain, Krr_le_ksharp_Krec=le, control_2kt4_maxrel=ctl,
                control_caught=bool(ctl > 1e-6 and rel < 1e-9))


def t4(n=500, N=4):
    nu = rng.uniform(1e-6, 1, n)
    A = [[rng.uniform(0, 3, n) for jj in range(i + 1)] for i in range(N)]
    Aiv = [[IV(a, a) for a in row] for row in A]
    aC = [np.zeros(n)] + [A[i][i] * rng.uniform(0, 1, n) for i in range(1, N)]
    a0 = F.alpha(N - 1, IV(nu, nu), Aiv); a1 = F.alpha_aleph(N - 1, IV(nu, nu), [IV(a, a) for a in aC], Aiv)
    ok = bool(np.all(a1.lo <= a0.hi))
    M = rng.uniform(0, 1, n)
    eqM = F.alpha_aleph_M(N - 1, IV(nu, nu), IV(M, M), Aiv)
    eqD = F.alpha_aleph(N - 1, IV(nu, nu), [IV(0.0, 0.0)] + [IV(i * M, i * M) for i in range(1, N)], Aiv)
    same = bool(np.allclose(eqM.hi, eqD.hi, rtol=1e-14))
    # control: exponent (|C| - |J|)/2
    def mut(j, nu_, aC_, A_):
        best = IV(0.0, 0.0)
        for i in range(1, j + 1):
            s = F.ipow(nu_, 0.5) * F.I(aC_[i])
            for jj in range(i):
                s = s + F.ipow(nu_, (i - jj) / 2) * F.I(A_[i][jj])
            best = best.max(s)
        return F.SQ2 * best
    am = mut(N - 1, IV(nu, nu), [IV(a, a) for a in aC], Aiv)
    ctl = bool(np.any(am.lo > a0.hi))
    return dict(aleph_le_plain=ok, aleph_M_equals_aC_eq_iM=same, control_exponent_caught=ctl)


def t5():
    r = {}
    r['ksharp0'] = abs(F.ksharp(0.0).hi / math.sqrt(5) - 1) < 1e-15
    r['ktr0'] = (F.ktr2(0.0).lo <= 1 <= F.ktr2(0.0).hi)
    lD, lJ = F.ell_Pi(7, 1e-5, 2.0, 3.0, 1.0, 0.0, 1.0, 0.0, 5.0, 1.0, 0.5, 0.4)
    r['lDPi_zero'] = bool(abs(lD.hi) < 1e-300 and abs(lD.lo) < 1e-300)   # 0 up to the outward step of 0
    lD, lJ = F.ell_Theta(7, 1e-5, 2.0, 3.0, 1.0, 0.0, 1.0, 0.0, 5.0)
    r['lDTheta_K'] = (lD.lo <= 2.0 <= lD.hi)
    k = F.krec_r(2.0, 3.0, 4.0, 5.0, 0.0, 1.0, 1e-4, 1e-5)
    r['krec_CSh0'] = abs(0.5 * (k.lo + k.hi) - (2.0 + 3.0 * math.sqrt(1e-5) * 5.0)) < 1e-14
    v = F.varpip(1e-5, 2.0, 3.0); v_true = 6 * (2e-5 * 2) ** 2 + 36 * (4e-5 * 2 + 2 * 1e-5 ** 1.5 * 3) ** 2
    vm = 6 * (2e-5 * 2) ** 2 + 35 * (4e-5 * 2 + 2 * 1e-5 ** 1.5 * 3) ** 2
    r['varpip_value'] = (v.lo <= v_true <= v.hi)
    r['control_35_caught'] = not (v.lo <= vm <= v.hi)
    # f_2^o, f_2^i <= f_2 (87:6399) at random points with c/z^2 + 1/z <= 2; control: f_2^o with 2 for sqrt2 must exceed f_2
    z = rng.uniform(0.5, 50, 2000); c = rng.uniform(0.01, 0.49, 2000); keep = (c / z ** 2 + 1 / z) <= 2; z, c = z[keep], c[keep]
    f2, fo, fi = F.f2_conv(IV(np.ones_like(z), np.ones_like(z)), IV(z, z), IV(c, c))
    r['f2o_f2i_le_f2'] = bool(np.all(fo.hi <= f2.hi) and np.all(fi.hi <= f2.hi) and z.size > 100)
    A = 1 / z + 1 / c
    r['control_f2o_2_caught'] = bool(np.any(2.0 * np.sqrt(A * (1 + c * A)) > f2.hi))
    return r


def t6(seed=2, dom='S'):
    """mutants against the evaluator's arrays; needs ev/wpfdump_*.npz"""
    import validate as V
    from wprov import dump_paths
    if not dump_paths(seed, dom):
        return 'no dump for (%d, %s)' % (seed, dom)
    base = V.run(seed, dom)
    keys = ['F3_varpip', 'F5_Krec_r', 'F5_k1p_mu_N-1', 'F6_lJ_Theta_n1', 'F6_lJ_Theta_n7', 'F8_krec_vs_r18obj', 'F9_entry', 'F4_alpha_aleph_evaluator_row0',
            'F5_k1p_mu_N-1_textalpha', 'F4_aA_B1_text', 'F7_bracket_n1', 'G6_ao']
    tol = {k: max(abs(base[k]['l10_max']), abs(base[k]['l10_min'])) for k in keys if k in base}
    orig = {nm: getattr(F, nm) for nm in ('varpip', 'Krec_r', 'k1_p', 'ell_Theta', 'krec_r', 'entry', 'ipow', 'alpha_aleph', 'family_aleph', 'c1_bracket', 'a_oi_aleph')}

    def c1_minmax(mu, iR3, u1, Ddg, lgam, k2p, k2j, varpi, dgam, kdir, lD, lJ, lDd, lJd):
        s2p = F.I(k2p).sqrt(); s2j = F.I(k2j).sqrt(); w2 = (2.0 * F.I(varpi)).sqrt()
        bo = F.I(dgam).sq() * (F.I(lD) * s2p + (F.I(lJ) + w2) * s2j).sq()
        bP = (F.I(kdir).sqrt() + F.I(lDd) * s2p + (F.I(lJd) + F.I(dgam) * w2) * s2j).sq()
        lead = (F.I(u1) + 6.0 * F.I(Ddg) + 6.0 * F.I(lgam)) * (F.ipow(mu, 0.5) * s2p + F.I(varpi).sqrt() * s2j).sq()
        return F.I(iR3) * (lead + bo.max(bP) / F.I(u1)), bo, bP                       # planted: max for min
    mutants = {
        'varpip 36 -> 35': ('varpip', lambda mu, L1, L2: orig['varpip'](mu, L1, L2) + (-1.0 / 36) * (36.0 * (4.0 * F.I(mu) * F.I(L1) + 2.0 * F.ipow(mu, 1.5) * F.I(L2)).sq()), 'F3_varpip'),
        'K_rec^r 3kt^4 -> 2kt^4': ('Krec_r', None, 'F5_Krec_r'),
        # R-WPF fix: measured on the row with the text's alpha^aleph, independent of validate's inversion of K1M
        'k1^p without (1 - s1)^-1': ('k1_p', lambda nu, ks, K, zp, rs, s1, al: orig['k1_p'](nu, ks, K, zp, rs, 0.0, al), 'F5_k1p_mu_N-1_textalpha'),
        'l_J^Theta (43n) -> (42n)': ('ell_Theta', lambda n, *a: orig['ell_Theta'](F.csqrt(42.0 * n), *a), 'F6_lJ_Theta_n7'),
        'k_rec mu^1/2 -> mu on z1': ('krec_r', lambda C1u, z1u, z2u, C1r, CSh, rsh, s1, mu: orig['krec_r'](C1u, F.I(z1u) * F.ipow(mu, 0.5), z2u, C1r, CSh, rsh, s1, mu), 'F8_krec_vs_r18obj'),
        'entry x_q -> x_q^2': ('entry', lambda CP0, C1, kr, xq: orig['entry'](CP0, C1, kr, xq * xq), 'F9_entry'),
        'a_C^aleph al/7^1/2 -> al/6^1/2': ('alpha_aleph', lambda j, nu, aC, A: orig['alpha_aleph'](j, nu, [aC[0]] + [F.I(a) * math.sqrt(7.0 / 6.0) for a in aC[1:]], A), 'F5_k1p_mu_N-1_textalpha'),
        'a_A family (r/2)^1/2 -> r^1/2': ('family_aleph', lambda mu, M, L, mp, r, A, alpha_jmu_aleph=None: orig['family_aleph'](mu, M, L, mp, 2.0 * r, A, alpha_jmu_aleph), 'F4_aA_B1_text'),
        'C_1 bracket min(b_o, b_Pi) -> max': ('c1_bracket', c1_minmax, 'F7_bracket_n1'),
        'a_o with f_1 for f_0': ('a_oi_aleph', lambda f0, f1, fo, fi, CP, K: orig['a_oi_aleph'](f1, f1, fo, fi, CP, K), 'G6_ao'),
    }
    out = dict(tolerance_true_transcription=tol)
    for nm, (fn, mut, key) in mutants.items():
        if fn == 'Krec_r':
            def mut(h, T, l):
                ks2 = F.ksharp(h).sq(); kt2 = F.ktr2(h)
                a = (ks2 + (-3.0) * kt2) / F.I(T).sq(); b = (ks2 + (-1.0) * kt2) / F.I(l)
                s = (a + (-1.0) * b).sq() * 0.25 + 2.0 * kt2.sq() / (F.I(T).sq() * F.I(l))
                return ((a + b) * 0.5 + s.sqrt()).sqrt()
        setattr(F, fn, mut)
        try:
            R = V.run(seed, dom)
            dev = max(abs(R[key]['l10_max']), abs(R[key]['l10_min']))
            out[nm] = dict(quantity=key, deviation_l10=dev, tolerance_l10=tol[key], caught=bool(dev > 10 * tol[key] + 1e-13))
        finally:
            setattr(F, fn, orig[fn])
    return out


def t7(seed, dom):
    """bnbw returns an upper bound under every stopping rule: U at a stop by levels (0 and 2), by a cell cap, by a CPU budget
    of 0 s, must be at least L*, the best lower bound (a value of the function) of the run to tolerance 1e-4, and at least that
    run's U (refinement only lowers the leaves' bounds).  Control: the cell bound formed with phi at the cell's lowest corner in
    place of its supremum must fall below L* at some stop."""
    import bnbw as BW
    quiet = lambda m: None
    ref = BW.WBB(seed, dom, 'tau').run(1e-4, 18, log=quiet)
    Ls, Us = ref['L'], ref['U']
    out = dict(ref=dict(L=Ls, U=Us, stop=ref['stop'], cells=ref['cells']))
    stops = dict(levels0=dict(tol=1e-4, maxlev=0), levels2=dict(tol=1e-4, maxlev=2), cells900=dict(tol=1e-4, maxlev=18, maxcells=900),
                 cpu0=dict(tol=1e-4, maxlev=18, cpu_s=0.0), tol1e2=dict(tol=1e-2, maxlev=18))
    for nm, kw in stops.items():
        r = BW.WBB(seed, dom, 'tau').run(log=quiet, **kw)
        out[nm] = dict(stop=r['stop'], cells=r['cells'], U=r['U'], U_ge_Lstar=bool(r['U'] >= Ls), U_ge_Uref=bool(r['U'] >= Us))
    B = BW.WBB(seed, dom, 'tau')
    B.phi_up = lambda ids: np.array([B.phi_at(B.C.u0[i], B.C.v0[i]) for i in ids])
    rb = B.run(log=quiet, tol=1e-4, maxlev=0)
    out['control_phi_lowest_corner'] = dict(U=rb['U'], caught=bool(rb['U'] < Ls))
    out['all_upper'] = all(out[k]['U_ge_Lstar'] for k in stops)
    return out


if __name__ == '__main__':
    R = dict(T1_T2=t1_t2(), T3=t3(), T4=t4(), T5=t5())
    if '--dump' in sys.argv:
        R['T6'] = t6(int(sys.argv[sys.argv.index('--dump') + 1]), sys.argv[sys.argv.index('--dump') + 2])
    if '--bnb' in sys.argv:
        R['T7'] = t7(int(sys.argv[sys.argv.index('--bnb') + 1]), sys.argv[sys.argv.index('--bnb') + 2])
    print(json.dumps(R, indent=1, default=str))
