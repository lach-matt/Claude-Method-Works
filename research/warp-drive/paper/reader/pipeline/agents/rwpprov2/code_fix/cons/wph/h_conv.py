"""WP-PROV, consumer H: the inputs H reads from the store, set into a WPH/1 case file (R-WPH's h.py, f9c4165b, reads it
unchanged).  Per row: K3 = k3^Xi at the row's (mu, theta, s_flat) from Store.k3_sup (the max over the leaves meeting
D^kappa of k3b's upper end from the stored letters, wpd.py k3at's formula); W and S_F from F's and G's outputs when
given; per element (the 'elements' list): G_rho from the store's gphi record.  C_f is formed by 2 S_0[G^Phi] from the
CF records, which is WPP/SLAB-G's S_0 step and is not built: it stays the case file's value (FLOAT).
Every value the store cannot serve keeps the case file's value and label; every value it serves is labelled PROVED
(about the store's background) and written as an exact decimal string of the binary64 end.  A summary of what was set
and what refused goes to OUT.prov.json.  With a store, the store's digest (rundigest.py) is taken before and after the
read; if it moved the read is refused and no case file is written; otherwise the digest is written into OUT.prov.json and
into the case file's 'provider' block, which hbind.py binds H's output to.

WP-PROV2 (R-WP-PROV m3): W and S_F reach H from F's and G's output files, never typed.  --F and --G name drun's digests
file of the consumer run (or, without a store, the consumer's output itself); the digests must say rc 0 and not moved,
the output must still hash to the recorded sha256, and with --store both digests must equal the digest read here.  W is
F's log10W[--F-key] (default entry_txtPi1L2); S_F is G's step at K = --G-K (default the last) [--G-key] (default
wpp.SF_o).  With --F-base / --G-base (an earlier output of the same consumer, hashed) the case value is moved by the
difference instead (the stub-relative form hdemo used by hand).  Each consumer's output names the s1 it used (step 2c);
--s1 is then required and must equal it exactly.  Everything read goes into the case file's 'consumers' block (paths,
sha256s, values, s1), which hbind.py checks.  With --store, --W/--SF/--dW/--dSF are refused.

R-WP-PROV2 fix (code_fix): with --store, (1) --F-base/--G-base are refused: the stub-relative form puts the case's hand
value, moved by the difference to an unbound file, into the row, so the row's W or S_F would not be F's or G's; (2) a
provider refusal of any served value (a row's K3, an element's G_rho, the store itself) is a refusal of the conversion
and no case file is written: a store-read case file carries only served values (a C_f record refusal is kept as a
note, C_f is not served); (3) the case file's 'provider' block records the arguments (the hand case's path and sha256,
scase, expect, s1, keys, G's K, phi-stub), so hbind.py can redo the conversion and compare; (5) a case that already
carries a 'consumers' or 'provider' block is refused: h_conv converts the hand case, never a converted one, because it
replaces the consumers block (a consumers.rowc entry from rowc.py hconv would be dropped while its rows stayed; R-WP-G1
M2).  G's row constants enter after h_conv (rowc.py hconv) and hbind.py binds them with --rowc.

usage: h_conv.py CASE.json OUT.json [--store RUN --scase 1A [--expect tB2]] [--s1 EXACT]
       [--F DIGESTS|OUTPUT [--F-key K] [--F-base OUTPUT]] [--G DIGESTS|OUTPUT [--G-key K] [--G-K K] [--G-base OUTPUT]]
       [--W log10W | --dW dec] [--W-label L] [--SF log10SF | --dSF dec] [--SF-label L]     (stub only)
       [--phi-stub X]
       h_conv.py selftest"""
import sys, os, json, argparse, hashlib
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
HERE = os.path.dirname(os.path.abspath(__file__))
PROV = os.path.normpath(os.path.join(HERE, '..', '..', 'prov'))
sys.path.insert(0, PROV)


class ConvRefused(Exception):
    pass


def exact_dec(x):
    """the binary64 x as an exact decimal string (Fraction of x is a dyadic, so its decimal expansion terminates)"""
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


def up2(x):
    """two binary64 steps up: W and S_F are upper-bounded, and 10**x and the product are within an ulp or so"""
    import math
    return math.nextafter(math.nextafter(x, math.inf), math.inf)


