"""bind.py -- WP-DN0: the md5 binding of every output pickle to its inputs, read from the md5s each program recorded
in its own output, checked against the files now on disk.  Writes out/BINDING.tsv.

    python3 bind.py
"""
import os, sys, pickle, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
HIER = os.path.join(HERE, '..', '..', 'bsolv', 's2A_dd', 's2A_hier.bin')      # read only


def md5(fn):
    h = hashlib.md5()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    rows = []
    bad = 0
    ondisk = {}
    for fn in sorted(os.listdir(OUT)):
        if fn.endswith('.pkl') and 'trial' not in fn:
            ondisk[fn] = md5(os.path.join(OUT, fn))
    for fn in sorted(ondisk):
        d = pickle.load(open(os.path.join(OUT, fn), 'rb'))
        ins = []
        if fn.startswith('case_'):
            ins.append(('source', d.get('src', '?'), d.get('src_md5')))
        else:
            cs = d.get('case') or ('pilot' if fn.startswith('b9_pilot') else None)
            if 'pkl_md5' in d:
                ins.append(('case pkl', 'case_%s.pkl' % cs, d['pkl_md5']))
            if 'case_md5' in d:
                ins.append(('case pkl', 'case_pilot.pkl', d['case_md5']))
            for k, nm in (('b3_md5', 'b3_%s.pkl' % cs), ('b2_md5', 'b2_%s.pkl' % cs), ('b5_md5', 'b5_%s.pkl' % cs)):
                if k in d:
                    ins.append((k[:2], nm, d[k]))
            if 'hier_md5' in d:
                ins.append(('hierarchy', 's2A_hier.bin', d['hier_md5']))
            if 'src_md5' in d:
                ins.append(('source', '(production)', d['src_md5']))
            for k, v in sorted(d.get('code_md5', {}).items()):
                ins.append(('code', k, v))
            for k in ('gen_n0_md5', 'gen_k_md5', 'gen_u_md5'):
                if k in d:
                    ins.append(('code', k[:-4] + '.py', d[k]))
        for (kind, nm, m) in ins:
            status = ''
            if kind == 'source' and os.path.isabs(str(nm)) and os.path.exists(nm):
                status = 'MATCH' if md5(nm) == m else 'SOURCE-CHANGED'
                if status != 'MATCH':
                    bad += 1
            elif kind == 'hierarchy' and os.path.exists(HIER):
                status = 'MATCH' if md5(HIER) == m else 'SOURCE-CHANGED'
            elif nm in ondisk:
                status = 'MATCH' if ondisk[nm] == m else 'STALE'
            elif kind == 'code' and os.path.exists(os.path.join(HERE, nm)):
                status = 'MATCH' if md5(os.path.join(HERE, nm)) == m else 'CODE-CHANGED'
            if status in ('STALE',):
                bad += 1
            rows.append((fn, ondisk[fn], kind, nm, m, status))
    with open(os.path.join(OUT, 'BINDING.tsv'), 'w') as f:
        f.write('output\toutput_md5\tinput_kind\tinput\tinput_md5_recorded\tstatus_now\n')
        for r in rows:
            f.write('\t'.join(str(x) for x in r) + '\n')
    for r in rows:
        print('%-18s %s  %-9s %-16s %s %s' % (r[0], r[1][:8], r[2], os.path.basename(str(r[3]))[:16], r[4], r[5]))
    print('STALE or changed bindings:', bad)


if __name__ == '__main__':
    main()
