#!/usr/bin/env python3
"""WPH, work package H of SCOPE-R: the aggregate and the re-pin.

Forms, in outward-rounded scalar arithmetic over exact rationals, from enclosures of the constants with index aleph:
  C3  eps_cl = cm/(K_c (S_F + S_M)), eps_* = s1 (1 + sqrt(1 - cm))/(4 K_a W), eps_bar = min, f = sp eps_bar/C_f;
  T5  eta0 = min(s1/2, (r/2)/(R_0 + r_M0), s1/L_eta), L_eta = 4 s_eta0;
  C4  rho = min((1 - sp) eps_bar/(c_r C_rho_eps + c_epsM eta0), (r/2)/(R_rho + r_Mrho), s1/L_rho), L_rho = 4 s_rho;
  the targets f_t = f/10, rho_t = rho/10, the pins floor(100 log10 x)/100 computed exactly (no tolerance);
  the rule (first row of largest min(f, rho), on lower bounds) and the same-floor row;
  A1  eta_aleph, A_aleph, B_aleph, Y_aleph, s_*^aleph[Y], the closing eq:tl5-hfaleph-closing4 and s_*^aleph < s1,
      eta0 < s1 and eq:tl5-hftheta-s1, verified at the targets with upper bounds of every constant;
  the element targets f_ij = f e^(phi_ij/2), rho_ij = rho_t/(2 G^rho_ij) (P-APPC2 eq:appc-target).
Every input carries a label; every output carries the weakest label of its inputs. stdlib only.
  s1_choice: the exact s1 of a row, the largest of a given number of digits under the caps and the x condition.
Usage: h.py run CASE.json [OUT.json] | h.py selftest | h.py schema | h.py s1 X_Z K3 S_FLAT CK S_THETA [DIGITS]
"""
import json, math, sys
from fractions import Fraction as Fr

PREC = 320                     # significant bits kept by outward rounding of interval endpoints
DIG = 24                       # significant decimal digits of a published budget (rounded down)
RANK = {'STUB': 0, 'FLOAT': 1, 'MIXED': 2, 'PROVED': 3, 'CHOICE': 4}
FLIP = {'round_down_dir': False,   # selftest switch: a planted inversion of a rounding direction
        'blocked_last_of_ties': False}   # selftest switch: run_blocked keeps the last of equal rows (a planted fault)


def weakest(*labs):
    return min(labs, key=RANK.__getitem__)


def outlabel(lab):
    """CHOICE is an exact number fixed by the evaluation: arithmetic on choices alone is PROVED."""
    return 'PROVED' if lab == 'CHOICE' else lab


# ---------------------------------------------------------------- exact rationals, outward rounding

def _rnd(q, up):
    """Round the Fraction q to PREC significant bits, toward +inf if up else toward -inf."""
    if FLIP['round_down_dir']:
        up = not up
    n, d = q.numerator, q.denominator
    if n == 0 or (d.bit_length() <= 64 and abs(n).bit_length() <= PREC):
        return q
    e = abs(n).bit_length() - d.bit_length()
    s = PREC - e
    if s >= 0:
        num, den = n << s, d
    else:
        num, den = n, d << (-s)
    fl = num // den
    if fl * den != num and up:
        fl += 1
    return Fr(fl, 1 << s) if s >= 0 else Fr(fl << (-s))


