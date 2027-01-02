"""Item 1075: what the sources themselves call open, each with a token. Stdlib only.
frozen() reads SOURCES-1075.tsv, the sources as they stood at 1075 (the maps change after it); --live compares it with
the record of today; --write makes it anew."""
import csv, html, re, glob, os, sys
H = os.path.dirname(os.path.abspath(__file__)); FROZEN = os.path.join(H, '..', 'SOURCES-1075.tsv')
D = '/home/user/Claude-Method-Works/research/warp-drive/docket68'
LEFT908 = D + '/LEFT-908.tsv'   # the list of 908's places that were left, seated with this page
rd = lambda f: open(f if f.startswith('/') else os.path.join(D, f), encoding='utf-8').read()
cl = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
LI = re.compile(r'<li\b[^>]*>(.*?)(?=</li>|<li\b)', re.S)
TR = re.compile(r'<tr\b[^>]*>(.*?)</tr>', re.S)
def sec(f, i):
    t = rd(f); a = t.index('id="%s"' % i); return t[a:t.index('</section>', a)]
def lead(x):
    b = re.search(r'<b>(.*?)</b>', x, re.S); return cl(b.group(1)) if b else cl(x)[:90]
def tokens():
    T = {}
    o = sec('chainmap.html', 'open')
    cut = lambda a, b=None: o[o.index(a):(o.index(b, o.index(a)) if b else None)]
    first = cut('The eleven questions, in the order of the trip', 'What only a measurement can say')
    for n, x in enumerate(LI.findall(first), 1): T['Q%d' % n] = lead(x)
    only = cut('What only a measurement can say', 'What the rows take as given')
    for n, x in enumerate([r for r in TR.findall(only) if '<td' in r], 1): T['CO%d' % n] = cl(re.search(r'<td[^>]*>(.*?)</td>', x, re.S).group(1))
    given = cut('What the rows take as given', 'What is open beside the trip')
    for n, x in enumerate([r for r in TR.findall(given) if '<td' in r], 1): T['CG%d' % n] = cl(re.search(r'<td[^>]*>(.*?)</td>', x, re.S).group(1))
    a = o.index('What is open beside the trip'); b = o.index('<details', a)
    for n, x in enumerate(LI.findall(o[a:b]), 1): T['CB%d' % n] = lead(x)
    old = o[b:o.index('What was open here and is answered')]
    k = 0
    for m in re.finditer(r'<li\b[^>]*>(.*?)(?=</li>|<li\b)|<tr\b[^>]*>(.*?)</tr>', old, re.S):
        x = m.group(1) or m.group(2)
        if m.group(2) and '<td' not in x: continue
        k += 1; T['CF%d' % k] = (lead(x) if m.group(1) else cl(re.search(r'<td[^>]*>(.*?)</td>', x, re.S).group(1)))[:110]
    bo = sec('bulkmap.html', 'open'); c = bo.index('The older list')
    for n, x in enumerate(LI.findall(bo[:c]), 1): T['BM%d' % n] = lead(x)
    for n, x in enumerate([p for p in re.findall(r'<(?:li|p)\b[^>]*>(.*?)</(?:li|p)>', bo[c:bo.index('Where your places sit')], re.S) if cl(p)], 1): T['BO%d' % n] = cl(x)[:110]
    e = sec('chainmap.html', 'explain')
    for n, x in enumerate(LI.findall(e[e.index('The ten things in full'):]), 1): T['X%d' % n] = lead(x)
    w = sec('chainmap.html', 'now'); w = w[w.index('Owed next'):]
    for n, x in enumerate(LI.findall(w[:w.index('Done since 1013')]), 1): T['OW%d' % n] = cl(x)[:110]
    for r in csv.DictReader(rd('PREMISES-998.tsv').splitlines(), delimiter='\t'): T['P:' + r['name']] = r['general statement'][:110]
    g = rd('GAPS-971.md'); g = g[g.index('## 2. The gaps'):g.index('## 3. What a theorem')]
    for n, l in enumerate([l for l in g.splitlines() if l.startswith('| **')], 1): T['GAP%d' % n] = l.split('|')[1].strip()[:110]
    for r in csv.DictReader(rd('MAGOPEN-1038.tsv').splitlines(), delimiter='\t'): T[r['code']] = r['question'][:110]
    v = rd('DEVICE-1072.md'); p1 = v.index('## 1. On our side'); p2 = v.index('## 2. At position n'); p3 = v.index('## 3. What goes against')
    for c, s in ((1, v[p1:p2]), (2, v[p2:p3])):
        for n, l in enumerate([l for l in s.splitlines() if l.startswith('| ')][1:], 1): T['DEV%d.%d' % (c, n)] = l.split('|')[1].strip()[:110]
    for n, l in enumerate(re.findall(r'(?m)^\d\. (.*)', v[p3:]), 1): T['DEV3.%d' % n] = l[:110]
    for r in csv.DictReader(open(LEFT908, encoding='utf-8'), delimiter='\t'):
        if r['kind'] == 'M to say': T['L908:' + r['file']] = r['words'][:90]
    for f in sorted(glob.glob(D + '/*-10[1-7][0-9].md')):
        n = int(f[-7:-3]); p = os.path.basename(f)[:-3]
        if not 1017 <= n <= 1072: continue
        t = open(f, encoding='utf-8').read(); q = re.sub(r'\s+', ' ', t)
        m = re.search(r'\bleast sure\b:?\**:?\**\s*(.{0,160})', q, re.I) if re.search(r'(?i)least sure', q) else None
        if m: T['LS:' + p] = m.group(1)[:150]
        m = re.search(r'(?i)(?:\*\*)?(?:a )?forecasts?,? that (?:could fail|could be wrong|can fail)[^.]*\.?\**\s*(.{0,160})', q)
        if m: T['F:' + p] = m.group(1)[:150]
    g = rd('GIVENS-1044.md'); g = g[g.index('## 2. The fifteen'):g.index('## 3. Within our edges')]
    for l in g.splitlines():
        m = re.match(r'\| \*\*([A-Z]+);\*\*', l)
        if m: T['NM:' + m.group(1)] = l.split('|')[6].strip()[:110]
    R = rd('M-RULINGS-2026-10-03.md')
    for n in (1076, 1077, 1078, 1079): T['M%d' % n] = re.search(r'(?m)^%d\. \*\*(.{0,110})' % n, R).group(1)
    if 'The chain of\n    877 is left' in R or re.search(r'The chain of\s+877 is left', R): T['M963'] = 'which chain is meant at 877'
    return T
