import os, sys, glob, re
os.chdir(sys.argv[1]); sys.path.insert(0, '.')
import assemble as a
# 1. raw chapter lines
long_raw = [(p, i + 1, len(l)) for p in sorted(glob.glob('chapters/*.md'))
            for i, l in enumerate(open(p, encoding='utf-8').read().split('\n')) if len(l) > 121]
print('chapter lines over 121:', long_raw[:5], len(long_raw))
n, l, p1 = a.number(a.load()); f, c, o, p2 = a.resolve(n, l)
long_asm = [(i + 1, len(x)) for i, x in enumerate(f) if len(x) > 121]
print('assembled lines:', len(f), 'over 121:', long_asm[:5], len(long_asm))
# 2. wrapped-line starts: a line that continues a paragraph (previous line non-blank) and starts with a marker
MK = ('+ ', '- ', '* ', '> ', '#', '=', '|')
def scan(lines, lo, hi, name):
    hits = []
    for i in range(max(lo, 1), hi):
        s = lines[i]
        if lines[i - 1].strip() == '' : continue
        t = s.lstrip(' ') if not s.startswith('    ') else None   # indented displays are code-like blocks
        if t is None: continue
        if t.startswith(MK):
            hits.append((name, i + 1, s[:70]))
    return hits
C = '83-localised-data'
lines = open('chapters/%s.md' % C, encoding='utf-8').read().split('\n')
regions = {'01-introduction': (190, 195), '03-theorems': (375, 382), '83-localised-data': [(7, 15), (595, 2392)],
           '90-scope': (200, 219), '95-standard-results': (465, 498), '98-references': (25, 163)}
hits = []
for ch, rg in regions.items():
    L = open('chapters/%s.md' % ch, encoding='utf-8').read().split('\n')
    for lo, hi in (rg if isinstance(rg, list) else [rg]):
        hits += scan(L, lo - 1, hi, ch)
for h in hits: print('marker-start', h)
print('chapter marker hits:', len(hits))
# assembled: locate the new region and scan
txt = f
i0 = next(i for i, x in enumerate(txt) if 'Exact localisation on the ingoing cone' in x and x.startswith('**Lemma'))
i1 = next(i for i, x in enumerate(txt) if x.startswith('### ') and 'The static Killing field and the charge' in x)
ah = scan(txt, i0, i1, 'PAPER')
for h in ah: print('asm marker-start', h)
print('assembled new region', i0 + 1, i1 + 1, 'marker hits:', len(ah))
