"""WP-G1 (b): the row constants R_rho, R_0, r_Mrho, r_M0, C_rho_eps, c_epsM for H, each an upper end with its label and
the text line that defines the quantity it bounds, and the hook that sets them into a WPH/1 case file.

  rowc.py assemble --G G1OUT.json [--G-digests DIGESTS.json] --s1 S1.json [--store RUN]
                   --cinf-rho X[:LABEL] --cinf-0 X[:LABEL] --case CASE.json --out ROWC.json
  rowc.py hconv CASE.json ROWC.json OUT.json [--store RUN] [--s1 S1.json]
  rowc.py selftest

What each constant is (WPH section 1.2; none of the six names occurs in chapter 87, WPH 135):
  R_rho, R_0     the coefficients of rho and eta_0 in r_w: r_(w,s) := mu^(-3/2) (int_(-10)^(u*) sup_(Sigma_1(t,v*)) b_(o,s) dt
                 + int_(1/2)^(v*) sup_(Sigma_2(u*,t)) b_(i,s) dt), b_(o,s) := f_0 (C_(P,rho) rho + C_(P,0) eta_0) + f_2 g (K_rho
                 rho + K_0 eta_0) (87:5833-5837; r_w 4621-4622), in the aleph form (def:tl5-hfaleph-constants 87:11990,
                 K^D_rho, K^D_0 kept in their aleph forms, 11985) that WPP's products() forms (wpp.py 616559af 230-238):
                 b_ro = f0 C_(P,rho)^v + f2o K^D_rho, b_0o = f0 C_(P,0)^v + f2o K^D_0 (the i forms with f1, f2i).
                 The sup of the sum is bounded by the sum of the sups, so R_rho rho + R_0 eta_0 bounds r_w.
                 G (g1run.py) forms them per cell on SLAB-G's slabs (integrals.r_w, R-SLAB-G code_fix bd46f5fd).
  Phi            G's factor: K^D_rho = C_(P,rho)^v K^D(1, k_B) (def:tl5-hfd-constants 7413-7416 with K_rho = C_(P,rho)^v k_B,
                 6415-6420 via WPP), so b_ro = C_(P,rho)^v (f0 + f2o K^D(1, k_B)) and R_rho <= sup C_(P,rho)^v * Phi with
                 Phi := mu^(-3/2) (int sup (f0 + f2o K^D(1,k_B)) + int sup (f1 + f2i K^D(1,k_B))); likewise R_0 <=
                 sup C_(P,0)^v * Phi where C_(P,0)^0 k_A <= C_(P,0)^v k_B (then K_0 = C_(P,0)^v k_B; measured at every
                 node of the dump with ratio <= 0.66; to be checked on F's cells when they come).  C_(inf,rho) = C_(P,rho)^v
                 and C_(inf,0) = C_(P,0)^v are F's side (WP-F1, cinf.py): named inputs here.
  r_Mrho, r_M0   the coefficients of rho and eta_0 in r_M^u (87:7197-7198; r_M 4993): SLAB-G's integrals.r_M forms them
                 from S_M's slab sums, which need about twenty point functions (Om, m, v6R3, v8R3, kk2, k2p, k0u, kmu, w1,
                 w2, lG, lJG, LP2, D, dg2, kg, l2, v4R3, v6, v4, k2z, vol) for which no producer exists; NOT BUILT: the
                 case file's value (FLOAT, the evaluator) is carried and so labelled.
  C_rho_eps      the coefficient of rho in eps^w := S[s_N[2Ric] + 2 s_1^v g_rho^v k_2 rho] (87:6486): SLAB-G's S_norm
                 (conv_r) with the same point functions' family (k2, g_rho); NOT BUILT here: carried, FLOAT.
  c_epsM         the coefficient of rho eta_0 in eps_M^u (87:7199): from r_M's sums; NOT BUILT: carried, FLOAT.
The text determines each of the six (the lines above); none is left undetermined by it."""
import os, sys, json, argparse, hashlib, math
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, 'vendor', 'prov')]
ORDER = ['PROVED', 'CHOICE', 'MIXED', 'FLOAT']

