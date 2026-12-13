"""seta0_intake.py (WP-F2, 2026-12-13): H takes s_eta0 from seta0.py's output in place of the case file's stub.

H (R-WPH's h.py, f9c4165b) reads s_eta0 per row of a WPH/1 case file, and h_conv.py has no flag for it.  This step runs
after h_conv.py and before h.py: it reads the converted case file CONV (h_conv's output) and drun's digests file of the
seta0 step, and writes a new case file OUT in which every row whose theta has a value in seta0's by_theta table carries
that value; every other row keeps the case file's value and label, and is listed.

Every check refuses (exit 8, nothing written):
  - OUT exists; CONV is not WPH/1;
  - the digests: rc != 0, the store moved, no output, or the output no longer hashes to the recorded sha256;
  - seta0's output: schema, a label that does not begin with PROVED, any check false (covers, same build as F, N0 probe,
    Lambda served on every slab, C_(E,0) meets the provider's, all finite), a by_theta row not finite;
  - the store: seta0's store digest != the digests' before digest, or != CONV's provider block (a store-read case file);
    a case file with no provider block is refused unless --stub-case (testing only);
  - s1: --s1 (exact) != the s1 seta0 used, exactly; a row whose s1 is not --s1 exactly.  seta0's s1 is the s1 file's
    binary64, so the comparison is exact (s1file.py: "It is a binary64").
The value is written as the exact decimal of seta0's binary64 upper end.  The label written is h.py's: PROVED only if
seta0's label is PROVED and fx is not FLOAT; otherwise MIXED (proved given a FLOAT input, which in h.py's order sits
between FLOAT and PROVED, so H's output can never be PROVED through it).  The full label goes into the consumers block
'F2' (key s_eta0), with the digests' and the output's sha256 and the s1, which is the form hbind.py checks for
`--input F2=DIGESTS --s1-used F2=S1`.

usage: seta0_intake.py CONV.json OUT.json --seta0 DIGESTS.json --s1 EXACT [--stub-case]
       seta0_intake.py --selftest        (needs env SETA0_TMP, an empty or new directory for its files)"""
import sys, os, json, hashlib, copy, tempfile
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))


class Refused(Exception):
    pass


def _sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def exact_dec(x):
    """the binary64 x as an exact decimal string (as h_conv.py writes)"""
    q = Fr(float(x))
    if q.denominator == 1:
        return str(q.numerator)
    k = 0; d = q.denominator
    while d % 2 == 0: d //= 2; k += 1
    while d % 5 == 0: d //= 5; k += 1
    assert d == 1
    n = q * 10 ** k
    s = str(abs(n.numerator)).rjust(k + 1, '0')
    return ('-' if n < 0 else '') + s[:-k] + '.' + s[-k:]


def _rowval(v):
    return Fr(str(v['value'])) if isinstance(v, dict) else Fr(str(v))