def _sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def _value(name, o, key, K):
    """the consumer's figure (log10) and the s1 its output says it used"""
    if name == 'F':
        v = o['log10W'][key]
        s1 = o.get('s1_exact')
    else:
        steps = o['steps'] if K is None else [s for s in o['steps'] if int(s['K']) == int(K)]
        if not steps:
            raise ConvRefused('G output has no step at K = %s' % K)
        v = steps[-1]
        for part in key.split('.'):
            v = v[part]
        s1 = (o.get('s1_used') or {}).get('s1')
    return float(v), s1


def read_consumer(name, fn, key, K=None, base=None, store_digest=None):
    """W (F) or S_F (G) from a consumer's output, through drun's digests file when it is one; every check refuses"""
    d = json.load(open(fn))
    rec = dict(name=name, given=os.path.abspath(fn), given_sha256=_sha(fn), key=key)
    if 'before' in d and 'after' in d:                       # drun's digests file
        if d.get('rc') != 0:
            raise ConvRefused('%s: the run recorded rc %s, not 0' % (name, d.get('rc')))
        if d['before']['digest'] != d['after']['digest'] or d.get('moved'):
            raise ConvRefused('%s: the store moved during the run (%s -> %s)' % (name, d['before']['digest'][:16], d['after']['digest'][:16]))
        if store_digest is not None and d['before']['digest'] != store_digest:
            raise ConvRefused('%s read store %s, not the store read here (%s)' % (name, d['before']['digest'][:16], store_digest[:16]))
        out = d.get('output')
        if not out or not os.path.exists(out) or d.get('output_sha256') is None:
            raise ConvRefused('%s: the digests name no output file' % name)
        if _sha(out) != d['output_sha256']:
            raise ConvRefused('%s: the output %s no longer hashes to the recorded %s' % (name, out, d['output_sha256'][:16]))
        rec.update(digests=os.path.abspath(fn), digests_sha256=rec['given_sha256'], store_digest=d['before']['digest'], rc=0)
    else:
        if store_digest is not None:
            raise ConvRefused('%s: with --store the consumer is named by drun\'s digests file, not its bare output' % name)
        out = fn
    rec.update(output=os.path.abspath(out), output_sha256=_sha(out))
    o = json.load(open(out))
    try:
        v, s1 = _value(name, o, key, K)
    except (KeyError, TypeError) as e:
        raise ConvRefused('%s: the output has no %s (%s)' % (name, key, e))
    rec.update(log10=v, s1=s1, K=K, status=o.get('status'))
    if base:
        b = json.load(open(base))
        vb, s1b = _value(name, b, key, K)
        rec['base'] = dict(output=os.path.abspath(base), output_sha256=_sha(base), log10=vb, s1=s1b)
        rec['moved_by_dec'] = v - vb
    return rec