TEXT = {
    'R_rho': '87:5833-5837 (r_(w,s), b_(o,s), b_(i,s)); r_w 4621-4622; aleph form 11990 with K^D kept 11985',
    'R_0': '87:5833-5837; 4621-4622; 11990',
    'r_Mrho': '87:7197-7198 (r_M^u); r_M 4993',
    'r_M0': '87:7197-7198 (r_M^u); r_M 4993',
    'C_rho_eps': '87:6486 (eps^w)',
    'c_epsM': '87:7199 (eps_M^u); eps_M 4994',
}
NOT_BUILT = {
    'r_Mrho': 'SLAB-G r_M needs S_M\'s point functions (Om, m, v6R3, v8R3, kk2, k2p, k0u, kmu, w1, w2, lG, lJG, LP2, D, dg2, kg, '
              'l2, v4R3, v6, v4, k2z, vol): no producer on the store or from PORT-B',
    'r_M0': 'as r_Mrho',
    'C_rho_eps': 'SLAB-G S_norm (conv_r) on the same family (k2, g_rho^v): no producer',
    'c_epsM': 'as r_Mrho (eps_M^u from the same sums)',
}


class Refused(Exception):
    pass


def weakest(*ls):
    return ORDER[max(ORDER.index(l if l in ORDER else 'FLOAT') for l in ls)]


def _sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def exact_dec(x):
    q = Fr(float(x))
    if q.denominator == 1:
        return str(q.numerator)
    k = 0; d = q.denominator
    while d % 2 == 0: d //= 2; k += 1
    while d % 5 == 0: d //= 5; k += 1
    n = q * 10 ** k
    s = str(abs(n.numerator)).rjust(k + 1, '0')
    return ('-' if n < 0 else '') + s[:-k] + '.' + s[-k:]


def up(x, k=2):
    for _ in range(k):
        x = math.nextafter(x, math.inf)
    return x


def mul_up(a, b):
    return up(float(a) * float(b))


def named(s):
    """'X' or 'X:LABEL' -> (float, label)"""
    v, _, lab = str(s).partition(':')
    return float(v), (lab or 'FLOAT')


def read_G(fn, digests=None, s1=None, store_digest=None):
    """G's output through drun-style digests when given; checks as h_conv.read_consumer"""
    rec = dict(given=os.path.abspath(fn), given_sha256=_sha(fn))
    if digests:
        d = json.load(open(digests))
        if d.get('rc') != 0:
            raise Refused('G: rc %s' % d.get('rc'))
        if d['before']['digest'] != d['after']['digest'] or d.get('moved'):
            raise Refused('G: the store moved during the run')
        if store_digest is not None and d['before']['digest'] != store_digest:
            raise Refused('G read store %s, not %s' % (d['before']['digest'][:16], store_digest[:16]))
        if _sha(d['output']) != d['output_sha256'] or os.path.abspath(d['output']) != os.path.abspath(fn):
            raise Refused('G: the output does not hash to the digests file\'s record')
        rec.update(digests=os.path.abspath(digests), digests_sha256=_sha(digests), store_digest=d['before']['digest'])
    o = json.load(open(fn))
    if store_digest is not None:
        sb = (o.get('store_before') or {}).get('digest')
        if sb != store_digest or o.get('store_moved'):
            raise Refused('G\'s own record names store %s (moved %s), not %s' % (str(sb)[:16], o.get('store_moved'), store_digest[:16]))
    if s1 is not None:
        want = json.load(open(s1))['s1']
        got = (o.get('s1_used') or {}).get('s1')
        if got is None or Fr(got) != Fr(want):
            raise Refused('G used s1 %s, not %s' % (got, want))
    return o, rec