def intake(conv, out, digests, s1, stub_case=False):
    if os.path.lexists(out):
        raise Refused('%s exists' % out)
    C = json.load(open(conv))
    if C.get('schema') != 'WPH/1':
        raise Refused('%s is not a WPH/1 case file' % conv)
    d = json.load(open(digests))
    if d.get('rc') != 0:
        raise Refused('the seta0 run recorded rc %s, not 0' % d.get('rc'))
    if d['before']['digest'] != d['after']['digest'] or d.get('moved'):
        raise Refused('the store moved during the seta0 run')
    o = d.get('output')
    if not o or not os.path.exists(o) or d.get('output_sha256') is None or _sha(o) != d['output_sha256']:
        raise Refused('the seta0 output %s does not hash to the recorded %s' % (o, d.get('output_sha256')))
    R = json.load(open(o))
    if R.get('schema') != 'WPF2-SETA0/1':
        raise Refused('%s is not a seta0 output' % o)
    if not str(R.get('label', '')).startswith('PROVED'):
        raise Refused('seta0 label is %r' % R.get('label'))
    ck = R['checks']
    bad = [k for k in ('query_cover', 'same_build_as_F', 'n0_cover', 'ce0_meets_provider', 'all_finite') if ck.get(k) is not True]
    if ck.get('n0_slabs_empty') != 0: bad.append('n0_slabs_empty')
    if not (ck.get('n0_probe_max', 2) <= 1.0): bad.append('n0_probe_max')
    if ck.get('lambda_refused'): bad.append('lambda_refused')
    if bad:
        raise Refused('seta0 checks failed: %s' % ', '.join(bad))
    sd = R['bindings']['store_digest']['digest']
    if sd != d['before']['digest']:
        raise Refused('seta0 bound store %s, the digests say %s' % (sd[:16], d['before']['digest'][:16]))
    pv = C.get('provider')
    if pv is not None:
        if pv.get('store_digest') != sd:
            raise Refused('the case file was read from store %s, seta0 from %s' % (str(pv.get('store_digest'))[:16], sd[:16]))
    elif not stub_case:
        raise Refused('the case file carries no provider block (not read from a store); --stub-case for tests only')
    if Fr(str(s1)) != Fr(float(R['s1'])):
        raise Refused('--s1 %s is not the s1 seta0 used (%r), exactly' % (s1, R['s1']))
    fxlab = str(R.get('labels', {}).get('fx', 'FLOAT'))
    hlab = 'PROVED' if not fxlab.startswith('FLOAT') else 'MIXED'
    bt = {Fr(b['theta']): b for b in R.get('by_theta', [])}
    if R.get('by_theta_error'):
        raise Refused('seta0 by_theta failed: %s' % R['by_theta_error'])
    rep = []
    for row in C['rows']:
        th = Fr(float(row['theta']))
        if _rowval(row['s1']) != Fr(str(s1)):
            raise Refused('row %s has s1 %s, not --s1 %s' % (row.get('id'), row['s1'], s1))
        b = bt.get(th)
        if b is None:
            rep.append(dict(id=row.get('id'), theta=str(th), set=False, kept=row.get('s_eta0'))); continue
        if not b.get('all_finite') or not str(b.get('label', '')).startswith('PROVED'):
            raise Refused('seta0 at theta %s is not a proved finite bound' % th)
        rep.append(dict(id=row.get('id'), theta=str(th), set=True, s_eta0_case=row.get('s_eta0'), s_eta0=b['s_eta0']))
        row['s_eta0'] = dict(value=exact_dec(b['s_eta0']), label=hlab)
    if not any(r['set'] for r in rep):
        raise Refused('no row of the case file has a theta in seta0\'s by_theta table')
    C.setdefault('consumers', {})['F2'] = dict(
        name='F2', key='s_eta0', digests=os.path.abspath(digests), digests_sha256=_sha(digests),
        output=os.path.abspath(o), output_sha256=d['output_sha256'], store_digest=sd, rc=0, s1=str(s1),
        label=R['label'], label_h=hlab, rows=rep, code_md5=R['bindings'].get('code_md5'),
        cells_md5=R['bindings'].get('cells_md5'), cinf_md5=R['bindings'].get('cinf_md5'))
    json.dump(C, open(out, 'w'), indent=1)
    return dict(out=out, label_h=hlab, rows=rep)