def convert(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('case'); ap.add_argument('out')
    ap.add_argument('--store'); ap.add_argument('--scase', default='1A'); ap.add_argument('--expect', default='')
    ap.add_argument('--W'); ap.add_argument('--W-label')      # default FLOAT; with --store read from the output (fix 4)
    ap.add_argument('--SF'); ap.add_argument('--SF-label')
    ap.add_argument('--dW'); ap.add_argument('--dSF')        # stub only: decades by which the store moved F's W, G's S_F
    ap.add_argument('--F'); ap.add_argument('--F-key', default='entry_txtPi1L2'); ap.add_argument('--F-base')
    ap.add_argument('--G'); ap.add_argument('--G-key', default='wpp.SF_o'); ap.add_argument('--G-K'); ap.add_argument('--G-base')
    ap.add_argument('--phi-stub', default='0')
    ap.add_argument('--s1')     # one fixed s1^Xi (exact decimal or p/q), formed first from the provider's K3 by h.py s1 and
    #                             used by F, G and every row here (R-T-87 item 15, point 4); a row's s1 is replaced by it
    a = ap.parse_args(argv)
    if a.store and any(x is not None for x in (a.W, a.SF, a.dW, a.dSF)):
        raise ConvRefused('with --store, W and S_F reach H from F\'s and G\'s output files (--F, --G), never typed')
    if a.store and (a.F_base or a.G_base):              # R-WP-PROV2 fix (1)
        raise ConvRefused('with --store, W and S_F are F\'s and G\'s own outputs: --F-base/--G-base (the case\'s hand value '
                          'moved by the difference to an unbound file) are refused')
    if (a.F and (a.W or a.dW)) or (a.G and (a.SF or a.dSF)):
        raise ConvRefused('a value from an output file and a typed value for the same quantity')
    C = json.load(open(a.case))
    if 'consumers' in C or 'provider' in C:                 # R-WP-PROV2 fix (5), R-WP-G1 M2
        raise ConvRefused('the case already carries a %s block: h_conv converts the hand case, never a converted one (it '
                          'replaces the consumers block, so an entry such as consumers.rowc would be dropped while the rows '
                          'it set stayed)' % ' and '.join(k for k in ('consumers', 'provider') if k in C))
    rep = dict(case=a.case, rows=[], elements=[], refusals=[])
    St = None
    sd0 = None
    if a.store:
        import storeprov as SP
        import rundigest
        rep['store_digest_before'] = rundigest.store_digest(a.store); rep['store_digest_before'].pop('files')
        sd0 = rep['store_digest_before']['digest']
    cons = {}
    for nm, fn, key, K, base in (('F', a.F, a.F_key, None, a.F_base), ('G', a.G, a.G_key, a.G_K, a.G_base)):
        if fn:
            cons[nm] = read_consumer(nm, fn, key, K, base, sd0)
    if cons:
        if a.s1 is None:
            raise ConvRefused('F\'s and G\'s outputs name the s1 they used: --s1 (s1^Xi) is required and must equal it')
        for nm, r in cons.items():
            if r['s1'] is None or Fr(str(r['s1'])) != Fr(str(a.s1)):
                raise ConvRefused('%s was formed with s1 %s, not --s1 %s' % (nm, r['s1'], a.s1))
            if 'base' in r and (r['base']['s1'] is None or Fr(str(r['base']['s1'])) != Fr(str(a.s1))):
                raise ConvRefused('%s\'s base output was formed with s1 %s, not --s1 %s' % (nm, r['base']['s1'], a.s1))
        C['consumers'] = cons
    # R-WP-PROV2 fix (4): with --store the label is the output's own: the first word of F's 'status' (FLOAT on every run
    # so far), FLOAT for G, whose output records none.  A typed label that differs is refused, never carried
    for nm, q in (('F', 'W_label'), ('G', 'SF_label')):
        own = ((cons.get(nm) or {}).get('status') or 'FLOAT').split()[0] if a.store and nm in cons else None
        if own is not None and getattr(a, q) not in (None, own):
            raise ConvRefused('with --store the %s label is the output\'s own (%s), not --%s %s'
                              % ('W' if nm == 'F' else 'S_F', own, q.replace('_', '-'), getattr(a, q)))
        setattr(a, q, own or getattr(a, q) or 'FLOAT')
    if a.store:
        try:
            St = SP.Store(a.store, a.scase, expect=(SP.PILOT_EXPECT[a.expect] if a.expect else None))
        except SP.Refusal as r:
            rep['refusals'].append('store: %s' % r)
    kept = None
    for row in C['rows']:
        rr = dict(id=row.get('id'))
        if St is not None:
            try:
                if kept is None:
                    kept = St.all_leaves_in_Dk()
                th = Fr(str(row['theta'])); mu = repr(float(row['mu'])); sb = repr(float(row['s_flat']))
                k3 = St.k3_sup(mu, str(th), sb, kept=kept)
                rr['K3_store'] = k3; rr['K3_case'] = row['K3']
                row['K3'] = dict(value=exact_dec(k3['k3']), label='PROVED')
            except SP.Refusal as r:
                rr['K3_refused'] = str(r); rep['refusals'].append('K3 row %s: %s' % (row.get('id'), r))
        if a.s1 is not None:
            rr['s1_case'] = row['s1']; row['s1'] = dict(value=a.s1, label='CHOICE')
        for q, nm, typed, lab in (('W', 'F', a.W, a.W_label), ('S_F', 'G', a.SF, a.SF_label)):
            if nm in cons and 'base' not in cons[nm]:
                rr[q + '_case'] = row[q]; row[q] = dict(value=exact_dec(up2(10 ** cons[nm]['log10'])), label=lab)
                rr[q + '_from'] = cons[nm]['output_sha256']
            elif typed is not None:
                rr[q + '_case'] = row[q]; row[q] = dict(value=exact_dec(up2(10 ** float(typed))), label=lab)
        for q, nm, d, lab in (('W', 'F', a.dW, a.W_label), ('S_F', 'G', a.dSF, a.SF_label)):
            if nm in cons and 'base' in cons[nm]:
                d = cons[nm]['moved_by_dec']; rr[q + '_from'] = cons[nm]['output_sha256']
            if d is not None:                     # the row's value moved by exactly what the store moved the consumer's
                v0 = Fr(row[q]) if not isinstance(row[q], dict) else Fr(str(row[q]['value']))
                nv = up2(float(v0) * up2(10 ** float(d)))
                rr[q + '_case'] = row[q]; rr[q + '_moved_by_dec'] = float(d)
                row[q] = dict(value=exact_dec(nv), label=lab)
        rep['rows'].append(rr)
    if St is not None:
        els = []
        for e in sorted(St.E):
            try:
                rec, meta = St.element_record('gphi', e)
                g = float(rec['Grho'])
                els.append(dict(id='%d_%d' % e, phi=dict(value=a.phi_stub, label='STUB'), G_rho=dict(value=exact_dec(g), label='PROVED')))
                rep['elements'].append(dict(id=e, G_rho=g))
            except SP.Refusal as r:
                rep['refusals'].append('G_rho element %s: %s' % (e, r))
        if els:
            C['elements'] = els
        for e in sorted(St.E):
            try:
                St.element_record('cf', e)
            except SP.Refusal as r:
                rep['refusals'].append('C_f element %s: %s' % (e, r))
    if a.store:
        # the values were read from one state of the store, or not at all: a chunk or record landing during the read
        # would mix two states, so a moved store is a refusal and no case file is written
        rep['store_digest_after'] = rundigest.store_digest(a.store); rep['store_digest_after'].pop('files')
        rep['store_digest'] = rep['store_digest_before']['digest']
        if rep['store_digest_after']['digest'] != rep['store_digest']:
            rep['refusals'].append('store moved during the read: %s -> %s' % (rep['store_digest'], rep['store_digest_after']['digest']))
            json.dump(rep, open(a.out.replace('.json', '') + '.prov.json', 'w'), indent=1, default=str)
            print('REFUSED store-moved'); sys.exit(3)
        hard = [r for r in rep['refusals'] if not r.startswith('C_f element')]      # R-WP-PROV2 fix (2)
        if hard:
            json.dump(rep, open(a.out.replace('.json', '') + '.prov.json', 'w'), indent=1, default=str)
            raise ConvRefused('the provider refused %d value(s), first: %s. A store-read case file carries only served values; '
                              'none is written' % (len(hard), hard[0]))
        C['provider'] = dict(store=os.path.abspath(a.store), store_digest=rep['store_digest'],     # fix (3): the arguments
                             args=dict(case=dict(path=os.path.abspath(a.case), sha256=_sha(a.case)), scase=a.scase,
                                       expect=a.expect, s1=a.s1, F_key=a.F_key, G_key=a.G_key, G_K=a.G_K, phi_stub=a.phi_stub))
    rep['consumers'] = cons
    json.dump(C, open(a.out, 'w'), indent=1)
    json.dump(rep, open(a.out.replace('.json', '') + '.prov.json', 'w'), indent=1, default=str)
    print(json.dumps(rep, default=str)[:3000])
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['selftest']:
        return selftest()
    try:
        return convert(argv)
    except ConvRefused as e:
        print('REFUSED %s' % e); sys.exit(3)


class served_fixture:
    """R-WP-PROV2: a test fixture, never used outside a selftest.  The tB2b pilot holds element (2, 1) only and no gphi
    record, so the provider refuses every row's K3 (D^kappa is not inside its elements) and every G_rho; the fixed
    h_conv then writes no case file.  Inside this context the provider (in this process only) serves K3 at a row's theta
    as 0.999 times the hand case's K3 at that theta (CASE), and a synthetic G_rho per element, so the binding logic can
    be tested on served values that keep H admissible (the pilot's own k3 over cells 200 and 201, 4,058.8 at 11/16, is
    above the case's 2,749.6, and at the case's s1 every row then fails a hypothesis).  Nothing here is a value of any
    store."""
    def __init__(self, case):
        self.k3 = {Fr(str(r['theta'])): float(r['K3']) * 0.999 for r in json.load(open(case))['rows']}

    def __enter__(self):
        import storeprov as SP
        self.SP = SP; self.old = (SP.Store.all_leaves_in_Dk, SP.Store.element_record, SP.Store.k3_sup)
        k3 = self.k3

        def leaves(St):
            return []

        def k3_sup(St, mu, theta, sb, kept=None):
            v = k3[Fr(theta)]
            return dict(k3=v, psi=v, psinu=v, leaves=0, fixture=True)

        def record(St, kind, e):
            return dict(Grho=10.0 + e[0] + 0.5 * e[1]), dict(fixture=True, kind=kind)
        SP.Store.all_leaves_in_Dk = leaves; SP.Store.element_record = record; SP.Store.k3_sup = k3_sup
        return self

    def __exit__(self, *x):
        self.SP.Store.all_leaves_in_Dk, self.SP.Store.element_record, self.SP.Store.k3_sup = self.old


def selftest():
    """negative controls for the consumer reading (R-WP-PROV m3), on fixtures and a copy of the tB2b pilot store"""
    import tempfile, shutil, io, contextlib
    import rundigest
    n = [0, 0]

    def ok(name, cond):
        n[0] += 1; n[1] += (not cond)
        print('%-4s %s' % ('ok' if cond else 'FAIL', name))

    def refuses(name, args):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                convert(args)
            ok(name, False)
        except ConvRefused as e:
            ok(name + ' [%s]' % str(e)[:60], True)
    case = S + '/rwph/code_fix/wph/cases/1DA_form_cr1.json'
    d = tempfile.mkdtemp(prefix='hconv_', dir=os.path.join(os.path.dirname(PROV), 'test'))
    try:
        run = os.path.join(d, 'tB2b'); shutil.copytree(S + '/wpprov/pilot/tB2b', run)
        dg = rundigest.store_digest(run)
        s1 = '0.00011636501258745998'
        q = Fr(float(s1)); s1x = '%d/%d' % (q.numerator, q.denominator)
        fo = os.path.join(d, 'F.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=12.0), s1_exact=s1x), open(fo, 'w'))
        go = os.path.join(d, 'G.json'); json.dump(dict(steps=[dict(K=50, wpp=dict(SF_o=15.0, SF_i=14.0))], s1_used=dict(s1=s1x)), open(go, 'w'))

        def dig(nm, out, rc=0, before=dg, after=dg):
            p = os.path.join(d, nm + '.digests.json')
            json.dump(dict(before=before, after=after, output=out, rc=rc, output_sha256=_sha(out),
                           moved=before['digest'] != after['digest']), open(p, 'w'))
            return p
        fd, gd = dig('F', fo), dig('G', go)
        out = os.path.join(d, 'conv.json')
        base = [case, out, '--store', run, '--expect', 'tB2', '--s1', s1x]
        # R-WP-PROV2: without the fixture the pilot's refusals stop the conversion and no case file is written
        refuses('[R] the provider refuses the pilot\'s K3 rows and G_rho: no case file is written', base + ['--F', fd, '--G', gd])
        ok('[R] ... and nothing was written', not os.path.exists(out))
        FX = served_fixture(case); FX.__enter__()
        with contextlib.redirect_stdout(io.StringIO()):
            convert(base + ['--F', fd, '--G', gd])
        C = json.load(open(out))
        ok('[R] with served values (fixture): every row\'s K3 PROVED from the store, G_rho per element, the arguments recorded',
           all(r['K3']['label'] == 'PROVED' for r in C['rows']) and C.get('elements') and C['provider']['args']['s1'] == s1x)
        ok('W and S_F from the output files: row W = 10^12 (up 2 ulps), S_F = 10^15, the consumers block names both sha256s',
           Fr(C['rows'][0]['W']['value']) >= 10 ** 12 and Fr(C['rows'][0]['S_F']['value']) >= 10 ** 15
           and C['consumers']['F']['output_sha256'] == _sha(fo) and C['consumers']['G']['digests_sha256'] == _sha(gd))
        refuses('a typed W with --store is refused', base + ['--F', fd, '--G', gd, '--W', '12'])
        refuses('a typed dSF with --store is refused', base + ['--dSF', '0.1'])
        refuses('a bare output (no digests) with --store is refused', base + ['--F', fo])
        refuses('rc 1 is refused', base + ['--F', dig('Fb', fo, rc=1)])
        mv = json.loads(json.dumps(dg)); mv['digest'] = 'e' * 64
        refuses('a run whose store moved is refused', base + ['--F', dig('Fm', fo, after=mv)])
        refuses('a run that read another store state is refused', base + ['--F', dig('Fo', fo, before=mv, after=mv)])
        fo2 = os.path.join(d, 'F2.json'); shutil.copy(fo, fo2); fd2 = dig('F2', fo2)
        json.dump(dict(log10W=dict(entry_txtPi1L2=11.0), s1_exact=s1x), open(fo2, 'w'))
        refuses('an output changed after its run (sha256 mismatch) is refused', base + ['--F', fd2])
        refuses('--s1 other than the s1 F used is refused', [case, out, '--store', run, '--expect', 'tB2', '--s1', '1/10000', '--F', fd])
        refuses('no --s1 with consumer outputs is refused', [case, out, '--store', run, '--expect', 'tB2', '--F', fd])
        go3 = os.path.join(d, 'G3.json'); json.dump(dict(steps=[dict(K=50, wpp=dict(SF_o=15.0))], s1_used=dict(s1='1/10000')), open(go3, 'w'))
        refuses('G formed at another s1 is refused', base + ['--G', dig('G3', go3)])
        refuses('a G step at a K it did not run is refused', base + ['--G', gd, '--G-K', '200'])
        # the stub-relative form: base output hashed, the case value moved by the difference (stub only, R-WP-PROV2)
        fb = os.path.join(d, 'Fbase.json'); json.dump(dict(log10W=dict(entry_txtPi1L2=11.5), s1_exact=s1x), open(fb, 'w'))
        refuses('[R] --F-base with --store is refused', base + ['--F', fd, '--F-base', fb])
        refuses('[R] --W-label PROVED with --store is refused (F\'s output says FLOAT)', base + ['--F', fd, '--G', gd, '--W-label', 'PROVED'])
        refuses('[R] --G-base with --store is refused', base + ['--G', gd, '--G-base', go])
        cr_ = json.load(open(case)); cr_['consumers'] = dict(rowc=dict(path='rowc.json', sha256='0' * 64, rows=[]))
        case_r = os.path.join(d, 'case_with_rowc.json'); json.dump(cr_, open(case_r, 'w'))
        refuses('[R] a case that already carries a consumers block (rowc.py hconv before h_conv) is refused',
                [case_r, out + '.r', '--store', run, '--expect', 'tB2', '--s1', s1x, '--F', fd, '--G', gd])
        ok('[R] ... and nothing was written', not os.path.exists(out + '.r'))
        FX.__exit__()
        with contextlib.redirect_stdout(io.StringIO()):
            convert([case, out, '--s1', s1x, '--F', fo, '--F-base', fb])
        C = json.load(open(out)); w0 = json.load(open(case))['rows'][0]['W']
        r = Fr(C['rows'][0]['W']['value']) / Fr(str(w0))
        ok('with --F-base the case W moves by F - F_base = 0.5 decades (ratio %.6f)' % float(r), abs(float(r) / 10 ** 0.5 - 1) < 1e-12
           and C['consumers']['F']['base']['output_sha256'] == _sha(fb))
        with contextlib.redirect_stdout(io.StringIO()):
            convert([case, out, '--F', fo, '--s1', s1x])
        ok('without a store a bare output is read and hashed (stub form)', json.load(open(out))['consumers']['F']['output_sha256'] == _sha(fo))
    finally:
        shutil.rmtree(d)
    print('%d checks, %d failed' % (n[0], n[1]))
    return 1 if n[1] else 0


if __name__ == '__main__':
    sys.exit(main())