def assemble(a):
    sd = None
    if a.store:
        import rundigest
        sd = rundigest.store_digest(a.store)['digest']
    o, rec = read_G(a.G, a.G_digests, a.s1, sd)
    rw = o['r_w']
    if 'phi' not in rw:
        raise Refused('G output has no Phi row')
    Phi = float(rw['phi']['R']); glab = rw['phi']['label']
    if o.get('base') == 'SlabStore' and glab == 'PROVED':
        # R-WP-G1: a store run keeps PROVED only when no name fell back to the stub and every m1 name is PROVED
        fb = (o.get('store_account') or {}).get('fell_back_cell_pieces') or {'?': 1}
        m1l = o.get('m1_labels') or {'?': 'FLOAT'}
        if any(int(v) for v in fb.values()) or any(v != 'PROVED' for v in m1l.values()):
            glab = 'MIXED'
    crho, lrho = named(a.cinf_rho); c0, l0 = named(a.cinf_0)
    C = json.load(open(a.case)) if a.case else None
    out = dict(schema='WPG1-ROWC/1', G=rec, G_K=o.get('K'), G_base=o.get('base'), G_m1=o.get('m1'), s1=o.get('s1_used'),
               store_digest=sd, theta='0.6875', mu='1e-05', s_flat='0.0003', rows={})
    out['rows']['Phi'] = dict(hi=exact_dec(Phi), float=Phi, label=glab, src='G r_w(Pho, Phi), K=%s' % o.get('K'),
                              text=TEXT['R_rho'])
    # R-WP-G1: R_0 = C_(inf,0) Phi rests on the K_0 condition; its label is at most the condition's (FLOAT unless a
    # k0check.py file says PROVED for this G output's cells)
    k0lab, k0src = 'FLOAT', 'measured at the dump nodes only (k0check.py --nodes); not proved on G\'s cells'
    if getattr(a, 'k0', None):
        K0 = json.load(open(a.k0))
        k0lab = K0.get('label', 'FLOAT') if K0.get('G_sha256') == rec['given_sha256'] else 'FLOAT'
        k0src = '%s (sha256 %s)' % (os.path.abspath(a.k0), _sha(a.k0))
    for q, c_, l_ in (('R_rho', crho, lrho), ('R_0', c0, l0)):
        v = mul_up(c_, Phi)
        lab = weakest(glab, l_) if q == 'R_rho' else weakest(glab, l_, k0lab)
        out['rows'][q] = dict(hi=exact_dec(v), float=v, label=lab, text=TEXT[q],
                              src='sup C_(inf,%s) * Phi with C_(inf,%s) = %r (%s), a named input from F\'s side'
                                  % (q[2:], q[2:], c_, l_))
        rn = {'R_rho': 'rho', 'R_0': '0'}[q]
        if rn in rw:
            out['rows'][q]['per_cell'] = dict(hi=exact_dec(float(rw[rn]['R'])), float=float(rw[rn]['R']), label=rw[rn]['label'],
                                              src='G r_w(b_%so, b_%si) with the base\'s per-cell C_(P,%s)^v' % (rn, rn, rn))
    out['rows']['R_0']['condition_label'] = k0lab; out['rows']['R_0']['condition_src'] = k0src
    out['rows']['R_0']['condition'] = ("K_0 = C_(P,0)^v k_B, i.e. C_(P,0)^0 k_A <= C_(P,0)^v k_B on D^kappa (at every node of "
                                       "the WPP dump the ratio is at most 0.66, with the evaluator's k_A)")
    th = None
    if C is not None:
        rows = [r for r in C['rows'] if abs(float(r['theta']) - 0.6875) < 1e-12]
        th = rows[0] if rows else None
    for q in ('r_Mrho', 'r_M0', 'C_rho_eps', 'c_epsM'):
        v = th[q] if th is not None else None
        v = v['value'] if isinstance(v, dict) else v
        out['rows'][q] = dict(hi=None if v is None else exact_dec(float(v)), float=None if v is None else float(v),
                              label='FLOAT', text=TEXT[q], src='NOT BUILT: ' + NOT_BUILT[q] + '; the case file\'s value carried')
    tmp = a.out + '.tmp'
    json.dump(out, open(tmp, 'w'), indent=1); os.replace(tmp, a.out)
    print(json.dumps({k: (v['hi'], v['label']) for k, v in out['rows'].items()}, indent=1))
    return out


