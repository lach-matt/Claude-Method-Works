#!/usr/bin/env python3
"""Selftests of h.py, with negative controls: a planted inversion of a rounding direction, a dropped term and a
wrong row must each be caught. The float reference ref_row is a literal transcription of levelM_dz.py 2566-2586."""
import copy, math, sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

import h

LN = math.log(10)
FAIL = []


def check(name, cond, detail=''):
    print('%-4s %s %s' % ('ok' if cond else 'FAIL', name, detail))
    if not cond:
        FAIL.append(name)


def logadd(a, b):
    m = max(a, b)
    return m + math.log1p(math.exp(-abs(a - b)))


def ref_row(p):
    """levelM_dz.py 2566-2586 (read), the route 's' row, in floats: returns log10 f, log10 rho, by, log10 eta0."""
    t1, t2, r, s1, sp, cr = p['vartheta1'], p['vartheta2'], p['r'], p['s1'], p['sp'], p['c_r']
    lSF, lSM, lsupW = math.log(p['S_F']), math.log(p['S_M']), math.log(p['W'])
    conv_s, cvr, eMc = p['C_f'], p['C_rho_eps'], p['c_epsM']
    R0, rM0, Rrho, rMr = p['R_0'], p['r_M0'], p['R_rho'], p['r_Mrho']
    lrs_, les_ = math.log(4 * p['s_rho']), math.log(4 * p['s_eta0'])
    eta_ = 1 - max(t1, t2) - r
    Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5); Ka_ = eta_ ** -0.5 + 1 / eta_
    lclose = math.log(0.1 / Kc_) - logadd(lSF, lSM)
    leps_s = math.log(s1 / (4 * Ka_)) - lsupW + math.log(1 + math.sqrt(0.9))
    leps = min(lclose, leps_s)
    eta0 = min(0.5 * s1, (r / 2) / (R0 + rM0), s1 / math.exp(les_))
    rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - lrs_
    lf_ = math.log(sp) + leps - math.log(conv_s)
    rt1 = math.log(1 - sp) + leps - math.log(cr * cvr + eMc * eta0)
    lr_ = min(rt1, rt2, rt3); by = min(range(3), key=lambda k: (rt1, rt2, rt3)[k])
    return lf_ / LN, lr_ / LN, by, math.log10(eta0), (lclose - leps_s) / LN


# a synthetic row near (1, D_A)'s rule row (the record's magnitudes; the numbers are test data, not readings)
BASE = dict(theta=0.6875, mu=1e-5, vartheta1=0.0056125759640832925, vartheta2=0.03, s_flat=3e-4, r=0.001, sp=0.99,
            c_r=1.0, x_z=0.2, s1=1.1636e-4, cK=0.001875, s_theta=2.2499683598199398e-4, K3=2749.6474763450733,
            S_F=2.7e13, S_M=4.39e13, W=1.98e11, C_f=0.7e0, C_rho_eps=40.0, c_epsM=1.2e8,
            R_rho=1.7e15, r_Mrho=2.0e14, R_0=1.1e14, r_M0=1.3e14, s_rho=1.6e9, s_eta0=2.0e12)


def case_of(rows, label='FLOAT', T5='form', allow_cr=False, elements=None, pick='rule'):
    obj = dict(schema='WPH/1', default_label=label, T5=T5, allow_cr=allow_cr, pick=pick,
               rows=[dict(id='r%d' % k, **r) for k, r in enumerate(rows)])
    if elements:
        obj['elements'] = elements
    return h.load_case(obj)


def check_rule(res, kr):
    """Independent check of a rule row: no row has a larger min(f, rho), and no earlier row an equal one."""
    keys = [min(c['f'].lo, c['rho'].lo) for c in res]
    m = max(keys)
    return keys[kr] == m and all(keys[k] < m for k in range(kr))


