"""Reflow one paragraph of the source (found by its first characters) so that every line is at most 121 characters,
before and after a worst-case resolution of the labels."""
import re, sys
W = {'thm': 'Theorem 48.123', 'lem': 'Lemma 48.123', 'prop': 'Proposition 48.123', 'cor': 'Corollary 48.123',
     'def': 'Definition 48.123', 'rem': 'Remark 48.123', 'eq': '(48.123)', 'sec': 'Section 48.12', 'ch': 'Chapter 48'}
res = lambda l: re.sub(r'\[\[(\w+):[a-z0-9\-]+\]\]', lambda m: W[m.group(1)], l)
BAD = re.compile(r'^(\+ |- |\* |> |#|=|\|)')
p = 'P-T78.src.md'
lines = open(p, encoding='utf-8').read().split('\n')
start = sys.argv[1]
i = next(k for k, l in enumerate(lines) if l.startswith(start))
j = i
while j < len(lines) and lines[j].strip():
    j += 1
words = ' '.join(lines[i:j]).split(' ')
out, cur = [], ''
for w in words:
    cand = (cur + ' ' + w) if cur else w
    if cur and (len(cand) > 121 or len(res(cand)) > 121):
        out.append(cur); cur = w
    else:
        cur = cand
out.append(cur)
for k in range(1, len(out)):
    if BAD.match(out[k]):
        # move the last word of the previous line down
        a, b = out[k - 1].rsplit(' ', 1)
        out[k - 1], out[k] = a, b + ' ' + out[k]
lines[i:j] = out
open(p, 'w', encoding='utf-8').write('\n'.join(lines))
print('reflowed lines', i + 1, '-', j, '->', len(out))
