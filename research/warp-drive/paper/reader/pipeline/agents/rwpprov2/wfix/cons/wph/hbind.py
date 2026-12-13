"""WP-PROV: one H run, one target set.  Binds H's output to the store state it was formed from and to its one s1, and
refuses a certificate check that mixes runs.

Why (R-T-87 on WPH's monotonicity; lem:appc-closing, proofs/P-APPC2.md 1288 at 1d5f2e7e).  H is not monotone in its
constants: eta0^# falls as R_0 + r_M0 or L_eta rises, and rho^#'s first term then rises; rho^# is not monotone in s1.
Feeding H upper ends is sound by lem:appc-closing, provided the targets the certificates are held against (rho_t, f)
and the bounds the data are checked against (eta0 <= eta0^#, delta_w <= eps^#) all come from the same run of H with one
fixed s1.  A tighter upper end can lower a target, so a certificate that passed one run's targets must be held again
against a later run's set, or the earlier run's whole set must be kept and used as it stands.

  bind   reproduces H's output from the converted case file (h.py imported, md5 checked), checks that the store's digest
         now equals the digest h_conv.py read (and that every consumer run named with --input read the same digest
         before and after), and writes the target set: store digest, s1, picked row, rho_t, f_t, eta0^#, eps^#, the
         pins, the element targets and a set_id that is the sha256 of all of it.
  check  holds a certificate's values against one set: refuses a set whose content does not give its set_id, a
         certificate that names another set_id, an s1 other than the set's, or a missing value; then rho <= rho_t,
         f <= f_t, eta0 <= eta0^#, delta_w <= eps^#, each compared exactly.  With --store it also says whether the store
         has moved since the set was bound (a note, not a refusal: the set stays usable as a whole).

WP-PROV2 (R-WP-PROV m3, n4): with --store, --input F, --input G, --s1-used F and --s1-used G are all required; each
input's digests must say rc 0, its output must still hash to the recorded sha256, and it must be the very digests file
whose output h_conv.py read W or S_F from (the case file's 'consumers' block); each --s1-used must equal the set's s1 and
the s1 the consumer's output records.  eps_sharp is bound as H's delta budget only under H's policy delta = 'eps_bar',
where the two are the same number (h.py _row_result); a case with another policy is refused.  The set_id is the sha256
of the set without its file paths (store run directory, case, output and digests paths), so the same content bound from
another directory gives the same id; every sha256 stays in it.

R-WP-PROV2 fix (code_fix): with --store, bind (1) refuses a consumer read through --F-base/--G-base (the row would hold
the case's hand value moved by the difference to an unbound file, not the consumer's figure), and (2) redoes the
conversion: h_conv.convert from the hand case the case file records (its sha256 checked), this store, the --input
digests and the recorded s1, keys and K, into a scratch directory beside CONV, and requires the result to equal CONV
in every field but file paths (rows: K3, s1, W, S_F and their labels; elements: G_rho; consumers; provider).  So a row
edited after h_conv, a K3 or G_rho the store did not serve, or a case file written without the provider's arguments is
refused, and BOUND means every store-derived value of H's input was read from that store and those outputs.
(3) G's row constants (R-WP-G1 M2): `rowc.py hconv` sets R_rho and R_0 into the rows at G's theta after h_conv and
records consumers.rowc.  A case file that carries consumers.rowc is refused unless --rowc names that rowc.json; then its
sha256 must be the one the case file records, it must have read the set's store digest and s1, the G output it read
must still hash to its record and name the same store (before = after, not moved) and s1, the rows at its theta must
hold its R_rho and R_0, and the case file may differ from h_conv's redone output only there and in consumers.rowc.
The set records it under 'rowc'.  rowc is bound only to a store.

Exit codes: 0 bound / all hold; 1 a value exceeds its target; 3 refused.
usage: hbind.py bind CONV.json HOUT.json --out SET.json [--store RUN] [--input NAME=DIGESTS.json ...]
                     [--s1-used NAME=EXACT ...] [--rowc ROWC.json] [--h H.py]
       hbind.py check SET.json CERT.json [--store RUN]
       hbind.py selftest"""
import sys, os, json, hashlib, importlib.util, shutil, tempfile
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
HERE = os.path.dirname(os.path.abspath(__file__))
PROV = os.path.normpath(os.path.join(HERE, '..', '..', 'prov'))
sys.path.insert(0, PROV)
import rundigest

H_PATH = S + '/rwph/code_fix/wph/h.py'
H_MD5 = 'f9c4165bcd35a7f2730c3408ed102fca'
SCHEMA = 'WPPROV-HSET/1'
CERT_KEYS = (('rho', 'rho_t'), ('f', 'f_t'), ('eta0', 'eta0_sharp'), ('delta_w', 'eps_sharp'))


class Refused(Exception):
    pass


def _sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def _canon(d):
    return json.dumps(d, sort_keys=True, separators=(',', ':'))


PATHKEYS = ('path', 'run', 'digests', 'output', 'given')     # file locations: recorded, not hashed (n4)


def _nopaths(x):
    if isinstance(x, dict):
        return {k: _nopaths(v) for k, v in x.items() if k not in PATHKEYS}
    if isinstance(x, list):
        return [_nopaths(v) for v in x]
    return x


def set_id_of(st):
    body = _nopaths({k: v for k, v in st.items() if k != 'set_id'})
    return hashlib.sha256(_canon(body).encode()).hexdigest()


