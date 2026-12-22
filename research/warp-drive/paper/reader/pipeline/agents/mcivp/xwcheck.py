import re, sys, glob, os
os.chdir('/home/user/Claude-Method-Works/research/warp-drive/paper/reader')
LRX = re.compile(r"\{#((?:part|ch|app|sec|thm|lem|prop|cor|def|rem|eq):[a-z0-9\-]+)\}")
bad = 0
for ch in sorted(glob.glob('chapters/*.md')):
    base = os.path.basename(ch)[:-3]
    labels = []
    for line in open(ch, encoding='utf-8'):
        labels += LRX.findall(line)
    xw = 'crosswalk/%s.tsv' % base
    if not os.path.exists(xw):
        if labels: print('NO CROSSWALK', base, len(labels))
        continue
    rows = open(xw, encoding='utf-8').read().split('\n')
    if rows and rows[-1] == '': rows = rows[:-1]
    hdr, body = rows[0], rows[1:]
    nf = [i for i, r in enumerate(body) if len(r.split('\t')) != 4]
    pend = [i for i, r in enumerate(body) if 'PENDING' in r]
    xl = [r.split('\t')[0] for r in body]
    ok = xl == labels
    if not ok or nf or pend or (len(sys.argv) > 1 and base in sys.argv[1:]):
        print(base, 'labels', len(labels), 'rows', len(body), 'match', ok, 'badfields', nf[:5], 'pending', pend[:5])
    if not ok:
        bad += 1
        for i, (a, b) in enumerate(zip(xl, labels)):
            if a != b:
                print('   first mismatch at row', i + 2, a, b); break
print('files mismatching:', bad)
