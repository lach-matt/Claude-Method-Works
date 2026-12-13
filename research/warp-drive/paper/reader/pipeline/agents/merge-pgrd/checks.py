import sys, re, subprocess
sys.path.insert(0, '.')
import assemble as a
ch = open('chapters/87-ten-l5.md', encoding='utf-8').read().split('\n')
# line lengths
long = [(i+1, len(l)) for i, l in enumerate(ch) if len(l) > 121]
print('lines > 121:', long)
# wrapped-line starts: lines starting with forbidden prefixes, among changed/new lines
bad = []
for i, l in enumerate(ch):
    if re.match(r'(\+ |- |\* |> |#|=|\|)', l):
        bad.append((i+1, l[:70]))
print('lines starting with + - * > # = | :', bad)
labels = []
for i, l in enumerate(ch):
    for m in re.finditer(r'\{#([^}]+)\}', l):
        labels.append(m.group(1))
print('upper-case labels:', [x for x in labels if x != x.lower()])
print('chapter 87 labels:', len(labels), 'distinct', len(set(labels)))
X = open('crosswalk/87-ten-l5.tsv', encoding='utf-8').read().rstrip('\n').split('\n')
hdr, rows = X[0], X[1:]
print('header', hdr.split('\t'))
print('rows', len(rows), 'all 4 fields:', all(len(r.split('\t')) == 4 for r in rows))
print('PENDING in crosswalk:', sum('PENDING' in r for r in rows))
print('row labels == chapter labels in order:', [r.split('\t')[0] for r in rows] == labels)
head = subprocess.run(['git', 'show', 'HEAD:research/warp-drive/paper/reader/chapters/87-ten-l5.md'],
                      capture_output=True, text=True).stdout
print('chapter 87 labels at HEAD:', len(re.findall(r'\{#([^}]+)\}', head)))
n, lab, p = a.number(a.load())
for k in ['sec:tl5-hfg', 'thm:tl5-hfg', 'thm:tl5-hf4g', 'ch:ten-l5', 'sec:tl5-hf', 'sec:tl5-hf4', 'prop:tl5-hfg-bootstrap',
          'eq:tl5-hfg-closing', 'eq:tl5-hf4g-closing', 'rem:tl5-hfg-powers', 'thm:tl5-hf', 'thm:tl5-hf4']:
    print(k, '->', lab.get(k))