def station_rows():
    PAGE = rd('chainmap.html')
    S = 'demand supply source formation address holding crossing information arrival'.split(); out = {}
    for k, x in enumerate(S, 1):
        a = PAGE.index('id="%s" ' % x); p = cl(PAGE[a:PAGE.index('<div class="body">', a)])
        out[k] = re.findall(r"([A-Z][A-Za-z0-9']*) \(\d+\)", p)
    return out
OLDW = [('DEVICE-1072.md', 'what ties so many'), ('CHECK-HOLES-1051.md', 'what ties so many'), ('chainmap.html', 'what ties so many'), ('chainmap.html', 'nothing known makes so many')]
def live():
    return [('item', a, b) for a, b in tokens().items()] + [('station', str(k), ' '.join(v)) for k, v in station_rows().items()] \
        + [('old text', f + ' :: ' + w, str(rd(f).count(w))) for f, w in OLDW]
def frozen():
    R = [l.split('\t') for l in open(FROZEN, encoding='utf-8').read().split('\n')[1:] if l]
    return {b: c for a, b, c in R if a == 'item'}, {int(b): c.split() for a, b, c in R if a == 'station'}, {tuple(b.split(' :: ')): c for a, b, c in R if a == 'old text'}
if __name__ == '__main__':
    if '--write' in sys.argv: open(FROZEN, 'w', encoding='utf-8').write('kind\tkey\ttext\n' + '\n'.join('\t'.join(x.replace('\t', ' ') for x in r) for r in live()) + '\n')
    if '--live' in sys.argv:
        F = {(a, b) for a, b, c in (l.split('\t') for l in open(FROZEN, encoding='utf-8').read().split('\n')[1:] if l)}; L = {(a, b) for a, b, c in live()}
        print('gone since:', sorted(F - L) or 'none'); print('new since:', sorted(L - F) or 'none')
    T = frozen()[0]; print(len(T), 'items,', len(frozen()[1]), 'stations')