def primitives(tag):
    """Containment of the rounding primitives: returns the list of violations (empty when correct)."""
    bad = []
    qs = [Fr(1, 3) * Fr(10) ** -20, Fr(2, 7) * 10 ** 13, Fr(-5, 11) * Fr(10) ** -7, Fr(1, 3) + Fr(1, 2 ** 400)]
    for q in qs:
        lo, hi = h._rnd(q, False), h._rnd(q, True)
        if not (lo <= q <= hi):
            bad.append('rnd %s' % float(q))
    try:
        x = h.I(1) / h.I(3)
        if not (x.lo <= Fr(1, 3) <= x.hi):
            bad.append('div')
        y = h.I(Fr(2, 3)) * h.I(Fr(5, 7)) + h.I(Fr(1, 9))
        if not (y.lo <= Fr(2, 3) * Fr(5, 7) + Fr(1, 9) <= y.hi):
            bad.append('mul/add')
    except ValueError as e:
        bad.append('empty interval (%s)' % e)
    lo, hi = h.exp_bounds(Fr(37, 5))
    if not (float(lo) <= math.exp(7.4) * (1 + 1e-15) and float(hi) >= math.exp(7.4) * (1 - 1e-15) and lo <= hi):
        bad.append('exp')
    return bad


def chain_containment(prec):
    """Chain at a coarse precision against a 60-digit decimal reference from the same rational inputs."""
    old = h.PREC
    h.PREC = prec
    try:
        c = case_of([BASE])
        r = h.chain(c['rows'][0], c['policy'])
        getcontext().prec = 60
        D = lambda x: Decimal(x.numerator) / Decimal(x.denominator)
        q = {k: D(v.lo) for k, v in c['rows'][0]['q'].items()}
        eta = 1 - max(q['vartheta1'], q['vartheta2']) - q['r']
        ih = 1 / eta.sqrt()
        Kc = 4 * (1 / eta) * ih * (1 + ih)
        Ka = ih + 1 / eta
        ecl = Decimal('0.1') / (Kc * (q['S_F'] + q['S_M']))
        es = q['s1'] * (1 + Decimal('0.9').sqrt()) / (4 * Ka * q['W'])
        ok = r['eps_cl'].lo <= Fr(ecl) * (1 + Fr(1, 10 ** 50)) and Fr(ecl) * (1 - Fr(1, 10 ** 50)) <= r['eps_cl'].hi and \
            r['eps_s'].lo <= Fr(es) * (1 + Fr(1, 10 ** 50)) and Fr(es) * (1 - Fr(1, 10 ** 50)) <= r['eps_s'].hi
        # the reference must lie strictly inside by more than its own error: compare the gaps
        gap = min(Fr(ecl) - r['eps_cl'].lo, r['eps_cl'].hi - Fr(ecl), Fr(es) - r['eps_s'].lo, r['eps_s'].hi - Fr(es))
        return ok and gap > 0, gap
    except ValueError as e:
        return False, str(e)
    finally:
        h.PREC = old