# ------------------------------------------------------------------ selftest
def selftest():
    T = os.environ.get('SETA0_TMP')
    if not T:
        raise SystemExit('SETA0_TMP is required (a directory for the selftest\'s files)')
    T = os.path.join(T, 'intake_selftest'); os.makedirs(T, exist_ok=False)
    res = {}; ok_all = True
    S1 = '13421773/115343360000'                                  # a binary64-exact test value
    s1f = float(Fr(S1)); S1 = str(Fr(s1f))
    case = json.load(open(os.path.join(HERE, '..', 'in', '1DA_form_cr1.json')))
    for r in case['rows']:
        r['s1'] = dict(value=S1, label='CHOICE')
    sd = 'ab' * 32
    case_p = dict(case, provider=dict(store='/x', store_digest=sd))
    def wr(nm, obj):
        p = os.path.join(T, nm); json.dump(obj, open(p, 'w'), indent=1); return p
    conv = wr('conv.json', case_p); conv_stub = wr('conv_stub.json', case)
    seta = dict(schema='WPF2-SETA0/1', label='PROVED given s1 and fx (FLOAT inputs) and the choices named', s1=s1f,
                labels=dict(fx='FLOAT: test'), checks=dict(query_cover=True, same_build_as_F=True, n0_cover=True,
                ce0_meets_provider=True, all_finite=True, n0_slabs_empty=0, n0_probe_max=0.999, lambda_refused={}),
                bindings=dict(store_digest=dict(digest=sd), code_md5='c', cells_md5='m', cinf_md5='i'),
                by_theta=[dict(theta='11/16', s_eta0=1.234567890123e9, all_finite=True, label='PROVED given'),
                          dict(theta='1/2', s_eta0=2.5e8, all_finite=True, label='PROVED given')], by_theta_error=None)
    def mk(nm, s=None, rc=0, moved=False, alter=False):
        s = seta if s is None else s
        op = wr(nm + '_out.json', s)
        dg = dict(before=dict(digest=sd), after=dict(digest=sd if not moved else 'cd' * 32), output=op, rc=rc,
                  output_sha256=_sha(op), moved=moved)
        if alter:
            open(op, 'a').write(' ')
        return wr(nm + '.digests.json', dg)
    n = [0]
    def out():
        n[0] += 1; return os.path.join(T, 'out%d.json' % n[0])
    def refuses(name, f):
        nonlocal ok_all
        try:
            f(); r = False
        except Refused:
            r = True
        res[name] = r; ok_all &= r
    # intact: values set at matching theta only, exact decimal round trip, label MIXED (fx FLOAT), h.py accepts
    o1 = out(); r1 = intake(conv, o1, mk('good'), S1)
    C1 = json.load(open(o1))
    by = {r['id']: r for r in C1['rows']}
    set_ok = (Fr(by['th0.6875']['s_eta0']['value']) == Fr(1.234567890123e9) and by['th0.6875']['s_eta0']['label'] == 'MIXED'
              and Fr(by['th0.5']['s_eta0']['value']) == Fr(2.5e8)
              and by['th0.75']['s_eta0'] == case['rows'][3]['s_eta0'])
    import importlib.util
    sp = importlib.util.spec_from_file_location('h_wpf2', os.path.join(HERE, '..', 'in', 'h.py'))
    H = importlib.util.module_from_spec(sp); sp.loader.exec_module(H)
    hc = H.load_case(json.load(open(o1)))
    hq = [r for r in hc['rows'] if r['id'] == 'th0.6875'][0]['q']['s_eta0']
    h_ok = hq.lab == 'MIXED' and hq.hi == Fr(1.234567890123e9)
    hb = C1['consumers']['F2']
    hbind_ok = hb['output_sha256'] and hb['digests_sha256'] == _sha(os.path.join(T, 'good.digests.json')) and Fr(hb['s1']) == Fr(S1)
    res['intact'] = bool(set_ok and h_ok and hbind_ok); ok_all &= res['intact']
    # with fx PROVED the label is PROVED
    s2 = copy.deepcopy(seta); s2['labels']['fx'] = 'PROVED: test'
    o2 = out(); intake(conv, o2, mk('fxp', s2), S1)
    res['fx_proved_gives_PROVED'] = json.load(open(o2))['rows'][2]['s_eta0']['label'] == 'PROVED'; ok_all &= res['fx_proved_gives_PROVED']
    # negative controls: each must be refused
    refuses('existing_out_refused', lambda: intake(conv, o1, mk('g2'), S1))
    refuses('rc1_refused', lambda: intake(conv, out(), mk('rc1', rc=1), S1))
    refuses('moved_refused', lambda: intake(conv, out(), mk('mv', moved=True), S1))
    refuses('altered_output_refused', lambda: intake(conv, out(), mk('alt', alter=True), S1))
    s3 = copy.deepcopy(seta); s3['label'] = 'NOT PROVED: a check failed'
    refuses('not_proved_refused', lambda: intake(conv, out(), mk('np', s3), S1))
    s4 = copy.deepcopy(seta); s4['checks']['same_build_as_F'] = False
    refuses('check_false_refused', lambda: intake(conv, out(), mk('ck', s4), S1))
    s5 = copy.deepcopy(seta); s5['bindings']['store_digest']['digest'] = 'ef' * 32
    refuses('other_store_refused', lambda: intake(conv, out(), mk('os', s5), S1))
    refuses('s1_mismatch_refused', lambda: intake(conv, out(), mk('s1m'), str(Fr(S1) * 2)))
    refuses('no_provider_refused', lambda: intake(conv_stub, out(), mk('np2'), S1))
    c6 = copy.deepcopy(case_p); c6['rows'][2]['s1'] = dict(value=str(Fr(S1) / 2), label='CHOICE')
    refuses('row_s1_mismatch_refused', lambda: intake(wr('conv6.json', c6), out(), mk('r6'), S1))
    s7 = copy.deepcopy(seta); s7['by_theta'] = [dict(theta='3/5', s_eta0=1.0, all_finite=True, label='PROVED')]
    refuses('no_theta_match_refused', lambda: intake(conv, out(), mk('nt', s7), S1))
    res['PASS'] = bool(ok_all)
    return res


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--selftest']:
        r = selftest(); print(json.dumps(r, indent=1)); sys.exit(0 if r['PASS'] else 1)
    if len(a) >= 2 and '--seta0' in a and '--s1' in a:
        try:
            r = intake(a[0], a[1], a[a.index('--seta0') + 1], a[a.index('--s1') + 1], stub_case='--stub-case' in a)
        except Refused as e:
            print('REFUSED: %s' % e); sys.exit(8)
        print(json.dumps(r, indent=1, default=str)); sys.exit(0)
    print(__doc__); sys.exit(2)
