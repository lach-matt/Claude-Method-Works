"""WP-PROV2 step 2c: one exact s1^Xi in a file, which F, W-L2's final W and G read (env WPPROV_S1=FILE) instead of the
evaluator dump's k_s1, and print.

The file (JSON; FILE.sha256 beside it, "hex  name\\n" as wpd writes its own):
  schema    'WPPROV-S1/1'
  case      [seed, dom], e.g. [1, 'A'] (D_A)
  s1        the exact value as p/q.  It is a binary64, because every consumer computes in binary64: the consumers use
            exactly this number, and hbind.py compares it exactly with H's set.
  s1_hex    float.hex of it;  s1_repr  repr() (shortest round trip);  s1_dec  its exact (terminating) decimal expansion
  source    kind 'h-run': H's own `h.py s1 x_z K3 s_flat cK s_theta [digits]` run: h_md5, argv, stdout, stdout_sha256,
                 h_exact (H's p/q, a number of `digits` significant decimal digits), run_digest (sha256 of the canonical
                 {h_md5, argv, stdout}: "the digest of the H run it belongs to"), rounding 'binary64-down'.  s1 is the
                 largest binary64 <= H's number; every condition of h.s1_choice is an upper bound on s1, so it still
                 holds, and it is rechecked exactly at s1 (checks).  K3 (the argument) may carry its source and sha256.
            kind 'evaluator-dump': path, sha256, key 'k_s1': the value every consumer takes today.  NOT an H run; used to
                 show that a consumer reading the file reproduces its adopted figures bit for bit.
  store     optional: the rundigest of the store K3 was read from
  id        sha256 of the canonical content without 'id'

usage: s1file.py make-h OUT --case 1 A [--k3-source FILE] [--store-digest D] [--h H.py] -- x_z K3 s_flat cK s_theta [digits]
       s1file.py make-dump OUT DUMP.npz --case 1 A
       s1file.py show FILE
       s1file.py selftest"""
import sys, os, json, hashlib, math, subprocess, re, importlib.util, tempfile, shutil
from fractions import Fraction as Fr

SCHEMA = 'WPPROV-S1/1'
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
H_PATH = S + '/rwph/code_fix/wph/h.py'
H_MD5 = 'f9c4165bcd35a7f2730c3408ed102fca'


class S1Refused(Exception):
    pass


def _sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def _canon(d):
    return json.dumps(d, sort_keys=True, separators=(',', ':'))


def id_of(d):
    return _sha_bytes(_canon({k: v for k, v in d.items() if k != 'id'}).encode())


def exact_dec(x):
    """a binary64 as its exact terminating decimal string"""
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


def binary64_down(q):
    """the largest binary64 <= the rational q > 0"""
    f = float(q)
    if Fr(f) > q:
        f = math.nextafter(f, -math.inf)
    assert Fr(f) <= q < Fr(math.nextafter(f, math.inf))
    return f


def _value_fields(f):
    return dict(s1='%d/%d' % (Fr(f).numerator, Fr(f).denominator), s1_hex=float(f).hex(), s1_repr=repr(float(f)),
                s1_dec=exact_dec(f))


def _write(out, d):
    d['id'] = id_of(d)
    b = (json.dumps(d, indent=1, sort_keys=True) + '\n').encode()
    tmp = out + '.tmp'
    open(tmp, 'wb').write(b); os.replace(tmp, out)
    open(out + '.sha256', 'w').write('%s  %s\n' % (_sha_bytes(b), os.path.basename(out)))
    return d


def _load_h(hpath):
    if hashlib.md5(open(hpath, 'rb').read()).hexdigest() != H_MD5:
        raise S1Refused('h.py at %s is not f9c4165b' % hpath)
    sys.path.insert(0, os.path.dirname(hpath))
    spec = importlib.util.spec_from_file_location('h_s1file', hpath)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def h_conditions(H, s, argv):
    """the conditions of h.s1_choice, checked exactly at s"""
    x_z, K3, sf, ck, st = (Fr(H.parse_num(v)) for v in argv[:5])
    return bool(0 < s <= sf and s <= ck and s <= st and Fr(5, 8) * s * K3 / (1 - s) <= x_z)


