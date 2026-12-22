import re, sys, difflib, hashlib
old = open(sys.argv[1], encoding='utf-8').read().split('\n')
new = open(sys.argv[2], encoding='utf-8').read().split('\n')
pi = new.index('### Placement'); cw = new.index('### Crosswalk rows')
print('md5', hashlib.md5('\n'.join(new).encode()).hexdigest(), 'lines (wc -l)', len(new) - 1, 'placement', pi + 1, 'crosswalk', cw + 1)
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
added = []
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op != 'equal':
        added += list(range(b1, b2))
print('added/changed lines', len(added))
# lengths: every line <= 121 outside the crosswalk TSV rows; added lines <= 120
bad = [(i + 1, len(new[i])) for i in range(len(new)) if len(new[i]) > 121 and not (i > cw and '\t' in new[i])]
print('lines > 121 (non-TSV):', bad)
badadd = [(i + 1, len(new[i])) for i in added if len(new[i]) > 120 and '\t' not in new[i]]
print('added lines > 120 (non-TSV):', badadd)
tsvadd = [(i + 1, len(new[i])) for i in added if '\t' in new[i]]
print('added TSV rows (exempt) and lengths:', tsvadd)
# forbidden wrapped starts on added lines (a list item's own '- ' at the start of an item is not a wrapped line)
fs = re.compile(r'^\s*(\+ |- |\* |> |#|=|\|)')
for i in added:
    ln = new[i]
    if fs.match(ln):
        print('  starts:', i + 1, repr(ln[:40]))
# labels lowercase
labs = re.findall(r'\{#([^}]+)\}', '\n'.join(new[:pi])) + re.findall(r'\[\[([^\]]+)\]\]', '\n'.join(new))
print('non-lowercase labels:', [l for l in labs if l != l.lower()])
# pending markers and slots unchanged
for k in ('[[pending:', '⟨to be entered⟩'):
    print(k, '\n'.join(old).count(k), '->', '\n'.join(new).count(k))
# appendix text: no hfpi, no file names / code words in added appendix lines
txt = '\n'.join(new[:pi])
print('hfpi in appendix text:', txt.count('hfpi'), '; hfomega4 in appendix text:', txt.count('hfomega4'))
for i in added:
    if i < pi:
        for pat in (r'[A-Za-z0-9_\-]+\.(py|md|tsv|json|sh)\b', r'(?i)\bevaluator\b|\brecords?\b|\bruns?\b|P-GRD|SCOPE|ZSC|ZSY|\bround\b|\bfree\b'):
            if re.search(pat, new[i]):
                print('  appendix line', i + 1, 'matches', pat, ':', new[i][:80])
