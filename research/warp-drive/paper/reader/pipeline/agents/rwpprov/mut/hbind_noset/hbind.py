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

Exit codes: 0 bound / all hold; 1 a value exceeds its target; 3 refused.
usage: hbind.py bind CONV.json HOUT.json --out SET.json [--store RUN] [--input NAME=DIGESTS.json ...]
                     [--s1-used NAME=EXACT ...] [--h H.py]
       hbind.py check SET.json CERT.json [--store RUN]
       hbind.py selftest"""
import sys, os, json, hashlib, importlib.util, shutil, tempfile
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpprov/w/prov')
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


def set_id_of(st):
    body = {k: v for k, v in st.items() if k != 'set_id'}
    return hashlib.sha256(_canon(body).encode()).hexdigest()


def _load_h(path):
    if hashlib.md5(open(path, 'rb').read()).hexdigest() != H_MD5:
        raise Refused('h.py at %s is not f9c4165b' % path)
    sys.path.insert(0, os.path.dirname(path))
    spec = importlib.util.spec_from_file_location('h_bound', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def bind(conv, hout, store=None, inputs=(), hpath=H_PATH, s1_used=()):
    C = json.load(open(conv)); HO = json.load(open(hout))
    H = _load_h(hpath)
    rep = H.report(H.load_case(json.load(open(conv))), H.run_case(H.load_case(json.load(open(conv)))))
    if json.loads(json.dumps(rep)) != HO:
        raise Refused('H output %s is not h.py\'s output on %s' % (hout, conv))
    pv = C.get('provider')
    if store is not None:
        if pv is None:
            raise Refused('the case file carries no provider block: it was not read from a store')
        now = rundigest.store_digest(store)['digest']
        if now != pv['store_digest']:
            raise Refused('store moved since h_conv read it: %s -> %s' % (pv['store_digest'], now))
        sd = dict(run=os.path.abspath(store), digest=now)
    else:
        if pv is not None:
            raise Refused('the case file was read from a store: bind it with --store')
        sd = None                                   # a stub run: bound to no store
    ins = []
    for name, fn in inputs:
        d = json.load(open(fn))
        b, a_ = d['before']['digest'], d['after']['digest']
        if sd is None or b != sd['digest'] or a_ != sd['digest']:
            raise Refused('input %s read %s .. %s, not the set\'s store %s' % (name, b, a_, sd and sd['digest']))
        ins.append(dict(name=name, digests=fn, digests_sha256=_sha(fn), output=d.get('output'),
                        output_sha256=d.get('output_sha256')))
    t = HO['targets']; kp = HO['picked_row']
    row = [r for r in HO['rows'] if r['id'] == kp][0]
    st = dict(schema=SCHEMA, store=sd, inputs=ins,
              h=dict(path=hpath, md5=H_MD5), conv=dict(path=os.path.abspath(conv), sha256=_sha(conv)),
              hout=dict(path=os.path.abspath(hout), sha256=_sha(hout)),
              picked_row=kp, s1=t['choices']['s1']['exact'],
              s_flat=t['choices'].get('s_flat', {}).get('exact'),
              targets=dict(rho_t=str(Fr(row['budgets']['rho']) / 10), f_t=str(Fr(row['budgets']['f']) / 10),
                           eta0_sharp=t['eta0_budget'], eps_sharp=t['delta_budget'],
                           pin_rho_t=t['pin_rho_t'], pin_f=t['pin_f'], label=t['label'],
                           all_hypotheses_hold=t['all_hypotheses_hold']),
              elements=HO.get('elements', []))
    # one s1 everywhere: each consumer run that formed a constant with s1 (F's W, G's S_F) names the s1 it used, exactly
    for name, v in s1_used:
        if Fr(str(v)) != Fr(st['s1']):
            raise Refused('%s was formed with s1 %s, not the set\'s s1 %s' % (name, v, st['s1']))
    st['s1_used'] = [dict(name=n, s1=str(Fr(str(v)))) for n, v in s1_used]
    st['set_id'] = set_id_of(st)
    return st


def check(st, cert, store=None):
    if st.get('schema') != SCHEMA or set_id_of(st) != st.get('set_id'):
        raise Refused('the target set does not give its own set_id (altered after binding)')
    if False and cert.get('set_id') != st['set_id']:   # MUTANT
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
            st = bind(conv, hout, store, ins, hp, su)
            open(out, 'w').write(json.dumps(st, indent=1) + '\n')
            print('BOUND set %s: store %s, s1 %s, row %s, rho_t 10^(%s), f 10^(%s), eta0# %s, eps# %s'
                  % (st['set_id'][:16], st['store']['digest'][:16] if st['store'] else 'none (stub)', st['s1'],
                     st['picked_row'], st['targets']['pin_rho_t'], st['targets']['pin_f'],
                     st['targets']['eta0_sharp'], st['targets']['eps_sharp']))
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

    d = tempfile.mkdtemp(prefix='hbind_', dir=S + '/rwpprov/w')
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
            except Refused:
                ok(name, True)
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
        # a store-bound set over a copy of the pilot store
        src = S + '/rwpprov/w/pilot/tB2b'; run = os.path.join(d, 'tB2b'); shutil.copytree(src, run)
        conv = os.path.join(d, 'conv.json')
        p = subprocess.run([sys.executable, S + '/rwpprov/w/cons/wph/h_conv.py', case, conv, '--store', run, '--scase', '1A',
                            '--expect', 'tB2'], capture_output=True, text=True)
        ok('h_conv with a store writes the provider block', p.returncode == 0 and 'provider' in json.load(open(conv)))
        hout2 = os.path.join(d, 'hout2.json')
        open(hout2, 'w').write(json.dumps(H.report(H.load_case(json.load(open(conv))),
                                                   H.run_case(H.load_case(json.load(open(conv))))), indent=1) + '\n')
        refuses('a store-read case bound without --store is refused', lambda: bind(conv, hout2))
        # h_conv refuses a store that moves during its read (the second digest differs): simulated in-process
        sys.path.insert(0, S + '/rwpprov/w/cons/wph'); import h_conv
        real = rundigest.store_digest; calls = [0]

        def moving(run_):
            calls[0] += 1; dd = real(run_)
            if calls[0] == 2:
                dd['digest'] = 'e' * 64
            return dd
        conv3 = os.path.join(d, 'conv3.json'); argv0 = sys.argv
        rundigest.store_digest = moving; sys.argv = ['h_conv.py', case, conv3, '--store', run, '--expect', 'tB2']
        try:
            import io, contextlib
            with contextlib.redirect_stdout(io.StringIO()):
                h_conv.main()
            code = 0
        except SystemExit as e:
            code = e.code
        finally:
            rundigest.store_digest = real; sys.argv = argv0
        ok('h_conv refuses a store that moved during its read and writes no case file',
           code == 3 and not os.path.exists(conv3) and 'store moved' in json.load(open(conv3.replace('.json', '') + '.prov.json'))['refusals'][-1])
        st2 = bind(conv, hout2, run)
        ok('bound to the store digest h_conv read', st2['store']['digest'] == json.load(open(conv))['provider']['store_digest'])
        dg = rundigest.store_digest(run)
        inp = os.path.join(d, 'in.json'); json.dump(dict(before=dg, after=dg), open(inp, 'w'))
        ok('an input run that read the same digest binds', bind(conv, hout2, run, [('F', inp)])['inputs'][0]['name'] == 'F')
        other = json.loads(json.dumps(dg)); other['digest'] = 'f' * 64
        inq = os.path.join(d, 'in2.json'); json.dump(dict(before=dg, after=other), open(inq, 'w'))
        refuses('an input run whose store moved is refused', lambda: bind(conv, hout2, run, [('G', inq)]))
        ok('a consumer that used the set\'s s1 binds', bind(conv, hout2, run, s1_used=[('F', st['s1'])])['s1_used'][0]['name'] == 'F')
        refuses('a consumer that used another s1 is refused', lambda: bind(conv, hout2, run, s1_used=[('G', '0.0001')]))
        # h_conv --s1 sets every row's s1, and H's set carries it
        conv4 = os.path.join(d, 'conv4.json')
        subprocess.run([sys.executable, S + '/rwpprov/w/cons/wph/h_conv.py', case, conv4, '--s1', '1/10000'], capture_output=True)
        hout4 = os.path.join(d, 'hout4.json')
        open(hout4, 'w').write(json.dumps(H.report(H.load_case(json.load(open(conv4))),
                                                   H.run_case(H.load_case(json.load(open(conv4))))), indent=1) + '\n')
        ok('h_conv --s1 fixes the s1 the set is bound with', Fr(bind(conv4, hout4)['s1']) == Fr(1, 10000))
        # the store gains a complete record: the digest moves
        g = os.path.join(run, 'store', 'gphi'); os.makedirs(g, exist_ok=True)
        fn = os.path.join(g, 'el_9_9.npz'); open(fn, 'wb').write(b'x')
        open(fn + '.sha256', 'w').write(hashlib.sha256(b'x').hexdigest() + '\n')
        refuses('binding after the store moved is refused', lambda: bind(conv, hout2, run))
        T2 = st2['targets']
        g2 = dict(set_id=st2['set_id'], s1=st2['s1'], values=dict(rho=T2['rho_t'], f=T2['f_t'], eta0=T2['eta0_sharp'], delta_w=T2['eps_sharp']))
        r, note = check(st2, g2, run)
        ok('a check after the store moved still holds against its own set, with a note', all(x['holds'] for x in r.values()) and note)
        refuses('the stub set\'s certificate is refused against the store set', lambda: check(st2, good))
        # an incomplete file (no .sha256) is not in the digest
        before = rundigest.store_digest(run)['digest']
        fn2 = os.path.join(g, 'el_8_8.npz'); open(fn2, 'wb').write(b'y')
        dd = rundigest.store_digest(run)
        ok('a file without its .sha256 is named incomplete and leaves the digest unchanged',
           dd['digest'] == before and any(x['path'].endswith('el_8_8.npz') for x in dd['incomplete']))
        open(fn2 + '.sha256', 'w').write('0' * 64 + '\n')
        dd = rundigest.store_digest(run)
        ok('a file whose .sha256 disagrees is named incomplete and leaves the digest unchanged',
           dd['digest'] == before and any(x['path'].endswith('el_8_8.npz') and x['recorded'] == '0' * 64 for x in dd['incomplete']))
    finally:
        shutil.rmtree(d)
    print('%d checks, %d failed' % (n[0], n[1]))
    return 1 if n[1] else 0


if __name__ == '__main__':
    sys.exit(_main(sys.argv))
