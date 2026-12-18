import re, sys
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader')
import assemble as A
def labels(path):
    out = []
    for ln in open(path, encoding='utf-8').read().split('\n'):
        for rx, kind in ((A.PART_RX, 'part'), (A.CH_RX, 'ch'), (A.APP_RX, 'app')):
            m = rx.match(ln)
            if m: out.append('%s:%s' % (kind, m.group(2)))
        m = A.SEC_RX.match(ln) or A.SUB_RX.match(ln)
        if m and ln.startswith('###') and m.group(2): out.append('sec:' + m.group(2))
        for m in A.RES_RX.finditer(ln): out.append('%s:%s' % (m.group(2), m.group(3)))
        m = A.EQ_RX.search(ln)
        if m: out.append('eq:' + m.group(1))
    return out
def check(ch, cw):
    L = labels(ch)
    rows = open(cw, encoding='utf-8').read().split('\n')
    assert rows[-1] == '', 'no final newline'
    rows = rows[:-1]
    hdr, body = rows[0], rows[1:]
    bad = [i for i, r in enumerate(body, 2) if r.count('\t') != 3]
    keys = [r.split('\t')[0] for r in body]
    pend = [i for i, r in enumerate(body, 2) if 'PENDING' in r]
    print(cw.split('/')[-1], 'labels', len(L), 'rows', len(body), 'same order', keys == L, 'bad-fields', bad, 'pending', pend, 'header', hdr == 'label\tsource\tsource_name\tnote')
    if keys != L:
        import difflib
        for d in difflib.unified_diff(L, keys, lineterm='', n=1): print(' ', d)
if __name__ == '__main__':
    check(sys.argv[1], sys.argv[2])