def make_h(out, case, argv, hpath=H_PATH, k3_source=None, store_digest=None):
    """run H's `h.py s1 ARGV`, keep its stdout, round its exact number down to binary64, write the file"""
    _load_h(hpath)                                            # md5 check
    p = subprocess.run([sys.executable, hpath, 's1'] + [str(a) for a in argv], capture_output=True, text=True)
    if p.returncode != 0:
        raise S1Refused('h.py s1 failed: %s' % p.stderr.strip()[-300:])
    m = re.search(r'\(= (\d+)/(\d+)\)', p.stdout)
    if not m:
        raise S1Refused('h.py s1 printed no exact value: %r' % p.stdout)
    hq = Fr(int(m.group(1)), int(m.group(2)))
    f = binary64_down(hq)
    run = dict(h_md5=H_MD5, argv=[str(a) for a in argv], stdout=p.stdout)
    src = dict(kind='h-run', h_path=os.path.abspath(hpath), h_md5=H_MD5, argv=run['argv'], stdout=p.stdout,
               stdout_sha256=_sha_bytes(p.stdout.encode()), h_exact='%d/%d' % (hq.numerator, hq.denominator),
               run_digest=_sha_bytes(_canon(run).encode()), rounding='binary64-down')
    if k3_source:
        src['K3_source'] = dict(path=os.path.abspath(k3_source), sha256=_sha_bytes(open(k3_source, 'rb').read()))
        # R-WP-PROV2: the K3 typed into h.py s1 must be at least the K3 the provider served (storeprov.py k3's 'k3'.'k3');
        # a smaller one gives an s1 the served K3 does not admit.  Recorded, so load_dict can check it again
        try:
            kj = json.load(open(k3_source)); ks = kj['k3']['k3'] if isinstance(kj.get('k3'), dict) else kj['k3']
        except (OSError, ValueError, KeyError, TypeError) as e:
            raise S1Refused('--k3-source %s is not storeprov.py k3 output: %s' % (k3_source, e))
        if Fr(str(argv[1])) < Fr(repr(float(ks))):
            raise S1Refused('the K3 given to h.py s1 (%s) is below the served K3 %r of %s' % (argv[1], float(ks), k3_source))
        src['K3_source']['k3'] = repr(float(ks))
    d = dict(schema=SCHEMA, case=[int(case[0]), str(case[1])], source=src, **_value_fields(f))
    if store_digest:
        d['store'] = dict(digest=store_digest)
    load_dict(d, hpath=hpath)                                 # every check before writing
    return _write(out, d)


def make_dump(out, dump, case, key='k_s1'):
    import numpy as np
    f = float(np.load(dump)[key])
    src = dict(kind='evaluator-dump', path=os.path.abspath(dump), sha256=_sha_bytes(open(dump, 'rb').read()), key=key,
               note='not an H run: the value every consumer takes today')
    d = dict(schema=SCHEMA, case=[int(case[0]), str(case[1])], source=src, **_value_fields(f))
    load_dict(d)
    return _write(out, d)


def load_dict(d, hpath=None, recheck_h=True):
    """the consistency checks; returns the exact value as a Fraction"""
    if d.get('schema') != SCHEMA:
        raise S1Refused('not a %s file' % SCHEMA)
    if 'id' in d and id_of(d) != d['id']:
        raise S1Refused('the file does not give its own id (altered after writing)')
    try:
        q = Fr(d['s1']); f = float.fromhex(d['s1_hex'])
    except (KeyError, ValueError, ZeroDivisionError) as e:
        raise S1Refused('unreadable s1: %s' % e)
    if Fr(f) != q or Fr(float(d['s1_repr'])) != q or Fr(d['s1_dec']) != q:
        raise S1Refused('s1, s1_hex, s1_repr and s1_dec are not one binary64 (%s)' % d['s1'])
    if not 0 < q < 1:
        raise S1Refused('s1 %s is not in (0, 1)' % d['s1'])
    src = d.get('source', {})
    if src.get('kind') == 'h-run':
        run = dict(h_md5=src['h_md5'], argv=src['argv'], stdout=src['stdout'])
        if src['run_digest'] != _sha_bytes(_canon(run).encode()) or src['stdout_sha256'] != _sha_bytes(src['stdout'].encode()):
            raise S1Refused('the H run record does not give its own digest')
        m = re.search(r'\(= (\d+)/(\d+)\)', src['stdout'])
        hq = Fr(src['h_exact'])
        if not m or Fr(int(m.group(1)), int(m.group(2))) != hq:
            raise S1Refused('h_exact is not what the H run printed')
        if not (Fr(f) <= hq < Fr(math.nextafter(f, math.inf))):
            raise S1Refused('s1 is not the largest binary64 at or below H\'s number %s' % src['h_exact'])
        if recheck_h:
            H = _load_h(hpath or src.get('h_path') or H_PATH)
            if H.s1_choice(*src['argv'][:5], digits=int(src['argv'][5]) if len(src['argv']) > 5 else 6) != hq:
                raise S1Refused('h.s1_choice on the recorded arguments does not give %s' % src['h_exact'])
            if not h_conditions(H, q, src['argv']):
                raise S1Refused('s1 fails a condition of s1_choice')
        ks = (src.get('K3_source') or {}).get('k3')
        if ks is not None and Fr(str(src['argv'][1])) < Fr(ks):          # R-WP-PROV2
            raise S1Refused('the H run\'s K3 %s is below the served K3 %s it records' % (src['argv'][1], ks))
    elif src.get('kind') == 'evaluator-dump':
        pass
    else:
        raise S1Refused('unknown source kind %r' % src.get('kind'))
    return q