def hconv(case, rowc, outfn, store=None, s1=None):
    """the hook: set R_rho, R_0 into the rows of a WPH/1 case file at G's theta; the four not built keep the case file's
    values (the same numbers rowc carries); every other row keeps its values (G's inputs are at the dump's theta).
    Refuses on a store digest or s1 that differs (only when --store / --s1 are given).  NOTE (R-WP-G1): WP-PROV2's
    h_conv.py (78dcf05e, line 152) replaces the case file's 'consumers' block with {F, G}, so the 'rowc' entry written
    here does not survive h_conv and hbind does not bind it; see R-WP-G1's procedure."""
    C = json.load(open(case)); Rr = json.load(open(rowc))
    if store:
        import rundigest
        sd = rundigest.store_digest(store)['digest']
        if Rr.get('store_digest') != sd:
            raise Refused('rowc read store %s, not %s' % (str(Rr.get('store_digest'))[:16], sd[:16]))
    if s1 and Fr(json.load(open(s1))['s1']) != Fr((Rr.get('s1') or {}).get('s1', '0')):
        raise Refused('rowc s1 differs from %s' % s1)
    rep = []
    for row in C['rows']:
        if abs(float(row['theta']) - float(Rr['theta'])) > 1e-12:
            rep.append(dict(theta=row['theta'], set=[])); continue
        done = []
        for q in ('R_rho', 'R_0'):
            r = Rr['rows'][q]
            row[q] = dict(value=r['hi'], label=r['label']); done.append(q)
        rep.append(dict(theta=row['theta'], set=done))
    C.setdefault('consumers', {})['rowc'] = dict(path=os.path.abspath(rowc), sha256=_sha(rowc), rows=rep)
    tmp = outfn + '.tmp'
    json.dump(C, open(tmp, 'w'), indent=1); os.replace(tmp, outfn)
    return rep


def bindcheck(hset, conv, rowc, h=None):
    """R-WP-G1: what hbind.py does not check for G's rows.  hbind binds F and G (WPP's S_F) only and ignores
    consumers.rowc, so after `hbind bind CONV ...` this holds that CONV is the file hbind bound, that CONV carries this
    rowc.json, that rowc read the set's store digest and s1, that the G output rowc read is on disk unchanged, that CONV's
    rows at G's theta hold rowc's values, and (with h = h_conv's output) that CONV differs from h only there and in
    consumers.rowc.  Returns a dict; raises Refused on the first failure."""
    St = json.load(open(hset)); Cv = json.load(open(conv)); Rr = json.load(open(rowc))
    if (St.get('conv') or {}).get('sha256') != _sha(conv):
        raise Refused('%s is not the case file the set bound (set: %s)' % (conv, (St.get('conv') or {}).get('sha256')))
    cr = (Cv.get('consumers') or {}).get('rowc') or {}
    if cr.get('sha256') != _sha(rowc):
        raise Refused('the case file carries rowc %s, not %s' % (cr.get('sha256'), _sha(rowc)))
    sd = (St.get('store') or {}).get('digest')
    if sd is None or Rr.get('store_digest') != sd:
        raise Refused('rowc read store %s, the set is bound to %s' % (Rr.get('store_digest'), sd))
    if Fr(str((Rr.get('s1') or {}).get('s1', '0'))) != Fr(str(St.get('s1'))):
        raise Refused('rowc s1 %s is not the set\'s s1 %s' % ((Rr.get('s1') or {}).get('s1'), St.get('s1')))
    g = Rr.get('G') or {}
    if not g.get('given') or not os.path.exists(g['given']) or _sha(g['given']) != g.get('given_sha256'):
        raise Refused('the G output rowc read (%s) is missing or changed' % g.get('given'))
    rows = [r for r in Cv['rows'] if abs(float(r['theta']) - float(Rr['theta'])) <= 1e-12]
    for r in rows:
        for q in ('R_rho', 'R_0'):
            if r.get(q) != dict(value=Rr['rows'][q]['hi'], label=Rr['rows'][q]['label']):
                raise Refused('row theta %s: %s is %s, not rowc\'s' % (r['theta'], q, r.get(q)))
    if not rows:
        raise Refused('no row of the case file is at rowc\'s theta %s' % Rr['theta'])
    if h is not None:
        H0 = json.load(open(h)); C2 = json.loads(json.dumps(Cv))
        C2.get('consumers', {}).pop('rowc', None)
        for r0, r2 in zip(H0['rows'], C2['rows']):
            if abs(float(r2['theta']) - float(Rr['theta'])) <= 1e-12:
                for q in ('R_rho', 'R_0'):
                    r2[q] = r0.get(q)
        if C2 != H0:
            raise Refused('%s differs from %s beyond R_rho, R_0 at theta %s and consumers.rowc' % (conv, h, Rr['theta']))
    return dict(ok=True, set_id=St.get('set_id'), store_digest=sd, s1=St.get('s1'), rowc_sha256=_sha(rowc),
                conv_sha256=_sha(conv), rows_at_theta=len(rows))


