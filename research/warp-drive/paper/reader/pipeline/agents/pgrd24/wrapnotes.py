"""wrapnotes.py SRC DST: wrap the notes parts (one line per paragraph or bullet) to <= 120 characters. Bullets '- ' and
'1. ' (any indent) continue at the indent of their text; other lines with a leading space and headings are kept."""
import re, sys
W = 120
BAD = re.compile(r'^(\+ |- |\* |> |#|=|\||:=)')
BUL = re.compile(r'^(\s*)(- |\d+\. )')
out = []
for ln in open(sys.argv[1]).read().split('\n'):
    m = BUL.match(ln)
    if not ln.strip() or ln.startswith('###') or (ln.startswith(' ') and not m):
        out.append(ln); continue
    ind = len(m.group(0)) if m else 0
    first = ln[:ind]; words = ln[ind:].split(' ')
    i = 0; lines = []
    while i < len(words):
        pre = first if not lines else ' ' * ind
        cur = pre + words[i]; j = i + 1
        while j < len(words) and len(cur) + 1 + len(words[j]) <= W:
            cur += ' ' + words[j]; j += 1
        while j < len(words) and BAD.match(' '.join(words[j:j + 2])) and j > i + 1:
            j -= 1
        lines.append(pre + ' '.join(words[i:j])); i = j
    out.extend(lines)
t = '\n'.join(out)
open(sys.argv[2], 'w').write(t)
for k, l in enumerate(t.split('\n'), 1):
    if len(l) > 121: print('LONG', k, len(l), l[:50])