def _sqrt_down(q):
    if q < 0:
        raise ValueError('sqrt of a negative number')
    if q == 0:
        return Fr(0)
    n, d = q.numerator, q.denominator
    m = n * d
    k = max(0, (2 * PREC - m.bit_length()) // 2 + 2)
    r = math.isqrt(m << (2 * k))
    return Fr(r, d << k)


def _sqrt_up(q):
    lo = _sqrt_down(q)
    if lo * lo == q:
        return lo
    n, d = q.numerator, q.denominator
    m = n * d
    k = max(0, (2 * PREC - m.bit_length()) // 2 + 2)
    r = math.isqrt(m << (2 * k))
    return Fr(r + 1, d << k)


class I:
    """A closed interval [lo, hi] of rationals with a label."""
    __slots__ = ('lo', 'hi', 'lab')

    def __init__(s, lo, hi=None, lab='CHOICE'):
        lo = Fr(lo)
        hi = lo if hi is None else Fr(hi)
        if lo > hi:
            raise ValueError('empty interval %s > %s' % (lo, hi))
        s.lo, s.hi, s.lab = lo, hi, lab

    def __repr__(s):
        return 'I[%.17g, %.17g]%s' % (float(s.lo), float(s.hi), s.lab)

    def __add__(a, b):
        b = _i(b)
        return I(_rnd(a.lo + b.lo, False), _rnd(a.hi + b.hi, True), weakest(a.lab, b.lab))
    __radd__ = __add__

    def __sub__(a, b):
        b = _i(b)
        return I(_rnd(a.lo - b.hi, False), _rnd(a.hi - b.lo, True), weakest(a.lab, b.lab))

    def __rsub__(a, b):
        return _i(b) - a

    def __neg__(a):
        return I(-a.hi, -a.lo, a.lab)

    def __mul__(a, b):
        b = _i(b)
        ps = (a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi)
        return I(_rnd(min(ps), False), _rnd(max(ps), True), weakest(a.lab, b.lab))
    __rmul__ = __mul__

    def __truediv__(a, b):
        b = _i(b)
        if b.lo <= 0 <= b.hi:
            raise ZeroDivisionError('divisor interval contains 0: %r' % (b,))
        inv = I(_rnd(1 / b.hi, False), _rnd(1 / b.lo, True), b.lab)
        return a * inv

    def __rtruediv__(a, b):
        return _i(b) / a

    def sqrt(a):
        return I(_sqrt_down(a.lo), _sqrt_up(a.hi), a.lab)

    def mid(a):
        return float((a.lo + a.hi) / 2)


def _i(x):
    return x if isinstance(x, I) else I(Fr(x), Fr(x), 'CHOICE')


def imin(*xs):
    return I(min(x.lo for x in xs), min(x.hi for x in xs), weakest(*[x.lab for x in xs]))


def imax(*xs):
    return I(max(x.lo for x in xs), max(x.hi for x in xs), weakest(*[x.lab for x in xs]))


def exp_bounds(x):
    """Rational lower and upper bounds of e^x for a rational x."""
    x = Fr(x)
    if x < 0:
        lo, hi = exp_bounds(-x)
        return _rnd(1 / hi, False), _rnd(1 / lo, True)
    m = 0
    t = x
    while t > Fr(1, 1024):
        t /= 2
        m += 1
    s, term, k = Fr(1), Fr(1), 0
    while True:
        k += 1
        term = term * t / k
        s += term
        if term < Fr(1, 1 << (PREC + 8)):
            break
    lo = _rnd(s, False)
    hi = _rnd(s + 2 * term * t, True)          # tail of the series for 0 <= t <= 1/2 is at most twice its first term
    for _ in range(m):
        lo = _rnd(lo * lo, False)
        hi = _rnd(hi * hi, True)
    return lo, hi


def floor_100log10(q):
    """The integer n with 10^n <= q^100 < 10^(n+1), exactly, for a rational q > 0: n/100 is q's log10 rounded down."""
    q = Fr(q)
    if q <= 0:
        raise ValueError('log of a nonpositive number')
    a, b = q.numerator ** 100, q.denominator ** 100

    def ge(n):                                   # q^100 >= 10^n
        return a * 10 ** (-n) >= b if n < 0 else a >= b * 10 ** n
    est = 100 * (math.log10(q.numerator) - math.log10(q.denominator))
    n = math.floor(est)
    while not ge(n):
        n -= 1
    while ge(n + 1):
        n += 1
    return n


def iroot(x, k):
    """floor(x^(1/k)) for integers x >= 0, k >= 1."""
    if x < 2:
        return x
    r = 1 << ((x.bit_length() + k - 1) // k)
    while True:
        s = ((k - 1) * r + x // r ** (k - 1)) // k
        if s >= r:
            break
        r = s
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r


def pow10_bounds(n100):
    """Rational lower and upper bounds of 10^(n/100) for an integer n."""
    if n100 % 100 == 0:
        v = Fr(10) ** (n100 // 100)
        return v, v
    if n100 < 0:
        lo, hi = pow10_bounds(-n100)
        return _rnd(1 / hi, False), _rnd(1 / lo, True)
    k = PREC + 8
    r = iroot(10 ** n100 << (100 * k), 100)
    return Fr(r, 1 << k), Fr(r + 1, 1 << k)


def round_down_dec(q, dig=DIG):
    """The largest decimal of dig significant digits that is <= q (q > 0): an exact rational, published as a budget."""
    q = Fr(q)
    if q <= 0:
        raise ValueError('budget must be positive')
    e = math.floor(math.log10(q.numerator) - math.log10(q.denominator))
    while Fr(10) ** e > q:
        e -= 1
    while Fr(10) ** (e + 1) <= q:
        e += 1
    sc = Fr(10) ** (dig - 1 - e)
    m = math.floor(q * sc)
    return Fr(m) / sc


def dec(q, dig=DIG):
    """A decimal string of an exact rational with a terminating expansion (as made by round_down_dec)."""
    q = Fr(q)
    if q == 0:
        return '0'
    s = '-' if q < 0 else ''
    q = abs(q)
    e = math.floor(math.log10(q.numerator) - math.log10(q.denominator))
    while Fr(10) ** e > q:
        e -= 1
    m = q / Fr(10) ** (e - dig + 1)
    if m.denominator != 1:
        return s + '%.*e' % (dig - 1, float(q))
    digs = str(m.numerator).rstrip('0') or '0'
    return s + (digs[0] + ('.' + digs[1:] if len(digs) > 1 else '')) + 'e%d' % e


# ---------------------------------------------------------------- the schema

# kind: 'choice' exact; 'up' an upper bound is needed; 'low' a lower bound is needed
QUANT = {
    # choices (exact numbers fixed by the evaluation; label CHOICE)
    'theta':     ('choice', 'theta, nu := mu^theta (def:tl5-hfq-constants 87:6303); recorded, not used by H'),
    'mu':        ('choice', 'mu (P-APPC2 1354); recorded, not used by H'),
    'vartheta1': ('choice', 'vartheta_1 of eta_aleph (87:11978) and of the cap s_theta'),
    'vartheta2': ('choice', 'vartheta_2 of eta_aleph (87:11978) and of the cap s_theta'),
    's_flat':    ('choice', 's_flat of eq:tl5-hftheta-s1 (87:9822; lem:tl5-hfxi-theta (b) 87:10350)'),
    'r':         ('choice', 'the budget of r^aleph (the evaluation\'s name, P-APPC2 1358): eta := 1 - max(vartheta) - r'),
    'sp':        ('choice', 'the split of eps_bar between the residual (sp) and the parts with rho (1 - sp)'),
    'c_r':       ('choice', 'factor on C_rho_eps (the evaluation\'s name, P-APPC2 1358); the text has c_r = 1'),
    'x_z':       ('choice', 'x^(z,Xi) of lem:tl5-hfxi-theta (a) (87:10341): the x with which the constants are formed'),
    's1':        ('choice', 's_1 of eq:tl5-hftheta-s1 (87:9822), an exact number'),
    # lower bounds
    'cK':        ('low', 'c_* kappa_m/2 of eq:tl5-hftheta-s1 (T1)'),
    's_theta':   ('low', 's_theta^Xi of lem:tl5-hfxi-theta (b): min(vartheta1 m1, vartheta2 m2) (T2)'),
    # upper bounds
    'K3':        ('up', 'k_3^Xi >= sup_(D^kappa) k_3 of eq:tl5-hftheta-s1 (T3)'),
    'S_F':       ('up', 'S_F^aleph (def:tl5-hfaleph-constants 87:11975)'),
    'S_M':       ('up', 'S_M^aleph (87:11975)'),
    'W':         ('up', 'the coefficient of Y in s_*^aleph[Y] (87:11980; linear in Y, 87:7808): sup_p a(p)'),
    'C_f':       ('up', 'C_f = 2 S_0[G] of lem:tl5-hfxi-residual (c) 87:10200 with G^Phi (lem:tl5-hfphi-residual (b) 87:10591)'),
    'C_rho_eps': ('up', 'the coefficient of rho in eps^aleph (eps^w 87:6486 and its later forms)'),
    'c_epsM':    ('up', 'the coefficient of rho eta0 in eps_M^aleph (eps_M^u 87:7199 and its later forms)'),
    'R_rho':     ('up', 'the coefficient of rho in the r_w part of r^aleph (87:4621 and its later forms)'),
    'r_Mrho':    ('up', 'the coefficient of rho in the r_M part of r^aleph (r_M^u 87:7197 and later)'),
    'R_0':       ('up', 'the coefficient of eta0 in the r_w part of r^aleph (87:4621 and later)'),
    'r_M0':      ('up', 'the coefficient of eta0 in the r_M part of r^aleph (87:7197 and later)'),
    's_rho':     ('up', 'the coefficient of rho in s_*^aleph[Y]: sup nu^-2 C_((inf,rho),nu) (87:6315 and later); L_rho = s_rho/share'),
    's_eta0':    ('up', 'the coefficient of eta0 in s_*^aleph[Y]: sup nu^-2 C_((inf,0),nu) (87:6315 and later); L_eta = s_eta0/share'),
    # a fixed eta0 budget in place of T5 (validation only: COMB27's records carry eta0, not its coefficients)
    'eta0':      ('given', 'eta0 given directly in place of T5 (validation only, "T5": "given"; keeps its label)'),
}
NEEDED = ['vartheta1', 'vartheta2', 's_flat', 'r', 'sp', 'c_r', 'x_z', 's1', 'cK', 's_theta', 'K3', 'S_F', 'S_M', 'W',
          'C_f', 'C_rho_eps', 'c_epsM', 'R_rho', 'r_Mrho', 's_rho']
T5_NEEDED = ['R_0', 'r_M0', 's_eta0']
CHOICES = [n for n, (kind, _) in QUANT.items() if kind == 'choice']

DEFAULT_POLICY = {          # the evaluator's budget split (levelM_dz.py 2566-2586; S-RIG 1.1), every number exact
    'closing': '1/10',      # 4 A B <= closing (S-RIG: "a factor ten of margin")
    'share_Y': '1/2',       # s_*: the term W Y gets s1/2 (eps_* is built from it)
    'share_rho': '1/4',     # s_*: the rho term gets s1/4  (L_rho = 4 s_rho)
    'share_eta0': '1/4',    # s_*: the eta0 term gets s1/4 (L_eta = 4 s_eta0)
    'eta0_s1': '1/2',       # eta0 <= s1/2 (hypothesis (a) eta0 < s1 with room)
    'r_rho': '1/2',         # r^aleph: the rho part gets r/2
    'r_eta0': '1/2',        # r^aleph: the eta0 part gets r/2
    'divisor': '10',        # the targets are the bounds divided by ten (P-APPC2 1350)
    'delta': 'eps_bar',     # the budget delta^Xi >= delta_w (lem:tl5-hfxi-data (a)): eps_bar, as the evaluator models it
}


def parse_num(v):
    """A JSON number is the exact binary value of that double; a string is an exact decimal or p/q."""
    if isinstance(v, bool):
        raise ValueError('bool is not a number')
    if isinstance(v, int):
        return Fr(v)
    if isinstance(v, float):
        return Fr(v)
    if isinstance(v, str):
        return Fr(v.strip())
    raise ValueError('not a number: %r' % (v,))


def parse_q(name, spec, default_label):
    """Every target and budget is monotone in each constant: f, rho and eta0 fall, and r^aleph, eps^aleph, eps_M^aleph,
    A, B, Y and s_*^aleph rise, as an 'up' constant rises; the checks of eq:tl5-hftheta-s1 use only the upper end of
    K3 and the lower ends of cK and s_theta. So an 'up' constant is held at its upper bound and a 'low' one at its lower
    bound: a provider gives {"hi": U} (or {"value": U}) and {"lo": L}; a lower end given with an 'up' constant is not
    needed and is ignored (so a 0 there cannot reach a division)."""
    kind = QUANT[name][0]
    if isinstance(spec, dict):
        lab = spec.get('label', default_label)
        if 'value' in spec:
            val = parse_num(spec['value'])
            x = I(val, val, lab)
        elif kind == 'up':
            hi = parse_num(spec['hi'])
            x = I(hi, hi, lab)
        elif kind == 'low':
            lo = parse_num(spec['lo'])
            x = I(lo, lo, lab)
        else:
            x = I(parse_num(spec['lo']), parse_num(spec['hi']), lab)
    else:
        lab = default_label
        val = parse_num(spec)
        x = I(val, val, lab)
    if kind == 'choice':
        if x.lo != x.hi:
            raise ValueError('%s is a choice and must be one exact number' % name)
        x.lab = 'CHOICE'
    if x.lab not in RANK:
        raise ValueError('%s: unknown label %r' % (name, x.lab))
    return x


def load_case(obj):
    if obj.get('schema') != 'WPH/1':
        raise ValueError('schema must be "WPH/1"')
    pol = dict(DEFAULT_POLICY)
    pol.update(obj.get('policy', {}))
    dl = obj.get('default_label', 'FLOAT')
    common = obj.get('common', {})
    rows = []
    src = obj['rows']
    sweep = obj.get('sweep')                # {"r": [...], "sp": [...]}: every row repeated over the product of the lists
    if sweep:                               # (the budget choices H alone uses; the constants of a row do not depend on them)
        bad = [n for n in sweep if n not in ('r', 'sp', 'c_r')]
        if bad:
            raise ValueError('sweep takes only r, sp and c_r, not %s' % bad)
        names = [n for n in ('r', 'c_r', 'sp') if n in sweep]   # the evaluator's loop order (levelM_dz.py 2566-2582):
        # r outer, then c_r, then sp, so that the rule's first-of-ties is the evaluator's
        combos = [[]]
        for n in names:
            combos = [c + [(n, v)] for c in combos for v in sweep[n]]
        src = []
        for k, row in enumerate(obj['rows']):
            for c in combos:
                new = dict(row)
                new.update({n: v for n, v in c})
                new['id'] = '%s|%s' % (row.get('id', str(k)), ','.join('%s=%s' % (n, v) for n, v in c))
                src.append(new)
    for k, row in enumerate(src):
        q = {}
        for name, spec in list(common.items()) + [(n, s) for n, s in row.items() if n not in ('id', 'T5', 'record')]:
            if name not in QUANT:
                raise ValueError('row %d: unknown quantity %r' % (k, name))
            q[name] = parse_q(name, spec, dl)
        t5 = row.get('T5', obj.get('T5', 'form'))
        miss = [n for n in NEEDED + (T5_NEEDED if t5 == 'form' else ['eta0']) if n not in q]
        if miss:
            raise ValueError('row %d (%s): missing %s' % (k, row.get('id'), ', '.join(miss)))
        rows.append(dict(id=row.get('id', str(k)), q=q, T5=t5, record=row.get('record')))
    els = []
    for e in obj.get('elements', []):
        els.append(dict(id=e['id'], phi=parse_q_el(e['phi'], dl), G_rho=parse_q_el(e['G_rho'], dl)))
    return dict(case=obj.get('case', {}), policy={k: (v if k == 'delta' else Fr(v)) for k, v in pol.items()},
                rows=rows, elements=els, pick=obj.get('pick', 'rule'), allow_cr=bool(obj.get('allow_cr', False)),
                rule_over=obj.get('rule_over', 'admissible'), provisional=obj.get('provisional'))


def parse_q_el(spec, dl):
    if isinstance(spec, dict):
        lab = spec.get('label', dl)
        val = parse_num(spec['value']) if 'value' in spec else None
        return I(val, val, lab) if val is not None else I(parse_num(spec['lo']), parse_num(spec['hi']), lab)
    v = parse_num(spec)
    return I(v, v, dl)


# ---------------------------------------------------------------- the chain (C3, T5, C4) and A1

def chain(row, pol, drop=None):
    """The targets of one row. Returns a dict of intervals, budgets (exact rationals, rounded down) and labels.
    drop: a selftest switch that removes one named term (the planted 'dropped term')."""
    q = row['q']
    out = {}
    s1, xz, K3 = q['s1'], q['x_z'], q['K3']
    # eq:tl5-hftheta-s1 through lem:tl5-hfxi-theta (b): s1 <= min(s_flat, c_* kappa_m/2, s_theta^Xi), and
    # (5/8)(1 - s1)^-1 s1 K3^Xi <= x^(z,Xi) < 1 (eq:tl5-hfxi-x with s1, at the x the constants are formed with)
    xs = Fr(5, 8) * s1 * K3 / (1 - s1)
    out['x_s1'] = xs
    out['chk_s1_cap'] = (s1.lo > 0 and s1.hi <= q['s_flat'].lo and s1.hi <= q['cK'].lo and s1.hi <= q['s_theta'].lo,
                         outlabel(weakest(q['cK'].lab, q['s_theta'].lab)))
    out['chk_s1_x'] = (xs.hi <= xz.lo and xz.hi < 1, outlabel(xs.lab))
    # eta := 1 - max(vartheta1, vartheta2) - r: a lower bound of eta_aleph once r^aleph <= r (T5 and C4 give it)
    eta = 1 - imax(q['vartheta1'], q['vartheta2']) - q['r']
    if eta.lo <= 0:
        raise ValueError('row %s: eta <= 0' % row['id'])
    out['eta'] = eta
    ih = 1 / eta.sqrt()                                    # eta^(-1/2)
    i1 = 1 / eta                                           # eta^(-1)
    Kc = 4 * i1 * ih * (1 + ih)                            # 4 eta^(-3/2) (1 + eta^(-1/2))
    Ka = ih + i1                                           # eta^(-1/2) + eta^(-1)
    out['K_c'], out['K_a'] = Kc, Ka
    cm = pol['closing']
    SFM = q['S_F'] + (0 if drop == 'S_M' else q['S_M'])
    eps_cl = cm / (Kc * SFM)
    # W Y <= share_Y s1 with Y <= 2 K_a eps_bar/(1 + (1 - closing)^(1/2)): eps_* = share_Y s1 (1 + (1 - closing)^(1/2))/(2 K_a W);
    # with share_Y = 1/2 this is s1 (1 + 0.9^(1/2))/(4 K_a W), levelM_dz.py 2572
    eps_s = pol['share_Y'] * s1 * (1 + I(1 - cm).sqrt()) / (2 * Ka * q['W'])
    out['eps_cl'], out['eps_s'] = eps_cl, eps_s
    eb = imin(eps_cl, eps_s)
    out['eps_bar'] = eb
    out['by_eps'] = 'closing' if eps_cl.hi < eps_s.lo else ('s_*' if eps_s.hi < eps_cl.lo else 'tie')
    ebB = round_down_dec(eb.lo)                            # the budget eps_bar (exact), used from here on
    out['eps_bar_b'] = (ebB, outlabel(eb.lab))
    E = I(ebB, ebB, eb.lab)
    f = q['sp'] * E / q['C_f']
    out['f'] = f
    # T5: eta0 = min(s1 * eta0_s1, r * r_eta0/(R_0 + r_M0), s1 * share_eta0/s_eta0)
    if row['T5'] == 'form':
        t1 = s1 * pol['eta0_s1']
        t2 = q['r'] * pol['r_eta0'] / (q['R_0'] + (0 if drop == 'r_M0' else q['r_M0']))
        t3 = s1 * pol['share_eta0'] / q['s_eta0']
        e0 = imin(t1, t2, t3)
        out['eta0_terms'] = (t1, t2, t3)
    else:
        e0 = q['eta0']
        out['eta0_terms'] = None
    out['eta0'] = e0
    e0B = round_down_dec(e0.lo) if row['T5'] == 'form' else e0.lo
    out['eta0_b'] = (e0B, outlabel(e0.lab))
    E0 = I(e0B, e0B, e0.lab)
    # C4: rho = min((1 - sp) eps_bar/(c_r C_rho_eps + c_epsM eta0), r r_rho/(R_rho + r_Mrho), s1 share_rho/s_rho)
    den1 = q['c_r'] * q['C_rho_eps'] + (0 if drop == 'c_epsM' else q['c_epsM'] * E0)
    rt1 = (1 - q['sp']) * E / den1
    rt2 = q['r'] * pol['r_rho'] / (q['R_rho'] + q['r_Mrho'])
    rt3 = s1 * pol['share_rho'] / q['s_rho']
    rho = imin(rt1, rt2, rt3)
    out['rt'] = (rt1, rt2, rt3)
    by = min(range(3), key=lambda k: (rt1, rt2, rt3)[k].lo)
    out['by_rho'] = by
    out['by_rho_sure'] = all((rt1, rt2, rt3)[by].hi < (rt1, rt2, rt3)[k].lo for k in range(3) if k != by)
    out['rho'] = rho
    div = pol['divisor']
    fB = round_down_dec(f.lo)
    rB = round_down_dec(rho.lo)
    out['f_b'], out['rho_b'] = (fB, outlabel(f.lab)), (rB, outlabel(rho.lab))
    out['f_t'], out['rho_t'] = fB / div, rB / div              # exact: the targets, bound/10
    out['pin_f'] = Fr(floor_100log10(out['f_t']), 100)
    out['pin_rho'] = Fr(floor_100log10(out['rho_t']), 100)
    out['lab_f'] = outlabel(f.lab)
    out['lab_rho'] = outlabel(rho.lab)                     # rho's own inputs only (C_f enters f alone)
    return out


def s1_choice(x_z, K3_hi, s_flat, cK_lo, s_theta_lo, digits=6):
    """The exact s1 for a row (finding F1): the largest number of `digits` significant decimal digits with
    0 < s1 <= min(s_flat, c_* kappa_m/2, s_theta^Xi) and (5/8) s1 K3/(1 - s1) <= x_z, i.e. s1 <= 8 x_z/(8 x_z + 5 K3)
    (eq:tl5-hftheta-s1 87:9822 through lem:tl5-hfxi-theta (a), (b), 87:10341-10357, and eq:tl5-hfxi-x 87:9969-9970).
    Every argument an exact number (K3 an upper bound, cK and s_theta lower bounds); returns a Fraction, checked exactly.
    Since x_z < 1, the second condition also gives s1 < 8/(8 + 5 K3)."""
    x_z, K3, sf, ck, st = (Fr(parse_num(v)) if not isinstance(v, Fr) else v for v in (x_z, K3_hi, s_flat, cK_lo, s_theta_lo))
    if not (0 < x_z < 1 and K3 > 0):
        raise ValueError('s1_choice needs 0 < x_z < 1 and K3 > 0')
    top = min(sf, ck, st, 8 * x_z / (8 * x_z + 5 * K3))
    s1 = round_down_dec(top, digits)
    if not (0 < s1 <= sf and s1 <= ck and s1 <= st and Fr(5, 8) * s1 * K3 / (1 - s1) <= x_z):
        raise AssertionError('s1_choice: the rounded s1 fails its own check')
    return s1


def aggregate(row, pol, f_v, rho_v, eta0_v, delta_v):
    """A1 at the numbers f_v, rho_v, eta0_v and the data budget delta_v (exact rationals): upper bounds of r^aleph,
    eps^aleph, eps_M^aleph, A_aleph, B_aleph, Y_aleph, s_*^aleph[Y_aleph]; lower bound of eta_aleph; and the hypotheses
    of thm:tl5-hfaleph4 (a) and (c) and eq:tl5-hftheta-s1. The text has c_r = 1: C_rho_eps enters with factor 1."""
    q = row['q']
    F, R, E0, D = (I(v, v, 'CHOICE') for v in (f_v, rho_v, eta0_v, delta_v))
    r_al = (q['R_rho'] + q['r_Mrho']) * R + (q['R_0'] + q['r_M0']) * E0 if row['T5'] == 'form' else None
    if r_al is None:                       # T5 given: the eta0 part of r^aleph is the evaluator's r/2 by construction
        r_al = (q['R_rho'] + q['r_Mrho']) * R + q['r'] * pol['r_eta0']
        r_al.lab = weakest(r_al.lab, q['eta0'].lab)
    eta_al = 1 - imax(q['vartheta1'], q['vartheta2']) - r_al    # lower end is the bound used
    eps = q['C_f'] * F + q['C_rho_eps'] * R
    epsM = q['c_epsM'] * R * E0
    a = {}
    a['r_aleph'] = r_al
    a['eta_aleph'] = eta_al
    ok_eta = eta_al.lo > 0
    if not ok_eta:
        a['hold'] = dict(eta_pos=False)
        return a
    etaL = I(eta_al.lo, eta_al.lo, eta_al.lab)                  # A and B are nonincreasing in eta > 0
    ih, i1 = 1 / etaL.sqrt(), 1 / etaL
    A = ih * D + i1 * (eps + epsM)
    B = i1 * (q['S_F'] + q['S_M'])
    AB4 = 4 * A * B
    text = 4 * i1 * ih * (D + ih * (eps + epsM)) * (q['S_F'] + q['S_M'])   # the display eq:tl5-hfaleph-closing4
    a.update(eps=eps, eps_M=epsM, A=A, B=B, closing=AB4, closing_text_form=text)
    if AB4.hi >= 1:
        a['hold'] = dict(eta_pos=True, closing=False)
        return a
    AU, BU = I(A.hi, A.hi, A.lab), I(B.hi, B.hi, B.lab)            # Y is nondecreasing in A and B
    Y = 2 * AU / (1 + (1 - 4 * AU * BU).sqrt())
    a['Y'] = Y
    YU = I(Y.hi, Y.hi, Y.lab)
    sst = q['W'] * YU + q['s_rho'] * R + (q['s_eta0'] * E0 if row['T5'] == 'form' else q['s1'] * pol['share_eta0'])
    if row['T5'] != 'form':
        sst.lab = weakest(sst.lab, q['eta0'].lab)
    a['s_star'] = sst
    s1 = q['s1']
    a['hold'] = dict(eta_pos=True, closing=AB4.hi < 1, closing_margin=AB4.hi <= pol['closing'],
                     s_star_lt_s1=sst.hi < s1.lo, eta0_lt_s1=E0.hi < s1.lo,
                     s1_cap=s1.lo > 0 and s1.hi <= min(q['s_flat'].lo, q['cK'].lo, q['s_theta'].lo),
                     s1_x=(Fr(5, 8) * s1 * q['K3'] / (1 - s1)).hi <= q['x_z'].lo and q['x_z'].hi < 1)
    labs = [x.lab for x in (r_al, eps, epsM, A, B, Y, sst)] + [q['cK'].lab, q['s_theta'].lab, q['K3'].lab]
    a['label'] = outlabel(weakest(*labs))
    return a


# ---------------------------------------------------------------- the rule, the same-floor row, the element targets

def admissible(c):
    """A row is admissible when every hypothesis H forms holds at its targets: eta_aleph > 0, the closing with its margin,
    s_*^aleph < s1, eta0 < s1, and both conditions on s1 (eq:tl5-hftheta-s1 through lem:tl5-hfxi-theta)."""
    h_ = c['A1_target']['hold']
    return len(h_) == 7 and all(h_.values())


def rule(results, mask=None):
    """The first row of largest min(f, rho), compared on the lower bounds (exact): strict > keeps the first of ties.
    mask: the rows the rule ranges over (None: all)."""
    best = None
    for k, c in enumerate(results):
        if mask is not None and not mask[k]:
            continue
        key = min(c['f'].lo, c['rho'].lo)
        if best is None or key > best[0]:
            best = (key, k)
    return None if best is None else best[1]


def same_floor(results, kr, mask=None):
    """The row of largest rho among the rows whose pin of f equals the rule row's (first of ties)."""
    pf = results[kr]['pin_f']
    best = None
    for k, c in enumerate(results):
        if c['pin_f'] != pf or (mask is not None and not mask[k]):
            continue
        if best is None or c['rho'].lo > best[0]:
            best = (c['rho'].lo, k)
    return best[1]


def element_targets(c, els):
    """f_ij = 10^(pin_f) e^(phi_ij/2), rho_ij = 10^(pin_rho)/(2 G^rho_ij): lower bounds (P-APPC2 eq:appc-target)."""
    fp = pow10_bounds(int(c['pin_f'] * 100))[0]
    rp = pow10_bounds(int(c['pin_rho'] * 100))[0]
    out = []
    for e in els:
        elo = exp_bounds(e['phi'].lo / 2)[0]
        fij = round_down_dec(_rnd(fp * elo, False), 12)
        rij = round_down_dec(_rnd(rp / (2 * e['G_rho'].hi), False), 12)
        out.append(dict(id=e['id'], f_ij=dec(fij, 12), rho_ij=dec(rij, 12),
                        label=outlabel(weakest(c['lab_f'], c['lab_rho'], e['phi'].lab, e['G_rho'].lab))))
    return out


def _row_result(row, pol, allow_cr, drop=None):
    """One row: the chain, then A1 at the bounds and at the targets (shared by run_case and run_blocked)."""
    if row['q']['c_r'].lo != 1 and not allow_cr:
        raise ValueError('row %s: c_r != 1 is not the text\'s form (set allow_cr for a hypothetical run)' % row['id'])
    c = chain(row, pol, drop=drop)
    dl = c['eps_bar_b'][0] if pol['delta'] == 'eps_bar' else Fr(pol['delta'])
    c['delta_b'] = dl
    c['A1_bound'] = aggregate(row, pol, c['f_b'][0], c['rho_b'][0], c['eta0_b'][0], dl)
    c['A1_target'] = aggregate(row, pol, c['f_t'], c['rho_t'], c['eta0_b'][0], dl)
    return c


def run_blocked(case, block=1000):
    """The rule and the same-floor row over a case too large to hold (a whole grid), streamed in blocks of rows in
    loop order: only the current rule row and, per pin of f, the current row of largest rho are kept, under both
    settings of rule_over. The result equals run_case's on the same rows (first of ties, as there; selftest 13).
    Returns rule, same_floor, rule_all, rule_admissible, n_rows, n_admissible and kept = {index: result}."""
    pol, n = case['policy'], len(case['rows'])
    best = {'all': None, 'admissible': None}            # (key, index)
    sf = {'all': {}, 'admissible': {}}                  # pin_f -> (rho lower end, index)
    kept, nadm = {}, 0
    for b0 in range(0, n, block):
        for k in range(b0, min(n, b0 + block)):
            c = _row_result(case['rows'][k], pol, case['allow_cr'])
            adm = admissible(c)
            nadm += adm
            key = min(c['f'].lo, c['rho'].lo)
            for over in ('all', 'admissible'):
                if over == 'admissible' and not adm:
                    continue
                if best[over] is None or key > best[over][0] or (FLIP['blocked_last_of_ties'] and key == best[over][0]):
                    best[over] = (key, k)
                    kept[k] = c
                d = sf[over]
                if c['pin_f'] not in d or c['rho'].lo > d[c['pin_f']][0]:
                    d[c['pin_f']] = (c['rho'].lo, k)
                    kept[k] = c
        live = {best[o][1] for o in best if best[o]} | {v[1] for o in sf for v in sf[o].values()}
        kept = {k: c for k, c in kept.items() if k in live}
    over = case.get('rule_over', 'admissible')
    if best[over] is None:
        raise ValueError('no admissible row: every row fails a hypothesis at its targets')
    kr = best[over][1]
    ks = sf[over][kept[kr]['pin_f']][1]
    return dict(rule=kr, same_floor=ks, rule_all=best['all'][1], rule_admissible=best['admissible'][1] if best['admissible'] else None,
                n_rows=n, n_admissible=nadm, kept=kept, rule_over=over)


def run_case(case, drop=None, wrong_row=None):
    """rule_over (case key): "admissible" (default) takes the rule and the same-floor row over the admissible rows only,
    so that no target comes from a row whose hypotheses fail; "all" over every row, as the evaluator does. Both are
    reported: out['rule_all'] and out['rule_admissible']."""
    pol = case['policy']
    # the chain, then A1 at the bounds (f, rho) and at the targets (f/10, rho/10), with the data budget delta^Xi
    res = [_row_result(row, pol, case['allow_cr'], drop=drop) for row in case['rows']]
    mask = [admissible(c) for c in res]
    ra, rd = rule(res), rule(res, mask)
    over = case.get('rule_over', 'admissible')
    if over not in ('admissible', 'all'):
        raise ValueError('rule_over must be "admissible" or "all"')
    m_ = mask if over == 'admissible' else None
    kr = (rd if over == 'admissible' else ra) if wrong_row is None else wrong_row
    if kr is None:
        raise ValueError('no admissible row: every row fails a hypothesis at its targets')
    ks = same_floor(res, kr, m_)
    pick = {'rule': kr, 'same-floor': ks}.get(case['pick'], case['pick'])
    if not isinstance(pick, int):
        raise ValueError('pick must be "rule", "same-floor" or a row index')
    out = dict(rows=res, rule=kr, same_floor=ks, pick=pick, rule_all=ra, rule_admissible=rd, admissible=mask,
               rule_over=over)
    out['elements'] = element_targets(res[pick], case['elements']) if case['elements'] else []
    return out


# ---------------------------------------------------------------- output

def l10(x):
    x = Fr(x)
    return math.log10(x.numerator) - math.log10(x.denominator)


def ivl_json(x):
    return dict(lo=dec(round_down_dec(x.lo, 20), 20) if x.lo > 0 else '%.20e' % float(x.lo),
                hi='%.20e' % float(x.hi), log10_lo=l10(x.lo) if x.lo > 0 else None, label=outlabel(x.lab))


def report(case, out):
    rows = []
    for row, c in zip(case['rows'], out['rows']):
        a1b, a1t = c['A1_bound'], c['A1_target']
        rows.append(dict(
            id=row['id'], record=row.get('record'),
            f=ivl_json(c['f']), rho=ivl_json(c['rho']), eta0=ivl_json(c['eta0']), eps_bar=ivl_json(c['eps_bar']),
            eps_cl=ivl_json(c['eps_cl']), eps_s=ivl_json(c['eps_s']), by_eps=c['by_eps'],
            rt=[ivl_json(x) for x in c['rt']], by_rho=c['by_rho'], by_rho_sure=c['by_rho_sure'],
            budgets=dict(eps_bar=dec(c['eps_bar_b'][0]), delta=dec(c['delta_b']), eta0=dec(c['eta0_b'][0]),
                         f=dec(c['f_b'][0]), rho=dec(c['rho_b'][0])),
            pin_f='%.2f' % float(c['pin_f']), pin_rho='%.2f' % float(c['pin_rho']),
            label_f=c['lab_f'], label_rho=c['lab_rho'],
            s1_checks=dict(cap=c['chk_s1_cap'][0], x=c['chk_s1_x'][0], x_s1=ivl_json(c['x_s1'])),
            A1_at_bounds=dict(hold=a1b['hold'], label=a1b.get('label'),
                              closing=ivl_json(a1b['closing']) if 'closing' in a1b else None,
                              s_star=ivl_json(a1b['s_star']) if 's_star' in a1b else None,
                              eta_aleph=ivl_json(a1b['eta_aleph'])),
            A1_at_targets=dict(hold=a1t['hold'], label=a1t.get('label'),
                               closing=ivl_json(a1t['closing']) if 'closing' in a1t else None,
                               s_star=ivl_json(a1t['s_star']) if 's_star' in a1t else None,
                               eta_aleph=ivl_json(a1t['eta_aleph']))))
    kp = out['pick']
    pc = out['rows'][kp]
    ids = [r_['id'] for r_ in case['rows']]
    extra = dict(rule_over=out['rule_over'], rule_row_all=ids[out['rule_all']],
                 rule_row_admissible=ids[out['rule_admissible']] if out['rule_admissible'] is not None else None,
                 inadmissible_rows=[ids[k] for k, a in enumerate(out['admissible']) if not a])
    rep = dict(schema='WPH-out/1', case=case['case'], **extra, rule_row=case['rows'][out['rule']]['id'],
                same_floor_row=case['rows'][out['same_floor']]['id'], picked_row=case['rows'][kp]['id'],
                targets=dict(pin_rho_t='%.2f' % float(pc['pin_rho']), pin_f='%.2f' % float(pc['pin_f']),
                             # the label of the numbers, and of the targets as the theorem's: the weakest of the numbers'
                             # inputs and of every constant A1 and the checks of s1 use (cK, s_theta, K3 among them)
                             label_numbers=outlabel(weakest(pc['lab_f'], pc['lab_rho'])),
                             label=outlabel(weakest(pc['lab_f'], pc['lab_rho'], pc['A1_target'].get('label', 'STUB'))),
                             all_hypotheses_hold=all(pc['A1_target']['hold'].values()) and len(pc['A1_target']['hold']) == 7,
                             delta_budget=dec(pc['delta_b']), eta0_budget=dec(pc['eta0_b'][0]),
                             # the picked row's choices, exact (what the other packages form their constants at)
                             choices={n: dict(exact='%d/%d' % (case['rows'][kp]['q'][n].lo.numerator, case['rows'][kp]['q'][n].lo.denominator),
                                         approx='%.17g' % float(case['rows'][kp]['q'][n].lo))
                                      for n in CHOICES if n in case['rows'][kp]['q']},
                             hypotheses_at_targets=pc['A1_target']['hold']),
                elements=out['elements'], rows=rows)
    pv = case.get('provisional')
    if pv:   # SCOPE-R D1's alternative: provisional pins set earlier, which the proved targets must meet. Since a pin is
        # floor(100 log10 x)/100, x >= 10^p for a grid point p exactly when x's pin is at least p.
        met = {}
        for key, pin_, x_ in (('pin_rho_t', pc['pin_rho'], pc['rho_t']), ('pin_f', pc['pin_f'], pc['f_t'])):
            p_ = Fr(str(pv[key]))
            if (p_ * 100).denominator != 1:
                raise ValueError('a provisional pin must be a multiple of 0.01')
            met[key] = dict(provisional='%.2f' % float(p_), met=pin_ >= p_, slack_decades=l10(x_) - float(p_))
        rep['targets']['provisional'] = met
    return rep


def main(argv):
    if len(argv) >= 2 and argv[1] == 'run':
        case = load_case(json.load(open(argv[2])))
        out = run_case(case)
        rep = report(case, out)
        s = json.dumps(rep, indent=1)
        if len(argv) > 3:
            open(argv[3], 'w').write(s + '\n')
        t = rep['targets']
        print('rule row %s, same-floor row %s, picked %s: rho_t 10^(%s), f 10^(%s) [%s]; hypotheses at the targets %s'
              % (rep['rule_row'], rep['same_floor_row'], rep['picked_row'], t['pin_rho_t'], t['pin_f'], t['label'],
                 t['hypotheses_at_targets']))
        return 0
    if len(argv) >= 2 and argv[1] == 'selftest':
        import h_selftest
        return h_selftest.main()
    if len(argv) >= 7 and argv[1] == 's1':
        s1 = s1_choice(*argv[2:7], digits=int(argv[7]) if len(argv) > 7 else 6)
        print('s1 = %s  (= %d/%d)' % (dec(s1, 30), s1.numerator, s1.denominator))
        return 0
    if len(argv) >= 2 and argv[1] == 'schema':
        for k, (kind, doc) in QUANT.items():
            print('%-10s %-6s %s' % (k, kind, doc))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