def _load_h(path):
    if hashlib.md5(open(path, 'rb').read()).hexdigest() != H_MD5:
        raise Refused('h.py at %s is not f9c4165b' % path)
    sys.path.insert(0, os.path.dirname(path))
    spec = importlib.util.spec_from_file_location('h_bound', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def _reconv(conv, C, store, ins, rowc_theta=None):
    """R-WP-PROV2 fix (2): the conversion redone from the recorded arguments; returns the first differing field or None"""
    import tempfile, io, contextlib
    sys.path.insert(0, HERE)
    import h_conv
    pv = C.get('provider') or {}
    a = pv.get('args')
    if not a:
        raise Refused('the case file records no h_conv arguments (written by an h_conv before R-WP-PROV2\'s fix): convert again')
    cp = a['case']['path']
    if not os.path.exists(cp) or _sha(cp) != a['case']['sha256']:
        raise Refused('the hand case %s is gone or no longer hashes to the recorded %s' % (cp, a['case']['sha256'][:16]))
    d = tempfile.mkdtemp(prefix='hbind_reconv_', dir=os.path.dirname(os.path.abspath(conv)))
    try:
        out = os.path.join(d, 'reconv.json')
        argv = [cp, out, '--store', store, '--scase', a['scase'], '--phi-stub', a['phi_stub']]
        argv += (['--expect', a['expect']] if a['expect'] else []) + (['--s1', a['s1']] if a['s1'] is not None else [])
        ins = dict(ins)
        if 'F' in ins:
            argv += ['--F', ins['F'], '--F-key', a['F_key']]
        if 'G' in ins:
            argv += ['--G', ins['G'], '--G-key', a['G_key']] + (['--G-K', a['G_K']] if a['G_K'] is not None else [])
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                h_conv.convert(argv)
        except h_conv.ConvRefused as e:
            raise Refused('the conversion, redone from the recorded arguments, is refused: %s' % e)
        except SystemExit as e:
            raise Refused('the conversion, redone from the recorded arguments, exited %s' % e.code)
        C2 = json.load(open(out))
    finally:
        shutil.rmtree(d, ignore_errors=True)

    def norm(x):
        y = json.loads(json.dumps(x)); y.get('provider', {}).pop('store', None)
        return _nopaths(y)
    Cx = json.loads(json.dumps(C))
    if rowc_theta is not None:          # (3): rowc.py hconv's change, already checked against rowc.json, is set aside
        Cx.get('consumers', {}).pop('rowc', None)
        for r1, r2 in zip(Cx['rows'], C2['rows']):
            if abs(float(r1['theta']) - float(rowc_theta)) <= 1e-12:
                for q in ('R_rho', 'R_0'):
                    if q in r2:
                        r1[q] = r2[q]
                    else:
                        r1.pop(q, None)
    A, B = norm(Cx), norm(C2)
    for k in sorted(set(A) | set(B)):
        if A.get(k) != B.get(k):
            if isinstance(A.get(k), list) and isinstance(B.get(k), list) and len(A[k]) == len(B[k]):
                i = [j for j in range(len(A[k])) if A[k][j] != B[k][j]][0]
                return '%s[%d] (%s)' % (k, i, A[k][i].get('id') if isinstance(A[k][i], dict) else '')
            return k
    return None


ROWC_SCHEMA = 'WPG1-ROWC/1'


def _rowc(C, rowc, sd, s1):
    """R-WP-PROV2 fix (3), R-WP-G1 M2: G's row constants, set into the case file by rowc.py hconv, bound as a third
    input.  Returns the set's record; raises Refused on the first failure."""
    cr = (C.get('consumers') or {}).get('rowc')
    if cr is None:
        raise Refused('--rowc names %s, but the case file carries no consumers.rowc (rowc.py hconv was not applied)' % rowc)
    Rr = json.load(open(rowc))
    if Rr.get('schema') != ROWC_SCHEMA:
        raise Refused('%s is not a %s file' % (rowc, ROWC_SCHEMA))
    if _sha(rowc) != cr.get('sha256'):
        raise Refused('the case file carries rowc %s, not %s' % (str(cr.get('sha256'))[:16], _sha(rowc)[:16]))
    if Rr.get('store_digest') != sd['digest']:
        raise Refused('rowc read store %s, not the set\'s store %s' % (str(Rr.get('store_digest'))[:16], sd['digest'][:16]))
    s1r = (Rr.get('s1') or {}).get('s1')
    if s1r is None or Fr(str(s1r)) != Fr(str(s1)):
        raise Refused('rowc was formed with s1 %s, not the set\'s s1 %s' % (s1r, s1))
    g = Rr.get('G') or {}
    gp = g.get('given')
    if not gp or not os.path.exists(gp) or _sha(gp) != g.get('given_sha256'):
        raise Refused('the G output rowc read (%s) is missing or no longer hashes to its record' % gp)
    o = json.load(open(gp))
    sb, sa = (o.get('store_before') or {}).get('digest'), (o.get('store_after') or {}).get('digest')
    if sb != sd['digest'] or sa != sd['digest'] or o.get('store_moved') is not False:
        raise Refused('the G output rowc read names store %s .. %s (moved %s), not the set\'s %s'
                      % (str(sb)[:16], str(sa)[:16], o.get('store_moved'), sd['digest'][:16]))
    gs1 = (o.get('s1_used') or {}).get('s1')
    if gs1 is None or Fr(str(gs1)) != Fr(str(s1)):
        raise Refused('the G output rowc read used s1 %s, not the set\'s s1 %s' % (gs1, s1))
    if g.get('digests'):
        d = json.load(open(g['digests']))
        if (_sha(g['digests']) != g.get('digests_sha256') or d.get('rc') != 0 or d.get('moved')
                or d['before']['digest'] != sd['digest'] or d['after']['digest'] != sd['digest']
                or os.path.abspath(d.get('output') or '') != os.path.abspath(gp) or d.get('output_sha256') != g['given_sha256']):
            raise Refused('the digests file of the G output rowc read does not bind it to the set\'s store')
    rows = [r for r in C['rows'] if abs(float(r['theta']) - float(Rr['theta'])) <= 1e-12]
    if not rows:
        raise Refused('no row of the case file is at rowc\'s theta %s' % Rr['theta'])
    for r in rows:
        for q in ('R_rho', 'R_0'):
            if r.get(q) != dict(value=Rr['rows'][q]['hi'], label=Rr['rows'][q]['label']):
                raise Refused('row %s: %s is %s, not rowc\'s' % (r.get('id'), q, r.get(q)))
    return dict(path=os.path.abspath(rowc), sha256=_sha(rowc), store_digest=Rr['store_digest'], s1=str(Fr(str(s1r))),
                theta=Rr['theta'], G=dict(output=gp, output_sha256=g['given_sha256'], digests_sha256=g.get('digests_sha256')),
                R_rho=dict(hi=Rr['rows']['R_rho']['hi'], label=Rr['rows']['R_rho']['label']),
                R_0=dict(hi=Rr['rows']['R_0']['hi'], label=Rr['rows']['R_0']['label']))


def bind(conv, hout, store=None, inputs=(), hpath=H_PATH, s1_used=(), rowc=None):
    C = json.load(open(conv)); HO = json.load(open(hout))
    H = _load_h(hpath)
    rep = H.report(H.load_case(json.load(open(conv))), H.run_case(H.load_case(json.load(open(conv)))))
    if json.loads(json.dumps(rep)) != HO:
        raise Refused('H output %s is not h.py\'s output on %s' % (hout, conv))
    pv = C.get('provider')
    hc = H.load_case(json.load(open(conv)))
    if hc['policy'].get('delta') != 'eps_bar':
        raise Refused('the case\'s policy delta is %r: eps_sharp (H\'s delta budget) is eps_bar only under delta = \'eps_bar\''
                      % (hc['policy'].get('delta'),))
    cons = C.get('consumers', {})
    if store is not None:
        need = [nm for nm in ('F', 'G') if nm not in dict(inputs)] + ['s1-used ' + nm for nm in ('F', 'G') if nm not in dict(s1_used)]
        if need:
            raise Refused('a store-read set binds F\'s and G\'s runs: missing %s' % ', '.join(need))
        if pv is None:
            raise Refused('the case file carries no provider block: it was not read from a store')
        now = rundigest.store_digest(store)['digest']
        if now != pv['store_digest']:
            raise Refused('store moved since h_conv read it: %s -> %s' % (pv['store_digest'], now))
        sd = dict(run=os.path.abspath(store), digest=now)
    else:
        if pv is not None:
            raise Refused('the case file was read from a store: bind it with --store')
        if 'rowc' in cons or rowc is not None:      # R-WP-PROV2 fix (3)
            raise Refused('G\'s row constants (consumers.rowc) are bound only to a store: bind with --store and --rowc')
        sd = None                                   # a stub run: bound to no store
    ins = []
    for name, fn in inputs:
        d = json.load(open(fn))
        b, a_ = d['before']['digest'], d['after']['digest']
        if sd is None or b != sd['digest'] or a_ != sd['digest']:
            raise Refused('input %s read %s .. %s, not the set\'s store %s' % (name, b, a_, sd and sd['digest']))
        if d.get('rc') != 0:
            raise Refused('input %s: the run recorded rc %s, not 0' % (name, d.get('rc')))
        out = d.get('output')
        if not out or d.get('output_sha256') is None or not os.path.exists(out) or _sha(out) != d['output_sha256']:
            raise Refused('input %s: the output %s does not hash to the recorded %s' % (name, out, d.get('output_sha256')))
        cr = cons.get(name)
        if cr is None or cr.get('digests_sha256') != _sha(fn) or cr.get('output_sha256') != d['output_sha256']:
            raise Refused('input %s: %s is not the digests file whose output h_conv read (case file: %s)'
                          % (name, fn, cr and cr.get('digests_sha256')))
        ins.append(dict(name=name, digests=os.path.abspath(fn), digests_sha256=_sha(fn), output=out,
                        output_sha256=d.get('output_sha256'), key=cr.get('key'), log10=cr.get('log10'), s1=cr.get('s1'),
                        moved_by_dec=cr.get('moved_by_dec'), base_sha256=(cr.get('base') or {}).get('output_sha256')))
    t = HO['targets']; kp = HO['picked_row']
    row = [r for r in HO['rows'] if r['id'] == kp][0]
    if Fr(row['budgets']['delta']) != Fr(row['budgets']['eps_bar']) or Fr(t['delta_budget']) != Fr(row['budgets']['eps_bar']):
        raise Refused('the picked row\'s delta budget %s is not its eps_bar %s' % (row['budgets']['delta'], row['budgets']['eps_bar']))
    st = dict(schema=SCHEMA, store=sd, inputs=ins,
              h=dict(path=hpath, md5=H_MD5), conv=dict(path=os.path.abspath(conv), sha256=_sha(conv)),
              hout=dict(path=os.path.abspath(hout), sha256=_sha(hout)),
              picked_row=kp, s1=t['choices']['s1']['exact'],
              s_flat=t['choices'].get('s_flat', {}).get('exact'),
              targets=dict(rho_t=str(Fr(row['budgets']['rho']) / 10), f_t=str(Fr(row['budgets']['f']) / 10),
                           eta0_sharp=t['eta0_budget'], eps_sharp=t['delta_budget'], eps_sharp_is='eps_bar (policy delta = eps_bar)',
                           pin_rho_t=t['pin_rho_t'], pin_f=t['pin_f'], label=t['label'],
                           all_hypotheses_hold=t['all_hypotheses_hold']),
              elements=HO.get('elements', []))
    # one s1 everywhere: each consumer run that formed a constant with s1 (F's W, G's S_F) names the s1 it used, exactly
    for name, v in s1_used:
        if Fr(str(v)) != Fr(st['s1']):
            raise Refused('%s was formed with s1 %s, not the set\'s s1 %s' % (name, v, st['s1']))
        rec = cons.get(name, {}).get('s1')
        if store is not None and (rec is None or Fr(str(rec)) != Fr(st['s1'])):
            raise Refused('%s\'s output records s1 %s, not the set\'s s1 %s' % (name, rec, st['s1']))
    st['s1_used'] = [dict(name=n, s1=str(Fr(str(v)))) for n, v in s1_used]
    if store is not None:                                       # R-WP-PROV2 fix
        based = [nm for nm, cr in cons.items() if 'base' in cr]
        if based:
            raise Refused('%s read through a base output: with a store the row must hold the consumer\'s own figure' % ', '.join(based))
        if 'rowc' in cons and rowc is None:                     # fix (3), R-WP-G1 M2
            raise Refused('the case file carries G\'s row constants (consumers.rowc, set by rowc.py hconv): name that rowc.json '
                          'with --rowc, or R_rho and R_0 reach H bound to no store digest and no s1')
        if rowc is not None:
            st['rowc'] = _rowc(C, rowc, sd, st['s1'])
        why = _reconv(conv, C, store, inputs, st['rowc']['theta'] if rowc is not None else None)
        if why:
            raise Refused('the case file is not what h_conv writes from its recorded hand case, this store and these runs: '
                          '%s differs' % why)
        st['reconv'] = 'equal: h_conv redone from the recorded arguments on this store and these runs'
    st['set_id'] = set_id_of(st)
    return st


def check(st, cert, store=None):
    if st.get('schema') != SCHEMA or set_id_of(st) != st.get('set_id'):
        raise Refused('the target set does not give its own set_id (altered after binding)')
    if cert.get('set_id') != st['set_id']:
        raise Refused('mixed runs: the certificate names set %s, these targets are set %s' % (cert.get('set_id'), st['set_id']))
    if Fr(str(cert.get('s1'))) != Fr(st['s1']):
        raise Refused('s1 %s is not the set\'s s1 %s: one fixed s1 is used everywhere' % (cert.get('s1'), st['s1']))
    v = cert.get('values', {})
    miss = [k for k, _ in CERT_KEYS if k not in v]
    if miss:
        raise Refused('the certificate states no %s: lem:appc-closing needs all four' % ', '.join(miss))
    res = {}
    for k, tk in CERT_KEYS:
        x, T = Fr(str(v[k])), Fr(st['targets'][tk])
        res[k] = dict(value=str(v[k]), target=tk, holds=x <= T)
    note = None
    if store is not None and st['store'] is not None:
        now = rundigest.store_digest(store)['digest']
        if now != st['store']['digest']:
            note = ('the store has moved since this set was bound (%s -> %s). The set stays usable as a whole; no value '
                    'from a later run may be mixed into it, and to use the later run H is run on it, a new set is bound '
                    'and the certificate is held again against that set.' % (st['store']['digest'][:12], now[:12]))
    return res, note


def _main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    try:
        if argv[1] == 'bind':
            conv, hout = argv[2], argv[3]
            out = argv[argv.index('--out') + 1]
            store = argv[argv.index('--store') + 1] if '--store' in argv else None
            hp = argv[argv.index('--h') + 1] if '--h' in argv else H_PATH
            ins = [tuple(argv[i + 1].split('=', 1)) for i, x in enumerate(argv) if x == '--input']
            su = [tuple(argv[i + 1].split('=', 1)) for i, x in enumerate(argv) if x == '--s1-used']
            rc_ = argv[argv.index('--rowc') + 1] if '--rowc' in argv else None
            st = bind(conv, hout, store, ins, hp, su, rc_)
            open(out, 'w').write(json.dumps(st, indent=1) + '\n')
            print('BOUND set %s: store %s, s1 %s, row %s, rho_t 10^(%s), f 10^(%s), eta0# %s, eps# %s'
                  % (st['set_id'][:16], st['store']['digest'][:16] if st['store'] else 'none (stub)', st['s1'],
                     st['picked_row'], st['targets']['pin_rho_t'], st['targets']['pin_f'],
                     st['targets']['eta0_sharp'], st['targets']['eps_sharp'])
                  + (', rowc %s' % st['rowc']['sha256'][:16] if st.get('rowc') else ''))
            return 0
        if argv[1] == 'check':
            st = json.load(open(argv[2])); cert = json.load(open(argv[3]))
            store = argv[argv.index('--store') + 1] if '--store' in argv else None
            res, note = check(st, cert, store)
            ok = all(r['holds'] for r in res.values())
            print(('HOLDS' if ok else 'FAILS') + ' against set %s: ' % st['set_id'][:16]
                  + '; '.join('%s %s' % (k, 'ok' if r['holds'] else 'OVER') for k, r in res.items()))
            if note:
                print('NOTE ' + note)
            return 0 if ok else 1
        if argv[1] == 'selftest':
            return selftest()
    except Refused as r:
        print('REFUSED %s' % r)
        return 3
    print(__doc__); return 2


def selftest():
    """negative controls on a stub set and on a store-bound set over a copy of the pilot store"""
    import subprocess
    n = [0, 0]

    def ok(name, cond):
        n[0] += 1; n[1] += (not cond)
        print('%-4s %s' % ('ok' if cond else 'FAIL', name))

    d = tempfile.mkdtemp(prefix='hbind_', dir=os.path.join(os.path.dirname(PROV), 'test'))
    try:
        case = S + '/rwph/code_fix/wph/cases/1DA_form_cr1.json'
        H = _load_h(H_PATH)
        hout = os.path.join(d, 'hout.json')
        open(hout, 'w').write(json.dumps(H.report(H.load_case(json.load(open(case))),
                                                  H.run_case(H.load_case(json.load(open(case))))), indent=1) + '\n')
        st = bind(case, hout)
        ok('stub bind: store none, s1 and targets from the picked row', st['store'] is None and st['picked_row'] == 'th0.6875')
        ok('stub bind: pins (-20.47, -20.62)', (st['targets']['pin_rho_t'], st['targets']['pin_f']) == ('-20.47', '-20.62'))
        T = st['targets']
        good = dict(set_id=st['set_id'], s1=st['s1'], values=dict(rho=T['rho_t'], f=T['f_t'], eta0=T['eta0_sharp'], delta_w=T['eps_sharp']))
        r, _ = check(st, good); ok('values at the targets hold', all(x['holds'] for x in r.values()))
        over = json.loads(json.dumps(good)); over['values']['rho'] = str(Fr(T['rho_t']) * Fr(1000001, 1000000))
        r, _ = check(st, over); ok('rho above rho_t fails', not r['rho']['holds'] and r['f']['holds'])

        def refuses(name, f):
            try:
                f(); ok(name, False)
            except Refused as e:
                ok(name + ' [%s]' % str(e)[:72], True)
        bad = json.loads(json.dumps(good)); bad['set_id'] = '0' * 64
        refuses('a certificate naming another set is refused', lambda: check(st, bad))
        bad = json.loads(json.dumps(good)); bad['s1'] = str(Fr(st['s1']) * 2)
        refuses('another s1 is refused', lambda: check(st, bad))
        bad = json.loads(json.dumps(good)); bad['values'].pop('delta_w')
        refuses('a missing value is refused', lambda: check(st, bad))
        t2 = json.loads(json.dumps(st)); t2['targets']['rho_t'] = str(Fr(T['rho_t']) * 10)
        refuses('a target raised after binding is refused', lambda: check(t2, good))
        hb = os.path.join(d, 'hout_bad.json'); o = json.load(open(hout)); o['targets']['pin_f'] = '-20.00'
        open(hb, 'w').write(json.dumps(o))
        refuses('an H output not reproduced from its case is refused', lambda: bind(case, hb))
        # a store-bound set over a copy of the pilot store, with F's and G's runs bound (WP-PROV2: m3, n4)
        src = S + '/wpprov/pilot/tB2b'; run = os.path.join(d, 'tB2b'); shutil.copytree(src, run)
        sys.path.insert(0, HERE); import h_conv
        import io, contextlib
        q1 = Fr(0.00011636501258745998); s1x = '%d/%d' % (q1.numerator, q1.denominator)
        dg = rundigest.store_digest(run)
        fo = os.path.join(d, 'F.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=11.9), s1_exact=s1x), open(fo, 'w'))
        go = os.path.join(d, 'G.json'); json.dump(dict(steps=[dict(K=50, wpp=dict(SF_o=14.6))], s1_used=dict(s1=s1x)), open(go, 'w'))

        def dig(nm, out, rc=0, before=dg, after=dg):
            p = os.path.join(d, nm + '.digests.json')
            json.dump(dict(before=before, after=after, output=out, rc=rc, output_sha256=hashlib.sha256(open(out, 'rb').read()).hexdigest(),
                           moved=before['digest'] != after['digest']), open(p, 'w'))
            return p
        fd, gd = dig('F', fo), dig('G', go)

        def conv_of(out, extra):
            with contextlib.redirect_stdout(io.StringIO()):
                h_conv.convert([case, out, '--store', run, '--expect', 'tB2', '--s1', s1x] + extra)
            ho = out.replace('.json', '_h.json')
            open(ho, 'w').write(json.dumps(H.report(H.load_case(json.load(open(out))), H.run_case(H.load_case(json.load(open(out))))), indent=1) + '\n')
            return ho
        FX = h_conv.served_fixture(case); FX.__enter__()             # R-WP-PROV2: served values (test fixture only)
        conv = os.path.join(d, 'conv.json'); hout2 = conv_of(conv, ['--F', fd, '--G', gd])
        ok('h_conv with a store writes the provider and consumers blocks',
           'provider' in json.load(open(conv)) and set(json.load(open(conv))['consumers']) == {'F', 'G'})
        INS = [('F', fd), ('G', gd)]; S1U = [('F', s1x), ('G', s1x)]
        refuses('a store-read case bound without --store is refused', lambda: bind(conv, hout2))
        refuses('a store-read set with no --input is refused', lambda: bind(conv, hout2, run, s1_used=S1U))
        refuses('a store-read set with --input F only is refused', lambda: bind(conv, hout2, run, [('F', fd)], s1_used=S1U))
        refuses('a store-read set with no --s1-used is refused', lambda: bind(conv, hout2, run, INS))
        refuses('a store-read set with --s1-used G missing is refused', lambda: bind(conv, hout2, run, INS, s1_used=[('F', s1x)]))
        # h_conv refuses a store that moves during its read (the second digest differs): simulated in-process
        real = rundigest.store_digest; calls = [0]

        def moving(run_):
            calls[0] += 1; dd = real(run_)
            if calls[0] == 2:
                dd['digest'] = 'e' * 64
            return dd
        conv3 = os.path.join(d, 'conv3.json'); argv0 = sys.argv
        rundigest.store_digest = moving; sys.argv = ['h_conv.py', case, conv3, '--store', run, '--expect', 'tB2']
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                h_conv.main()
            code = 0
        except SystemExit as e:
            code = e.code
        finally:
            rundigest.store_digest = real; sys.argv = argv0
        ok('h_conv refuses a store that moved during its read and writes no case file',
           code == 3 and not os.path.exists(conv3) and 'store moved' in json.load(open(conv3.replace('.json', '') + '.prov.json'))['refusals'][-1])
        st2 = bind(conv, hout2, run, INS, s1_used=S1U)
        ok('bound with F and G: the store digest h_conv read, both outputs\' sha256 and values in the set',
           st2['store']['digest'] == json.load(open(conv))['provider']['store_digest']
           and [i['output_sha256'] for i in st2['inputs']] == [json.load(open(fd))['output_sha256'], json.load(open(gd))['output_sha256']]
           and st2['inputs'][0]['log10'] == 11.9)
        ok('eps_sharp is bound as eps_bar under the default policy', st2['targets']['eps_sharp_is'].startswith('eps_bar'))
        other = json.loads(json.dumps(dg)); other['digest'] = 'f' * 64
        refuses('an input whose store moved is refused', lambda: bind(conv, hout2, run, [('F', fd), ('G', dig('Gm', go, after=other))], s1_used=S1U))
        refuses('an input with rc 1 is refused', lambda: bind(conv, hout2, run, [('F', dig('Fr', fo, rc=1)), ('G', gd)], s1_used=S1U))
        fo2 = os.path.join(d, 'F2.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=11.0), s1_exact=s1x), open(fo2, 'w'))
        refuses('an input other than the run h_conv read W from is refused', lambda: bind(conv, hout2, run, [('F', dig('F2', fo2)), ('G', gd)], s1_used=S1U))
        sav = open(fo).read(); json.dump(dict(log10W=dict(entry_txtPi1L2=10.0), s1_exact=s1x), open(fo, 'w'))
        refuses('an output changed after the run is refused', lambda: bind(conv, hout2, run, INS, s1_used=S1U))
        open(fo, 'w').write(sav)
        refuses('a consumer that used another s1 is refused', lambda: bind(conv, hout2, run, INS, s1_used=[('F', s1x), ('G', '0.0001')]))
        cx = json.load(open(conv)); cx['consumers']['G']['s1'] = '1/10000'; conv6 = os.path.join(d, 'conv6.json'); json.dump(cx, open(conv6, 'w'))
        refuses('a typed s1 that is not the s1 the output records is refused', lambda: bind(conv6, hout2, run, INS, s1_used=S1U))
        cp = json.load(open(conv)); cp['policy'] = dict(delta='1e-40'); conv5 = os.path.join(d, 'conv5.json'); json.dump(cp, open(conv5, 'w'))
        hout5 = os.path.join(d, 'conv5_h.json')
        open(hout5, 'w').write(json.dumps(H.report(H.load_case(cp), H.run_case(H.load_case(cp))), indent=1) + '\n')
        refuses('a case whose policy delta is not eps_bar is refused (eps_sharp would not be eps_bar)', lambda: bind(conv5, hout5, run, INS, s1_used=S1U))
        # R-WP-PROV2: the rows are what h_conv writes from this store and these runs, or the bind is refused
        def edited(nm, f):
            cx = json.load(open(conv)); f(cx); p_ = os.path.join(d, nm + '.json'); json.dump(cx, open(p_, 'w'), indent=1)
            h_ = p_.replace('.json', '_h.json')
            open(h_, 'w').write(json.dumps(H.report(H.load_case(json.load(open(p_))), H.run_case(H.load_case(json.load(open(p_))))), indent=1) + '\n')
            return p_, h_
        def setw(cx):
            for r_ in cx['rows']:
                r_['W'] = dict(value='1000', label='FLOAT')
        refuses('[R] rows\' W edited after h_conv (consumers block intact) is refused', lambda: bind(*edited('ed_w', setw), run, INS, s1_used=S1U))
        def setk(cx):
            cx['rows'][2]['K3'] = dict(value='2749.647', label='PROVED')
        refuses('[R] a row\'s K3 edited after h_conv is refused', lambda: bind(*edited('ed_k', setk), run, INS, s1_used=S1U))
        def setg(cx):
            cx['elements'][0]['G_rho'] = dict(value='1', label='PROVED')
        refuses('[R] an element\'s G_rho edited after h_conv is refused', lambda: bind(*edited('ed_g', setg), run, INS, s1_used=S1U))
        def setb(cx):
            fb_ = os.path.join(d, 'Fb_any.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=9.0), s1_exact=s1x), open(fb_, 'w'))
            cx['consumers']['F']['base'] = dict(output=fb_, output_sha256=hashlib.sha256(open(fb_, 'rb').read()).hexdigest(), log10=9.0, s1=s1x)
            cx['consumers']['F']['moved_by_dec'] = 2.9
        refuses('[R] a consumer read through a base output is refused', lambda: bind(*edited('ed_b', setb), run, INS, s1_used=S1U))
        def seta(cx):
            cx['provider'].pop('args')
        refuses('[R] a case file without the provider\'s arguments is refused', lambda: bind(*edited('ed_a', seta), run, INS, s1_used=S1U))
        # R-WP-PROV2 fix (3), R-WP-G1 M2: G's row constants set by rowc.py hconv after h_conv, bound as a third input.
        # rowc_set below writes what rowc.py hconv (R-WP-G1's d73256cb) writes; the G output is a minimal stand-in.
        g1 = os.path.join(d, 'G1.json')

        def g1_out(fn, sd_=dg['digest'], moved=False, s1_=s1x):
            json.dump(dict(store_before=dict(digest=sd_), store_after=dict(digest=sd_), store_moved=moved, s1_used=dict(s1=s1_),
                           r_w=dict(phi=dict(R=1.8e17, label='FLOAT'))), open(fn, 'w'))
            return fn
        g1_out(g1)

        def mk_rowc(nm, sd_=dg['digest'], s1_=s1x, g_=g1, R0='7425963226041665536'):
            p_ = os.path.join(d, nm + '.json')
            json.dump(dict(schema=ROWC_SCHEMA, G=dict(given=g_, given_sha256=_sha(g_)), s1=dict(s1=s1_), store_digest=sd_,
                           theta='0.6875', rows=dict(R_rho=dict(hi='90915464972367167488', label='FLOAT'),
                                                     R_0=dict(hi=R0, label='FLOAT'))), open(p_, 'w'), indent=1)
            return p_

        def rowc_set(nm, rowc_p, after=None):
            cx = json.load(open(conv)); Rr = json.load(open(rowc_p)); rep_ = []
            for r_ in cx['rows']:
                if abs(float(r_['theta']) - float(Rr['theta'])) > 1e-12:
                    rep_.append(dict(theta=r_['theta'], set=[])); continue
                for q in ('R_rho', 'R_0'):
                    r_[q] = dict(value=Rr['rows'][q]['hi'], label=Rr['rows'][q]['label'])
                rep_.append(dict(theta=r_['theta'], set=['R_rho', 'R_0']))
            cx.setdefault('consumers', {})['rowc'] = dict(path=os.path.abspath(rowc_p), sha256=_sha(rowc_p), rows=rep_)
            if after:
                after(cx)
            p_ = os.path.join(d, nm + '.json'); json.dump(cx, open(p_, 'w'), indent=1)
            h_ = p_.replace('.json', '_h.json')
            open(h_, 'w').write(json.dumps(H.report(H.load_case(json.load(open(p_))), H.run_case(H.load_case(json.load(open(p_))))), indent=1) + '\n')
            return p_, h_
        rc0 = mk_rowc('rowc'); cg, hg = rowc_set('conv_g', rc0)
        stg = bind(cg, hg, run, INS, s1_used=S1U, rowc=rc0)
        hgo = json.load(open(hg)); th_ = [r_ for r_ in json.load(open(cg))['rows'] if abs(float(r_['theta']) - 0.6875) < 1e-12][0]
        ok('[R] G\'s rows bound with --rowc: rowc\'s sha256, store digest, s1 and R_rho, R_0 in the set; the row at 11/16 holds them',
           stg['rowc']['sha256'] == _sha(rc0) and stg['rowc']['store_digest'] == dg['digest'] and Fr(stg['rowc']['s1']) == Fr(s1x)
           and stg['rowc']['R_0']['hi'] == '7425963226041665536' and th_['R_0']['value'] == '7425963226041665536'
           and stg['set_id'] != st2['set_id'])
        refuses('[R] G\'s rows in the case file with no --rowc are refused (an unbound rowc)', lambda: bind(cg, hg, run, INS, s1_used=S1U))
        refuses('[R] --rowc on a case file that carries no consumers.rowc is refused', lambda: bind(conv, hout2, run, INS, s1_used=S1U, rowc=rc0))
        rc_b = mk_rowc('rowc_b', sd_='f' * 64); cb_, hb_ = rowc_set('conv_gb', rc_b)
        refuses('[R] a rowc read on another store is refused', lambda: bind(cb_, hb_, run, INS, s1_used=S1U, rowc=rc_b))
        rc_s = mk_rowc('rowc_s', s1_='1/10000'); cs_, hs_ = rowc_set('conv_gs', rc_s)
        refuses('[R] a rowc formed at another s1 is refused', lambda: bind(cs_, hs_, run, INS, s1_used=S1U, rowc=rc_s))
        rc_o = mk_rowc('rowc_o', R0='1')
        refuses('[R] a rowc.json other than the one the case file records is refused', lambda: bind(cg, hg, run, INS, s1_used=S1U, rowc=rc_o))
        g1m = g1_out(os.path.join(d, 'G1m.json'), moved=True); rc_m = mk_rowc('rowc_m', g_=g1m); cm_, hm_ = rowc_set('conv_gm', rc_m)
        refuses('[R] a rowc whose G run saw the store move is refused', lambda: bind(cm_, hm_, run, INS, s1_used=S1U, rowc=rc_m))
        sav1 = open(g1).read(); g1_out(g1, s1_='1/3')
        refuses('[R] a rowc whose G output changed after it was read is refused', lambda: bind(cg, hg, run, INS, s1_used=S1U, rowc=rc0))
        open(g1, 'w').write(sav1)

        def r0_more(cx):
            for r_ in cx['rows']:
                if abs(float(r_['theta']) - 0.6875) < 1e-12:
                    r_['R_0'] = dict(value='1', label='FLOAT')
        ce_, he_ = rowc_set('conv_ge', rc0, r0_more)
        refuses('[R] a row at rowc\'s theta holding other than rowc\'s R_0 is refused', lambda: bind(ce_, he_, run, INS, s1_used=S1U, rowc=rc0))

        def other_row(cx):
            cx['rows'][0]['R_rho'] = dict(value='1', label='FLOAT')
        co_, ho_ = rowc_set('conv_go', rc0, other_row)
        refuses('[R] R_rho changed at a row rowc does not set is refused', lambda: bind(co_, ho_, run, INS, s1_used=S1U, rowc=rc0))
        ok('[R] ... and the honest rowc case still binds after those (G output restored)', bind(cg, hg, run, INS, s1_used=S1U, rowc=rc0)['set_id'] == stg['set_id'])
        # n4: the same content bound from another directory gives the same set_id; a changed sha256 does not
        d2 = os.path.join(d, 'elsewhere'); os.makedirs(d2)
        run2 = os.path.join(d2, 'storecopy'); shutil.copytree(run, run2)
        for f_ in ('conv.json', 'conv_h.json', 'F.digests.json', 'G.digests.json'):
            shutil.copy(os.path.join(d, f_), d2)
        st3 = bind(os.path.join(d2, 'conv.json'), os.path.join(d2, 'conv_h.json'), run2,
                   [('F', os.path.join(d2, 'F.digests.json')), ('G', os.path.join(d2, 'G.digests.json'))], s1_used=S1U)
        ok('n4: bound from another directory (store, case, H output and digests copied) the set_id is the same',
           st3['set_id'] == st2['set_id'] and st3['store']['run'] != st2['store']['run'])
        t3 = json.loads(json.dumps(st2)); t3['inputs'][0]['output_sha256'] = '0' * 64
        ok('n4: a changed sha256 changes the set_id', set_id_of(t3) != st2['set_id'])
        t4 = json.loads(json.dumps(st2)); t4['store']['run'] = '/elsewhere'; t4['conv']['path'] = '/x'
        ok('n4: a changed path does not', set_id_of(t4) == st2['set_id'])
        # h_conv --s1 sets every row's s1, and H's set carries it
        conv4 = os.path.join(d, 'conv4.json')
        subprocess.run([sys.executable, os.path.join(HERE, 'h_conv.py'), case, conv4, '--s1', '1/10000'], capture_output=True)
        hout4 = os.path.join(d, 'hout4.json')
        open(hout4, 'w').write(json.dumps(H.report(H.load_case(json.load(open(conv4))),
                                                   H.run_case(H.load_case(json.load(open(conv4))))), indent=1) + '\n')
        ok('h_conv --s1 fixes the s1 the set is bound with', Fr(bind(conv4, hout4)['s1']) == Fr(1, 10000))
        # the store gains a complete record: the digest moves
        g = os.path.join(run, 'store', 'gphi'); os.makedirs(g, exist_ok=True)
        fn = os.path.join(g, 'el_9_9.npz'); open(fn, 'wb').write(b'x')
        open(fn + '.sha256', 'w').write(hashlib.sha256(b'x').hexdigest() + '\n')
        refuses('binding after the store moved is refused', lambda: bind(conv, hout2, run, INS, s1_used=S1U))
        T2 = st2['targets']
        g2 = dict(set_id=st2['set_id'], s1=st2['s1'], values=dict(rho=T2['rho_t'], f=T2['f_t'], eta0=T2['eta0_sharp'], delta_w=T2['eps_sharp']))
        r, note = check(st2, g2, run)
        ok('a check after the store moved still holds against its own set, with a note', all(x['holds'] for x in r.values()) and note)
        refuses('the stub set\'s certificate is refused against the store set', lambda: check(st2, good))
        # an incomplete file (no .sha256, a disagreeing one, an empty one) is not in the digest (n2)
        before = rundigest.store_digest(run)['digest']
        fn2 = os.path.join(g, 'el_8_8.npz'); open(fn2, 'wb').write(b'y')
        dd = rundigest.store_digest(run)
        ok('a file without its .sha256 is named incomplete and leaves the digest unchanged',
           dd['digest'] == before and any(x['path'].endswith('el_8_8.npz') for x in dd['incomplete']))
        open(fn2 + '.sha256', 'w').write('0' * 64 + '\n')
        dd = rundigest.store_digest(run)
        ok('a file whose .sha256 disagrees is named incomplete and leaves the digest unchanged',
           dd['digest'] == before and any(x['path'].endswith('el_8_8.npz') and x['recorded'] == '0' * 64 for x in dd['incomplete']))
        for body, what in (('', 'empty'), ('  \n', 'whitespace-only')):
            open(fn2 + '.sha256', 'w').write(body)
            try:
                dd = rundigest.store_digest(run); fine = True
            except Exception:
                fine = False
            ok('n2: an %s .sha256 is named incomplete (no crash) and leaves the digest unchanged' % what,
               fine and dd['digest'] == before and any(x['path'].endswith('el_8_8.npz') and x['recorded'] is None for x in dd['incomplete']))
        p = subprocess.run([sys.executable, os.path.join(PROV, 'rundigest.py'), run, '--out', os.path.join(d, 'dg.json')], capture_output=True, text=True)
        ok('n2: rundigest.py exits 0 on the run with the empty .sha256', p.returncode == 0)
    finally:
        try:
            FX.__exit__()
        except NameError:
            pass
        shutil.rmtree(d)
    print('%d checks, %d failed' % (n[0], n[1]))
    return 1 if n[1] else 0


if __name__ == '__main__':
    sys.exit(_main(sys.argv))
