"""wrapsrc.py SRC DST: wrap one-line paragraphs to <= 120 characters; indented lines (displays) and headings are kept.
No wrapped line may start with '+ ', '- ', '* ', '> ', '#', '=' or '|'. Reports display lines over 121 characters."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
W = 120
BAD = re.compile(r'^(\+ |- |\* |> |#|=|\||:=)')
def bad_start(words, i):
    s = ' '.join(words[i:i + 2])
    return bool(BAD.match(s))
out = []
for ln in open(src).read().split('\n'):
    if not ln.strip() or ln.startswith(' ') or ln.startswith('###'):
        if len(ln) > 121:
            print('LONG display/heading line (%d): %s' % (len(ln), ln[:60]))
        out.append(ln); continue
    words = ln.split(' ')
    lines = []; i = 0
    while i < len(words):
        j = i; cur = words[i]; j = i + 1
        while j < len(words) and len(cur) + 1 + len(words[j]) <= W:
            cur += ' ' + words[j]; j += 1
        # j is the first word of the next line; move back while it may not start a line
        while j < len(words) and bad_start(words, j) and j > i + 1:
            j -= 1
        lines.append(' '.join(words[i:j])); i = j
    out.extend(lines)
txt = '\n'.join(out)
open(dst, 'w').write(txt)
for k, l in enumerate(txt.split('\n'), 1):
    if len(l) > 121: print('LONG', k, len(l))
    if k > 1 and BAD.match(l) and txt.split('\n')[k - 2].strip(): print('BADSTART', k, l[:40])
print('lines', len(txt.split('\n')))
