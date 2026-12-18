import re, sys
fn = sys.argv[1]
t = open(fn, encoding='utf-8').read().split('\n')
W = {'thm': 'Theorem 48.123', 'lem': 'Lemma 48.123', 'prop': 'Proposition 48.123', 'cor': 'Corollary 48.123',
     'def': 'Definition 48.123', 'rem': 'Remark 48.123', 'eq': '(48.123)', 'sec': 'Section 48.12', 'ch': 'Chapter 48',
     'app': 'Appendix A', 'part': 'Part III'}
bad = 0
for i, l in enumerate(t, 1):
    r = re.sub(r'\[\[(\w+):[a-z0-9\-]+\]\]', lambda m: W[m.group(1)], l)
    r = re.sub(r'\s*\{#eq:[a-z0-9\-]+\}\s*$', '  (48.123)', r)
    r = re.sub(r'\{#(\w+):[a-z0-9\-]+\}', lambda m: W.get(m.group(1), 'X').split(' ')[-1], r)
    if len(l) > 121 or len(r) > 121:
        print('LONG', i, len(l), len(r)); bad += 1
    prev = t[i - 2] if i > 1 else ''
    if prev.strip() and re.match(r'^(\+ |- |\* |> |#|=|\|)', l) and not re.match(r'^#{1,6} \S', l) \
            and not re.match(r'^#{1,6} \S', prev):
        print('WRAP', i, l[:70]); bad += 1
    if '\\' in l:
        print('BACKSLASH', i); bad += 1
for m in re.finditer(r'\{#([a-z]+):([^}]*)\}', '\n'.join(t)):
    if m.group(2) != m.group(2).lower():
        print('UPPER LABEL', m.group(0)); bad += 1
print('issues:', bad)
