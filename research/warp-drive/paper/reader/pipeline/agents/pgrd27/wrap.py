"""Wrap the tail's logical lines at 120 characters. Usage: python3 wrap.py SRC OUT
Lines starting with '@@' are kept verbatim (prefix stripped); crosswalk rows (4 spaces, then a tab later) are kept;
a bullet line ('  - ', '1. ', '   - ') continues under its text; other lines continue at their own indent."""
import re, sys, textwrap
src, out = sys.argv[1], sys.argv[2]
W = 120
res = []
for line in open(src).read().split('\n'):
    if line.startswith('@@'):
        res.append(line[2:]); continue
    if line.startswith('    ') and '\t' in line:
        res.append(line); continue
    if not line.strip():
        res.append(''); continue
    m = re.match(r'^(\s*)((?:- )|(?:\d+\. ))?', line)
    ind, bul = m.group(1), m.group(2) or ''
    body = line[len(ind) + len(bul):]
    first = ind + bul
    cont = ind + ' ' * len(bul)
    w = textwrap.TextWrapper(width=W, initial_indent=first, subsequent_indent=cont, break_long_words=False,
                             break_on_hyphens=False)
    res.extend(w.wrap(body))
txt = '\n'.join(res).rstrip('\n') + '\n'
open(out, 'w').write(txt)
bad = [(i + 1, len(l)) for i, l in enumerate(txt.split('\n')) if len(l) > W and '\t' not in l]
print(out, len(txt.split('\n')) - 1, 'lines; over', W, ':', bad)