def selftest():
    """exact_dec round trip, mul_up >= the exact product, weakest order, hconv sets only G's theta row; one control fails"""
    import tempfile
    ok = []
    for x in (1.5991e15, 3.141592653589793, 2.0 ** -40):
        ok.append(Fr(exact_dec(x)) == Fr(x))
    a, b = 217.13, 5.49e13
    ok.append(Fr(mul_up(a, b)) >= Fr(a) * Fr(b))
    ok.append(weakest('PROVED', 'FLOAT') == 'FLOAT' and weakest('PROVED', 'PROVED') == 'PROVED')
    d = tempfile.mkdtemp()
    case = dict(rows=[dict(theta=0.5, R_rho=1.0, R_0=1.0), dict(theta=0.6875, R_rho=1.0, R_0=1.0)])
    json.dump(case, open(os.path.join(d, 'c.json'), 'w'))
    json.dump(dict(theta='0.6875', rows=dict(R_rho=dict(hi='2', label='FLOAT'), R_0=dict(hi='3', label='FLOAT')), s1=dict(s1='1/2')),
              open(os.path.join(d, 'r.json'), 'w'))
    hconv(os.path.join(d, 'c.json'), os.path.join(d, 'r.json'), os.path.join(d, 'o.json'))
    C = json.load(open(os.path.join(d, 'o.json')))
    ok.append(C['rows'][0]['R_rho'] == 1.0 and C['rows'][1]['R_rho'] == dict(value='2', label='FLOAT'))
    try:
        json.dump(dict(s1='1/3'), open(os.path.join(d, 's.json'), 'w'))
        hconv(os.path.join(d, 'c.json'), os.path.join(d, 'r.json'), os.path.join(d, 'o2.json'), s1=os.path.join(d, 's.json'))
        ctrl = False
    except Refused:
        ctrl = True
    ok.append(ctrl)                                               # control: a different s1 must be refused
    # R-WP-G1: (a) R_0 is not PROVED without a K_0 proof although G and both C_inf are PROVED; (b) a moved store is refused
    # by assemble and by hconv; (c) the unmoved store passes
    import rundigest
    st = os.path.join(d, 'store'); os.makedirs(st)
    json.dump(dict(run='x'), open(os.path.join(st, 'config.json'), 'w'))
    D0 = rundigest.store_digest(st)['digest']
    g = dict(r_w=dict(phi=dict(R=2.0, label='PROVED')), base='SlabStore', K=3, store_before=dict(digest=D0), store_moved=False,
             s1_used=dict(s1='1/2'), store_account=dict(fell_back_cell_pieces=dict(Lk1=0)), m1_labels=dict(zfr='PROVED'))
    gf = os.path.join(d, 'g.json'); json.dump(g, open(gf, 'w'))
    json.dump(dict(s1='1/2'), open(os.path.join(d, 's12.json'), 'w'))
    ns = argparse.Namespace(G=gf, G_digests=None, s1=os.path.join(d, 's12.json'), store=st, cinf_rho='3:PROVED', cinf_0='5:PROVED',
                            case=None, out=os.path.join(d, 'rw.json'), k0=None)
    R0 = assemble(ns)['rows']
    ok.append(R0['R_rho']['label'] == 'PROVED' and R0['R_0']['label'] == 'FLOAT')       # (a), and (c) passed
    json.dump(dict(run='y'), open(os.path.join(st, 'config.json'), 'w'))                  # the store moves
    try:
        assemble(ns); mv = False
    except Refused:
        mv = True
    ok.append(mv)                                                 # control: assemble on a moved store must be refused
    try:
        hconv(os.path.join(d, 'c.json'), os.path.join(d, 'rw.json'), os.path.join(d, 'o3.json'), store=st); mh = False
    except Refused:
        mh = True
    ok.append(mh and not os.path.exists(os.path.join(d, 'o3.json')))   # control: hconv on a moved store, nothing written
    # R-WP-G1 bindcheck: a set naming the right case file passes; a rowc.json moved by one byte and a set on another
    # store digest are refused
    json.dump(dict(run='x'), open(os.path.join(st, 'config.json'), 'w'))                  # the store back as it was
    rw = assemble(ns)
    hj = os.path.join(d, 'h.json'); json.dump(dict(rows=case['rows'], consumers=dict(F={}, G={})), open(hj, 'w'))
    hg = os.path.join(d, 'hg.json'); hconv(hj, os.path.join(d, 'rw.json'), hg, store=st)
    hs = os.path.join(d, 'hset.json')
    json.dump(dict(conv=dict(sha256=_sha(hg)), store=dict(digest=D0), s1='1/2', set_id='t'), open(hs, 'w'))
    try:
        ok.append(bindcheck(hs, hg, os.path.join(d, 'rw.json'), hj)['ok'])
    except Refused:
        ok.append(False)
    open(os.path.join(d, 'rw.json'), 'a').write(' ')
    try:
        bindcheck(hs, hg, os.path.join(d, 'rw.json')); ok.append(False)
    except Refused:
        ok.append(True)                                           # control: a changed rowc.json is refused
    json.dump(dict(conv=dict(sha256=_sha(hg)), store=dict(digest='0' * 64), s1='1/2'), open(hs, 'w'))
    try:
        bindcheck(hs, hg, os.path.join(d, 'rw.json')); ok.append(False)
    except Refused:
        ok.append(True)                                           # control: a set on another store is refused
    print('rowc selftest', 'PASS' if all(ok) else 'FAIL', ok)
    return all(ok)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == 'selftest':
        return 0 if selftest() else 1
    if argv and argv[0] == 'hconv':
        ap = argparse.ArgumentParser(); ap.add_argument('case'); ap.add_argument('rowc'); ap.add_argument('out')
        ap.add_argument('--store'); ap.add_argument('--s1'); a = ap.parse_args(argv[1:])
        try:
            print(json.dumps(hconv(a.case, a.rowc, a.out, a.store, a.s1)))
        except Refused as e:
            print('REFUSED', e); return 3
        return 0
    if argv and argv[0] == 'bindcheck':          # R-WP-G1: rowc.py bindcheck HSET CONV ROWC [--h H_CONV_OUTPUT]
        ap = argparse.ArgumentParser(); ap.add_argument('hset'); ap.add_argument('conv'); ap.add_argument('rowc')
        ap.add_argument('--h'); a = ap.parse_args(argv[1:])
        try:
            print(json.dumps(bindcheck(a.hset, a.conv, a.rowc, a.h)))
        except Refused as e:
            print('REFUSED', e); return 3
        return 0
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd'); ap.add_argument('--G', required=True); ap.add_argument('--G-digests', dest='G_digests')
    ap.add_argument('--s1'); ap.add_argument('--store'); ap.add_argument('--cinf-rho', dest='cinf_rho', required=True)
    ap.add_argument('--cinf-0', dest='cinf_0', required=True); ap.add_argument('--case'); ap.add_argument('--out', required=True)
    ap.add_argument('--k0')     # R-WP-G1: k0check.py's file for this G output; without it R_0's label is at most FLOAT
    a = ap.parse_args(argv)
    try:
        assemble(a)
    except Refused as e:
        print('REFUSED', e); return 3
    return 0


if __name__ == '__main__':
    sys.exit(main())
