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
usage: h_conv.py CASE.json OUT.json [--store RUN --scase 1A [--expect tB2]] [--W log10W | --dW dec] [--W-label L]
       [--SF log10SF | --dSF dec] [--SF-label L]
       [--phi-stub X] [--s1 EXACT]"""
import sys, os, json, argparse
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpprov/w/prov')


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('case'); ap.add_argument('out')
    ap.add_argument('--store'); ap.add_argument('--scase', default='1A'); ap.add_argument('--expect', default='')
    ap.add_argument('--W'); ap.add_argument('--W-label', default='FLOAT')
    ap.add_argument('--SF'); ap.add_argument('--SF-label', default='FLOAT')
    ap.add_argument('--dW'); ap.add_argument('--dSF')        # decades by which the store moved F's W and G's S_F
    ap.add_argument('--phi-stub', default='0')
    ap.add_argument('--s1')     # one fixed s1^Xi (exact decimal or p/q), formed first from the provider's K3 by h.py s1 and
    #                             used by F, G and every row here (R-T-87 item 15, point 4); a row's s1 is replaced by it
    a = ap.parse_args()
    C = json.load(open(a.case))
    rep = dict(case=a.case, rows=[], elements=[], refusals=[])
    St = None
    if a.store:
        import storeprov as SP
        import rundigest
        rep['store_digest_before'] = rundigest.store_digest(a.store); rep['store_digest_before'].pop('files')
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
        if a.W is not None:
            rr['W_case'] = row['W']; row['W'] = dict(value=exact_dec(up2(10 ** float(a.W))), label=a.W_label)
        if a.SF is not None:
            rr['S_F_case'] = row['S_F']; row['S_F'] = dict(value=exact_dec(up2(10 ** float(a.SF))), label=a.SF_label)
        for q, d, lab in (('W', a.dW, a.W_label), ('S_F', a.dSF, a.SF_label)):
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
        C['provider'] = dict(store=os.path.abspath(a.store), store_digest=rep['store_digest'])
    json.dump(C, open(a.out, 'w'), indent=1)
    json.dump(rep, open(a.out.replace('.json', '') + '.prov.json', 'w'), indent=1, default=str)
    print(json.dumps(rep, default=str)[:3000])


if __name__ == '__main__':
    main()