def load(path, case=None, hpath=None):
    """read and check a file: its .sha256, its id, the value's four forms, the source.  Returns (Fraction, float, info)"""
    b = open(path, 'rb').read()
    try:
        rec = open(path + '.sha256').read().split()
    except FileNotFoundError:
        raise S1Refused('%s has no .sha256' % path)
    if not rec or rec[0] != _sha_bytes(b):
        raise S1Refused('%s does not match its .sha256' % path)
    d = json.loads(b)
    if 'id' not in d:                                          # R-WP-PROV2: a refusal, not a KeyError below
        raise S1Refused('%s carries no id' % path)
    q = load_dict(d, hpath=hpath)
    if case is not None and [int(case[0]), str(case[1])] != d['case']:
        raise S1Refused('the file is for case %s, not %s' % (d['case'], list(case)))
    info = dict(path=os.path.abspath(path), sha256=rec[0], id=d['id'], s1=d['s1'], s1_hex=d['s1_hex'], s1_repr=d['s1_repr'],
                source=d['source']['kind'], run_digest=d['source'].get('run_digest'), case=d['case'])
    return q, float(q), info


def for_consumer(name, case, dump_s1, hmax=None, pure=False, log=print):
    """a consumer's s1: the file named by WPPROV_S1 (checked), else the dump's k_s1 (refused in a pure run).  The value
    it uses, exactly, is printed.  Returns (float s1, info dict for the consumer's result)"""
    path = os.environ.get('WPPROV_S1')
    if not path:
        if pure:
            raise S1Refused('%s: a pure run takes s1 from an s1 file (WPPROV_S1), not from the evaluator dump' % name)
        q = Fr(float(dump_s1))
        info = dict(path=None, source='evaluator dump k_s1 (no s1 file)', s1='%d/%d' % (q.numerator, q.denominator),
                    s1_hex=float(dump_s1).hex(), s1_repr=repr(float(dump_s1)), equal_to_dump=True)
    else:
        q, f, info = load(path, case)
        info['equal_to_dump'] = (q == Fr(float(dump_s1)))
        info['dump_k_s1'] = repr(float(dump_s1))
    f = float(q)
    if hmax is not None:
        info['dump_HMAX'] = repr(float(hmax))
        if f > hmax:
            raise S1Refused('%s: s1 %s exceeds the evaluator\'s HMAX %r: the dump\'s letters do not cover it' % (name, info['s1_repr'], hmax))
    log('%s s1 used: %s = %s (%s) from %s%s' % (name, info['s1'], info['s1_repr'], info['s1_hex'],
        info['path'] or 'the evaluator dump', '' if info['path'] is None else ' [sha256 %s, id %s, source %s%s]; %s the dump\'s k_s1 %r' % (
            info['sha256'][:16], info['id'][:16], info['source'], (', H run ' + info['run_digest'][:16]) if info.get('run_digest') else '',
            'equal to' if info['equal_to_dump'] else 'NOT equal to', float(dump_s1))))
    return f, info