def main():
    # 1. primitives
    check('rounding primitives contain their arguments', not primitives('plain'), str(primitives('plain')))
    ok, gap = chain_containment(24)
    check('chain at 24 bits contains the 60-digit reference (eps_cl, eps_*)', ok, 'gap %s' % (float(gap) if not isinstance(gap, str) else gap))
    s2lo, s2hi = h._sqrt_down(Fr(2)), h._sqrt_up(Fr(2))
    check('sqrt(2) enclosure', s2lo * s2lo <= 2 <= s2hi * s2hi and s2hi - s2lo < Fr(1, 2 ** 300))
    for n in (-2062, -2470, 0, 1, 1999):
        lo, hi = h.pow10_bounds(n)
        if n % 100 == 0:
            check('10^(%d/100) exact' % n, lo == hi == Fr(10) ** (n // 100) and h.floor_100log10(lo) == n)
        else:
            check('10^(%d/100) enclosure' % n, lo < hi and h.floor_100log10(lo) == n - 1 and h.floor_100log10(hi) == n)
    check('floor_100log10(10^-20) = -2000', h.floor_100log10(Fr(1, 10 ** 20)) == -2000)
    check('floor_100log10(10^-20 (1 - 10^-30)) = -2001', h.floor_100log10(Fr(10 ** 30 - 1, 10 ** 50)) == -2001)
    # the tolerance of R-PREFLIGHT's fl2 against the exact floor: a value 5e-12 decades below the grid point -20.62
    lo, hi = h.pow10_bounds(-2062)
    q = lo * (1 - Fr(115, 10 ** 13))             # log10 q = -20.62 - 5.0e-12 (to 1e-13)
    v = h.l10(q)
    fl2_tol = math.floor(100 * v + 1e-9) / 100
    check('exact floor -20.63 where fl2(v) = floor(100v + 1e-9)/100 gives %.2f (v = %.15f)' % (fl2_tol, v),
          h.floor_100log10(q) == -2063 and abs(fl2_tol + 20.62) < 1e-12)
    d = h.round_down_dec(Fr(1, 3), 5)
    check('round_down_dec(1/3, 5) = 0.33333', d == Fr(33333, 100000))

    # 2. the chain against the evaluator's formulas in floats, with each of the three terms of eta0 binding
    rows = []
    for which, upd in (('s1/2', dict(R_0=1.0, r_M0=1.0, s_eta0=0.1)), ('r', {}), ('s', dict(s_eta0=2.0e16))):
        p = dict(BASE, **upd)
        rows.append(p)
        c = case_of([p])
        r = h.chain(c['rows'][0], c['policy'])
        lf, lr, by, le0, f12 = ref_row(p)
        t = r['eta0_terms']
        bind = min(range(3), key=lambda k: t[k].lo)
        dl = max(abs(h.l10(r['f'].lo) - lf), abs(h.l10(r['rho'].lo) - lr), abs(h.l10(r['eta0_b'][0]) - le0),
                 abs(h.l10(r['eps_cl'].lo) - h.l10(r['eps_s'].lo) - f12))
        check('T5 term %s binds; chain = float evaluator to %.2g decades, by %d' % (which, dl, r['by_rho']),
              dl < 2e-13 and bind == {'s1/2': 0, 'r': 1, 's': 2}[which] and by == r['by_rho'])
    # rho terms binding in turn
    for which, upd in (('rt1', dict(C_rho_eps=4e9)), ('rt2', dict(R_rho=1e19)), ('rt3', dict(s_rho=1e16))):
        p = dict(BASE, **upd)
        c = case_of([p])
        r = h.chain(c['rows'][0], c['policy'])
        lf, lr, by, le0, f12 = ref_row(p)
        check('rho term %s binds (by %d, float %d)' % (which, r['by_rho'], by),
              r['by_rho'] == by == {'rt1': 0, 'rt2': 1, 'rt3': 2}[which] and abs(h.l10(r['rho'].lo) - lr) < 2e-13)

    # 3. negative control: a planted inversion of a rounding direction
    h.FLIP['round_down_dir'] = True
    try:
        bad = primitives('flipped')
        ok2, gap2 = chain_containment(24)
    finally:
        h.FLIP['round_down_dir'] = False
    check('NEG planted rounding inversion is caught by the primitives (%d violations)' % len(bad), len(bad) > 0, str(bad[:3]))
    check('NEG planted rounding inversion is caught by the chain containment', not ok2, str(gap2)[:60])

    # 4. negative control: a dropped term
    e0 = float(h.chain(case_of([BASE])['rows'][0], case_of([BASE])['policy'])['eta0_b'][0])
    for term, upd in (('S_M', {}), ('c_epsM', dict(C_rho_eps=4e9, c_epsM=4e9 / e0)), ('r_M0', {})):
        p = dict(BASE, **upd)
        c = case_of([p])
        r = h.chain(c['rows'][0], c['policy'], drop=term)
        lf, lr, by, le0, f12 = ref_row(p)
        dl = max(abs(h.l10(r['f'].lo) - lf), abs(h.l10(r['rho'].lo) - lr), abs(h.l10(r['eta0_b'][0]) - le0),
                 abs(h.l10(r['eps_cl'].lo) - h.l10(r['eps_s'].lo) - f12))
        check('NEG dropped term %s is caught (differs from the evaluator by %.3g decades)' % (term, dl), dl > 1e-10)

    # 5. the rule, the same-floor row, and a wrong row
    rws = [dict(BASE, theta=0.625, sp=0.95), dict(BASE), dict(BASE, theta=0.75, sp=0.9), dict(BASE, theta=0.8125, sp=0.999)]
    c = case_of(rws)
    out = h.run_case(c)
    fl = [ref_row(p) for p in rws]
    kf = None
    for k, x in enumerate(fl):
        if kf is None or min(x[0], x[1]) > min(fl[kf][0], fl[kf][1]):
            kf = k
    check('rule row = float evaluator\'s first row of largest min (row %d)' % out['rule'], out['rule'] == kf and check_rule(out['rows'], out['rule']))
    bad_row = (out['rule'] + 1) % len(rws)
    out2 = h.run_case(c, wrong_row=bad_row)
    check('NEG a wrong row (%d) is caught by the independent rule check' % bad_row, not check_rule(out2['rows'], out2['rule']))
    pf = out['rows'][out['rule']]['pin_f']
    sf = [k for k in range(len(rws)) if out['rows'][k]['pin_f'] == pf]
    ksf = max(sf, key=lambda k: (out['rows'][k]['rho'].lo, -k))
    check('same-floor row = largest rho at the rule row\'s pin of f (row %d of %s)' % (out['same_floor'], sf), out['same_floor'] == ksf)
    # the sweep over r and sp (the evaluator's loop order: r outer, sp inner) picks the float evaluator's best row
    SPL = [0.999, 0.99, 0.95, 0.9, 0.8, 0.5, 0.1, 0.01]
    RB = [0.001, 0.003]
    base2 = [dict(BASE, theta=0.625), dict(BASE)]
    cs = h.load_case(dict(schema='WPH/1', default_label='FLOAT', T5='form', sweep=dict(sp=SPL, r=RB),
                          rows=[dict(id='t%g' % b['theta'], **b) for b in base2]))
    outs = h.run_case(cs)
    flat = [dict(b, r=r_, sp=sp_) for b in base2 for r_ in RB for sp_ in SPL]
    fl2_ = [ref_row(p) for p in flat]
    kf2 = None
    for k, x in enumerate(fl2_):
        if kf2 is None or min(x[0], x[1]) > min(fl2_[kf2][0], fl2_[kf2][1]):
            kf2 = k
    check('sweep over r x sp (%d rows) picks the float evaluator\'s row %s' % (len(flat), cs['rows'][outs['rule']]['id']),
          outs['rule'] == kf2 and len(cs['rows']) == len(flat) and check_rule(outs['rows'], outs['rule']))
    # an inadmissible row (x_z below (5/8) s1 K3/(1 - s1)) with the largest min(f, rho) is the rule row over all rows,
    # as in the evaluator, but not over the admissible rows (the default); with no admissible row the case is refused
    # row 1: every coefficient of f and rho halved (f and rho double, so min(f, rho) is strictly larger), x_z below 𝔵^z
    rin = [dict(BASE), dict(BASE, x_z=0.1, **{k: BASE[k] / 2 for k in ('C_f', 'C_rho_eps', 'c_epsM', 'R_rho', 'r_Mrho', 's_rho')})]
    ca = case_of(rin)
    oa = h.run_case(ca)
    call = dict(ca, rule_over='all')
    ob = h.run_case(call)
    check('NEG an inadmissible row of largest min(f, rho) is excluded (admissible rule %d, over all %d)'
          % (oa['rule'], ob['rule']), oa['rule'] == 0 and ob['rule'] == 1 and oa['admissible'] == [True, False])
    try:
        h.run_case(case_of([dict(BASE, x_z=0.1)]))
        check('NEG a case with no admissible row is refused', False)
    except ValueError as e:
        check('NEG a case with no admissible row is refused', 'no admissible row' in str(e))

    # 6. A1: at the bounds the closing is at most 1/10 and s_* <= s1; at the targets every hypothesis holds strictly;
    #    S_F x 20 at the same targets breaks the closing margin, x 400 the closing itself (negative controls on A1)
    r0 = out['rows'][out['rule']]
    hb, ht = r0['A1_bound']['hold'], r0['A1_target']['hold']
    check('A1 at the bounds: 4AB <= 1/10, s_* < s1 (%s)' % hb, hb['closing_margin'] and hb['s_star_lt_s1'] and hb['eta0_lt_s1'])
    check('A1 at the targets: all hypotheses hold', all(ht.values()), str(ht))
    row = copy.deepcopy(c['rows'][out['rule']])
    for fac, key in ((20, 'closing_margin'), (400, 'closing')):
        row2 = copy.deepcopy(row)
        row2['q']['S_F'] = row2['q']['S_F'] * fac
        a = h.aggregate(row2, c['policy'], r0['f_b'][0], r0['rho_b'][0], r0['eta0_b'][0], r0['delta_b'])
        check('NEG A1 with S_F x %d at the bounds fails %s' % (fac, key), not a['hold'].get(key, False), str(a['hold']))
    # the text's display eq:tl5-hfaleph-closing4 equals 4AB
    a = r0['A1_target']
    check('4 A B = 4 eta^(-3/2)(delta + eta^(-1/2)(eps + eps_M))(S_F + S_M) (both enclosures overlap)',
          a['closing'].lo <= a['closing_text_form'].hi and a['closing_text_form'].lo <= a['closing'].hi)

    # 7. eq:tl5-hftheta-s1: s1 above the cap, and s1 with x above x_z, are refused by the checks
    for upd, key in ((dict(s1=3.1e-4), 'chk_s1_cap'), (dict(x_z=0.1), 'chk_s1_x')):
        p = dict(BASE, **upd)
        c = case_of([p])
        r = h.chain(c['rows'][0], c['policy'])
        check('NEG %s detected (%s)' % (key, upd), not r[key][0])

    # 8. labels: weakest input wins; CHOICE arithmetic is PROVED; a STUB stays a STUB
    obj = dict(schema='WPH/1', default_label='PROVED', T5='form', rows=[dict(id='a', **BASE)])
    c = h.load_case(obj)
    r = h.chain(c['rows'][0], c['policy'])
    check('all PROVED -> PROVED', r['lab_f'] == 'PROVED' and r['lab_rho'] == 'PROVED')
    for lab in ('MIXED', 'FLOAT', 'STUB'):
        o2 = copy.deepcopy(obj)
        o2['rows'][0]['C_rho_eps'] = dict(value=BASE['C_rho_eps'], label=lab)
        c = h.load_case(o2)
        r = h.chain(c['rows'][0], c['policy'])
        check('one %s input of rho -> rho %s, f PROVED' % (lab, lab), r['lab_rho'] == lab and r['lab_f'] == 'PROVED')
    # C_f enters f alone: a FLOAT C_f makes f FLOAT and leaves rho PROVED; a FLOAT W (in eps_bar) makes both FLOAT
    for nm, want in (('C_f', ('FLOAT', 'PROVED')), ('W', ('FLOAT', 'FLOAT'))):
        o2 = copy.deepcopy(obj)
        o2['rows'][0][nm] = dict(value=BASE[nm], label='FLOAT')
        c = h.load_case(o2)
        r = h.chain(c['rows'][0], c['policy'])
        check('one FLOAT %s -> (f, rho) = %s (%s, %s)' % (nm, want, r['lab_f'], r['lab_rho']), (r['lab_f'], r['lab_rho']) == want)
    # K3 enters no number of the chain, only the check of s1: a FLOAT K3 leaves the numbers PROVED and the targets FLOAT
    o3 = copy.deepcopy(obj)
    o3['rows'][0]['K3'] = dict(hi=BASE['K3'], label='FLOAT')
    c3 = h.load_case(o3)
    rep = h.report(c3, h.run_case(c3))
    check('a FLOAT K3: numbers PROVED, targets FLOAT (%s, %s)' % (rep['targets']['label_numbers'], rep['targets']['label']),
          rep['targets']['label_numbers'] == 'PROVED' and rep['targets']['label'] == 'FLOAT' and rep['targets']['all_hypotheses_hold'])

    # 9. the schema refuses what it must
    for name, o2, msg in (('missing quantity', dict(BASE), 'missing'), ('c_r != 1', dict(BASE, c_r=0.1), 'c_r')):
        if name == 'missing quantity':
            del o2['W']
        try:
            c = case_of([o2])
            h.run_case(c)
            check('schema refuses %s' % name, False)
        except ValueError as e:
            check('schema refuses %s' % name, msg in str(e), str(e)[:70])
    try:
        h.load_case(dict(schema='WPH/1', rows=[dict(BASE, s1=dict(lo=1e-4, hi=2e-4))]))
        check('schema refuses an interval choice', False)
    except ValueError as e:
        check('schema refuses an interval choice', 'choice' in str(e))
    # one-sided bounds: an 'up' constant as {"hi": U} or {"lo": 0, "hi": U}, a 'low' one as {"lo": L}, give the same
    # targets as the point values (the upper end is the one every target uses), with no division by the lower end 0
    o1 = dict(BASE, S_F=dict(hi=BASE['S_F']), C_f=dict(lo=0, hi=BASE['C_f']), R_0=dict(lo=0, hi=BASE['R_0']),
              cK=dict(lo=BASE['cK']), s_theta=dict(lo=BASE['s_theta']))
    r0 = h.chain(case_of([dict(BASE)])['rows'][0], h.load_case(dict(schema='WPH/1', rows=[dict(BASE)]))['policy'])
    r1 = h.chain(case_of([o1])['rows'][0], h.load_case(dict(schema='WPH/1', rows=[dict(BASE)]))['policy'])
    check('one-sided bounds ({"hi": U}, {"lo": 0, "hi": U}, {"lo": L}) give the point values\' targets',
          r0['f_b'] == r1['f_b'] and r0['rho_b'] == r1['rho_b'] and r0['eta0_b'] == r1['eta0_b']
          and r0['chk_s1_cap'] == r1['chk_s1_cap'])

    # 10. element targets: f_ij = 10^(pin_f) e^(phi/2), rho_ij = 10^(pin_rho)/(2 G): lower bounds within 1e-11 of the float
    els = [dict(id='(1,1)', phi=0.0, G_rho=3.5), dict(id='(2,1)', phi=7.25, G_rho=12.0)]
    c = case_of(rws, elements=els)
    out = h.run_case(c)
    pc = out['rows'][out['pick']]
    ok = True
    for e, t in zip(els, out['elements']):
        ff = 10 ** float(pc['pin_f']) * math.exp(e['phi'] / 2)
        rr = 10 ** float(pc['pin_rho']) / (2 * e['G_rho'])
        ok = ok and Fr(t['f_ij']) <= Fr(ff) * (1 + Fr(1, 10 ** 11)) and Fr(t['f_ij']) >= Fr(ff) * (1 - Fr(1, 10 ** 10)) \
            and Fr(t['rho_ij']) <= Fr(rr) * (1 + Fr(1, 10 ** 11)) and Fr(t['rho_ij']) >= Fr(rr) * (1 - Fr(1, 10 ** 10))
    check('element targets (lower bounds, 12 digits) agree with the float formulas', ok, str(out['elements']))

    # 11. the exact s1 (finding F1): (2, D*)'s optimum row in COMB27's record (the numbers are literals read from
    # levelV_s2_4_-1.1_vq_dDK_XSC.json, row 1|-|0.875|1: s1 field 13, x field 22, rfd k3, cK, capv; s_b field 9)
    xz, K3, sb, cK, st, s1ev = 0.45, 14363.906398119942, 0.0001, 0.00043388429752066137, 5.206607649556089e-05, 5.012312746917208e-05
    F = lambda v: Fr(v)
    lhs = lambda s1_: Fr(5, 8) * s1_ * F(K3) / (1 - s1_)
    check('NEG the evaluator\'s float s1 fails the x condition exactly (excess %.2e)' % float(lhs(F(s1ev)) - F(xz)),
          lhs(F(s1ev)) > F(xz))
    for dg in (6, 12):
        s1c = h.s1_choice(xz, K3, sb, cK, st, dg)
        e_ = math.floor(math.log10(float(s1c)))
        up = s1c + Fr(10) ** (e_ - dg + 1)                  # one unit up in the last digit
        okc = 0 < s1c <= F(sb) and s1c <= F(cK) and s1c <= F(st) and lhs(s1c) <= F(xz)
        maxi = not (up <= F(sb) and up <= F(cK) and up <= F(st) and lhs(up) <= F(xz))
        p = dict(BASE, x_z=xz, K3=K3, s_flat=sb, cK=cK, s_theta=st, s1=h.dec(s1c, 30))
        c = case_of([p])
        r = h.chain(c['rows'][0], c['policy'])
        check('s1_choice(%d digits) = %s satisfies both conditions exactly and is the largest such (one unit up fails); '
              'the chain\'s interval checks pass' % (dg, h.dec(s1c, dg)), okc and maxi and r['chk_s1_cap'][0] and r['chk_s1_x'][0])
    check('s1_choice(12 digits) is within 1e-11 (relative) of the evaluator\'s s1 and below it',
          F(s1ev) * (1 - Fr(1, 10 ** 11)) < h.s1_choice(xz, K3, sb, cK, st, 12) < F(s1ev))
    # the picked row's choices are reported exactly
    c = case_of([dict(BASE, s1='1.1636e-4')])
    rep = h.report(c, h.run_case(c))
    ch = rep['targets']['choices']
    check('the output carries the picked row\'s choices exactly (s1 %s, x_z %s)' % (ch['s1']['exact'], ch['x_z']['exact']),
          Fr(ch['s1']['exact']) == Fr('1.1636e-4') and Fr(ch['x_z']['exact']) == Fr(0.2) and set(ch) >= {'theta', 'mu', 'r', 'sp', 's_flat'})

    # 12. provisional pins (SCOPE-R D1): met at H's own pins, not met one grid step above (NEG)
    obj = dict(schema='WPH/1', default_label='PROVED', T5='form', rows=[dict(id='a', **BASE)])
    c = h.load_case(obj)
    t0 = h.report(c, h.run_case(c))['targets']
    up = lambda x: '%.2f' % (float(x) + 0.01)
    for name, pv, want in (('at H\'s pins', dict(pin_rho_t=t0['pin_rho_t'], pin_f=t0['pin_f']), (True, True)),
                           ('NEG f one step above', dict(pin_rho_t=t0['pin_rho_t'], pin_f=up(t0['pin_f'])), (True, False)),
                           ('NEG rho_t one step above', dict(pin_rho_t=up(t0['pin_rho_t']), pin_f=t0['pin_f']), (False, True))):
        o2 = dict(obj, provisional=pv)
        c2 = h.load_case(o2)
        m = h.report(c2, h.run_case(c2))['targets']['provisional']
        check('provisional pins %s: met (rho_t, f) = (%s, %s)' % (name, m['pin_rho_t']['met'], m['pin_f']['met']),
              (m['pin_rho_t']['met'], m['pin_f']['met']) == want)

    # 13. the blocked run (a whole grid, streamed) gives run_case's rows: on the r x sp sweep of group 5 (32 rows) and on
    # the case with an inadmissible row of largest min(f, rho), under both settings of rule_over and three block sizes
    okb = True
    for cb in (cs, ca):
        for over in ('admissible', 'all'):
            c2 = dict(cb, rule_over=over)
            o1 = h.run_case(c2)
            for bs in (1, 5, 1000):
                o2 = h.run_blocked(c2, bs)
                okb = okb and (o1['rule'], o1['same_floor'], o1['rule_all'], o1['rule_admissible']) == \
                    (o2['rule'], o2['same_floor'], o2['rule_all'], o2['rule_admissible']) and \
                    (o1['rows'][o1['rule']]['pin_f'], o1['rows'][o1['rule']]['pin_rho']) == (o2['kept'][o2['rule']]['pin_f'], o2['kept'][o2['rule']]['pin_rho'])
    check('the blocked run equals run_case (rule, same-floor, both rules, pins; blocks of 1, 5, 1000; both settings)', okb)
    # NEG: a planted fault (the blocked run keeps the last of equal rows) is caught on two equal rows
    ct = case_of([dict(BASE), dict(BASE)])
    o1 = h.run_case(ct)
    h.FLIP['blocked_last_of_ties'] = True
    try:
        o2 = h.run_blocked(ct, 1)
    finally:
        h.FLIP['blocked_last_of_ties'] = False
    o3 = h.run_blocked(ct, 1)
    check('NEG the blocked run keeping the last of equal rows is caught (run_case %d, planted %d, unplanted %d)'
          % (o1['rule'], o2['rule'], o3['rule']), o1['rule'] == 0 and o2['rule'] == 1 and o3['rule'] == 0)

    # 14. policy overrides take effect: share_Y 1/4 halves eps_*, closing 1/20 halves eps_cl, divisor 100 gives bound/100
    def ch_pol(pol):
        o = dict(schema='WPH/1', default_label='FLOAT', T5='form', rows=[dict(id='a', **BASE)])
        if pol:
            o['policy'] = pol
        c = h.load_case(o)
        return h.chain(c['rows'][0], c['policy'])
    d0, dY, dC, dD = ch_pol(None), ch_pol({'share_Y': '1/4'}), ch_pol({'closing': '1/20'}), ch_pol({'divisor': '100'})
    tight = lambda a, b: a.lo <= b.hi and b.lo <= a.hi and (a.hi - a.lo) <= a.lo * Fr(1, 10 ** 60)
    check('policy share_Y = 1/4 gives eps_* / 2', tight(dY['eps_s'], d0['eps_s'] / 2))
    check('policy closing = 1/20 gives eps_cl / 2', tight(dC['eps_cl'], d0['eps_cl'] / 2))
    check('policy divisor = 100 gives targets bound/100 exactly', dD['f_t'] == dD['f_b'][0] / 100 and dD['rho_t'] == dD['rho_b'][0] / 100)

    print('\n%d checks failed: %s' % (len(FAIL), FAIL) if FAIL else '\nall checks pass')
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