def selftest():
    import numpy as np
    n = [0, 0]

    def ok(name, cond):
        n[0] += 1; n[1] += (not cond)
        print('%-4s %s' % ('ok' if cond else 'FAIL', name))

    def refuses(name, fn):
        try:
            fn(); ok(name, False)
        except S1Refused as e:
            ok(name + ' [%s]' % str(e)[:70], True)
    d = tempfile.mkdtemp(prefix='s1file_', dir=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    try:
        dump = os.path.join(d, 'dump.npz'); np.savez(dump, k_s1=np.float64(0.00011636501258745998), w_HMAX=np.float64(7.5e-4))
        f1 = os.path.join(d, 'cur.json'); make_dump(f1, dump, (1, 'A'))
        q, f, info = load(f1, (1, 'A'))
        ok('a dump file gives the dump\'s binary64 exactly', f == 0.00011636501258745998 and info['source'] == 'evaluator-dump')
        ok('the four forms agree (hex 0x1.e811fb19ff643p-14)', info['s1_hex'] == '0x1.e811fb19ff643p-14')
        refuses('another case is refused', lambda: load(f1, (2, 'A')))
        b = open(f1).read(); open(f1, 'w').write(b.replace('"kind"', '"kind" ', 1))
        refuses('bytes changed under the .sha256 are refused', lambda: load(f1, (1, 'A')))
        dd = json.loads(b); dd['s1_repr'] = '0.0001163650125874600'; dd['s1_hex'] = float('0.0001163650125874600').hex()
        dd['s1'] = '%d/%d' % (Fr(float(dd['s1_repr'])).numerator, Fr(float(dd['s1_repr'])).denominator); dd['s1_dec'] = exact_dec(float(dd['s1_repr']))
        f2 = os.path.join(d, 'tamp.json'); bb = (json.dumps(dd, indent=1, sort_keys=True) + '\n').encode(); open(f2, 'wb').write(bb)
        open(f2 + '.sha256', 'w').write('%s  tamp.json\n' % _sha_bytes(bb))
        refuses('a value changed with a fresh .sha256 but the old id is refused', lambda: load(f2, (1, 'A')))
        dd = json.loads(b); dd['s1'] = '1/3'; dd.pop('id')
        refuses('a rational that is no binary64 (1/3) is refused', lambda: load_dict(dd))
        open(f2 + '.sha256', 'w').write('')
        refuses('an empty .sha256 is refused', lambda: load(f2, (1, 'A')))
        os.remove(f2 + '.sha256')
        refuses('a missing .sha256 is refused', lambda: load(f2, (1, 'A')))
        # the H route: K3 = 2750 (the stub's) and K3 = 13,856,468.9 (the p1A copy's level 0)
        for K3 in ('2750', '13856468.9'):
            fh = os.path.join(d, 'h%s.json' % K3)
            dh = make_h(fh, (1, 'A'), ['0.2', K3, '0.0003', '0.001875', '0.00022499683598199398', '6'])
            q, f, info = load(fh, (1, 'A'))
            hq = Fr(dh['source']['h_exact'])
            ok('H route K3 %s: s1 = %s <= H\'s %s < next binary64; run digest %s' % (K3, info['s1_repr'], dh['source']['h_exact'], info['run_digest'][:12]),
               Fr(f) <= hq < Fr(math.nextafter(f, math.inf)) and info['source'] == 'h-run')
        dh = json.loads(open(os.path.join(d, 'h2750.json')).read())
        x = json.loads(json.dumps(dh)); x['source']['stdout'] = x['source']['stdout'].replace('1', '2', 1); x.pop('id')
        refuses('an H run record whose stdout was changed is refused', lambda: load_dict(x))
        x = json.loads(json.dumps(dh)); f_up = math.nextafter(float.fromhex(x['s1_hex']), math.inf); x.update(_value_fields(f_up)); x.pop('id')
        refuses('one binary64 above the rounded-down value is refused', lambda: load_dict(x))
        x = json.loads(json.dumps(dh)); x['source']['argv'][1] = '2751'; x.pop('id')
        refuses('arguments that do not give the recorded H run are refused', lambda: load_dict(x))
        s_ = x['source']; s_['run_digest'] = _sha_bytes(_canon(dict(h_md5=s_['h_md5'], argv=s_['argv'], stdout=s_['stdout'])).encode())
        refuses('the same with the run digest recomputed is refused (h.s1_choice rerun on the arguments)', lambda: load_dict(x))
        # R-WP-PROV2: the K3 typed into h.py s1 against the served K3 of --k3-source
        k3f = os.path.join(d, 'k3.json'); json.dump(dict(k3=dict(k3=2749.6474763450733, psi=0, psinu=0)), open(k3f, 'w'))
        refuses('[R] make-h with a K3 below the served K3 of --k3-source is refused',
                lambda: make_h(os.path.join(d, 'hk.json'), (1, 'A'), ['0.2', '2749', '0.0003', '0.001875', '0.00022499683598199398', '6'], k3_source=k3f))
        dk = make_h(os.path.join(d, 'hk.json'), (1, 'A'), ['0.2', '2750', '0.0003', '0.001875', '0.00022499683598199398', '6'], k3_source=k3f)
        ok('[R] make-h with a K3 at or above the served K3: written, the served K3 recorded',
           dk['source']['K3_source']['k3'] == repr(2749.6474763450733))
        x = json.loads(json.dumps(dk)); x['source']['K3_source']['k3'] = '2750.5'; x.pop('id')
        refuses('[R] a record whose H run used a K3 below its recorded served K3 is refused', lambda: load_dict(x))
        fz = os.path.join(d, 'noid.json'); x = json.loads(json.dumps(dk)); x.pop('id')
        bz = (json.dumps(x, indent=1, sort_keys=True) + '\n').encode(); open(fz, 'wb').write(bz)
        open(fz + '.sha256', 'w').write('%s  noid.json\n' % _sha_bytes(bz))
        refuses('[R] a file with no id (fresh .sha256) is refused, not a KeyError', lambda: load(fz, (1, 'A')))
        # the consumer helper
        os.environ.pop('WPPROV_S1', None)
        f, info = for_consumer('T', (1, 'A'), 0.00011636501258745998, hmax=7.5e-4, log=lambda s: None)
        ok('no file: the dump\'s value, said so', f == 0.00011636501258745998 and info['path'] is None)
        refuses('no file in a pure run is refused', lambda: for_consumer('T', (1, 'A'), 1e-4, pure=True, log=lambda s: None))
        make_dump(f1, dump, (1, 'A'))
        os.environ['WPPROV_S1'] = f1
        f, info = for_consumer('T', (1, 'A'), 0.00011636501258745998, hmax=7.5e-4, log=lambda s: None)
        ok('the dump file: equal to the dump', info['equal_to_dump'] and info['path'] == os.path.abspath(f1))
        os.environ['WPPROV_S1'] = os.path.join(d, 'h2750.json')
        f, info = for_consumer('T', (1, 'A'), 0.00011636501258745998, hmax=7.5e-4, log=lambda s: None)
        ok('an H file: another value, marked NOT equal to the dump', not info['equal_to_dump'] and f != 0.00011636501258745998)
        refuses('an s1 above the dump\'s HMAX is refused', lambda: for_consumer('T', (1, 'A'), 1e-4, hmax=f / 2, log=lambda s: None))
        os.environ.pop('WPPROV_S1')
    finally:
        shutil.rmtree(d)
    print('%d checks, %d failed' % (n[0], n[1]))
    return 1 if n[1] else 0


def _main(argv):
    try:
        if len(argv) >= 2 and argv[1] == 'selftest':
            return selftest()
        if len(argv) >= 3 and argv[1] == 'show':
            q, f, info = load(argv[2])
            print(json.dumps(info, indent=1)); return 0
        if len(argv) >= 4 and argv[1] == 'make-dump':
            i = argv.index('--case'); d = make_dump(argv[2], argv[3], (argv[i + 1], argv[i + 2]))
            print('s1 file %s: %s = %s (%s), id %s' % (argv[2], d['s1'], d['s1_repr'], d['s1_hex'], d['id'][:16])); return 0
        if len(argv) >= 3 and argv[1] == 'make-h':
            j = argv.index('--'); opts = argv[3:j]; args = argv[j + 1:]
            i = opts.index('--case'); case = (opts[i + 1], opts[i + 2])
            k3s = opts[opts.index('--k3-source') + 1] if '--k3-source' in opts else None
            sd = opts[opts.index('--store-digest') + 1] if '--store-digest' in opts else None
            hp = opts[opts.index('--h') + 1] if '--h' in opts else H_PATH
            d = make_h(argv[2], case, args, hp, k3s, sd)
            print('s1 file %s: H %s -> binary64 %s = %s (%s); H run %s, id %s' % (argv[2], d['source']['h_exact'], d['s1'],
                  d['s1_repr'], d['s1_hex'], d['source']['run_digest'][:16], d['id'][:16])); return 0
    except S1Refused as e:
        print('REFUSED %s' % e); return 3
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(_main(sys.argv))
