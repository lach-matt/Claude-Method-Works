"""SCOPE-K: reflow SCOPE-K.md's paragraphs and list items to 120 characters; tables, headings and blank lines kept.
Asserts that the sequence of words is unchanged."""
import re, sys, textwrap
fn = sys.argv[1] if len(sys.argv) > 1 else 'SCOPE-K.md'
src = open(fn).read()
lines = src.split('\n')
ITEM = re.compile(r'^(\s*)([-*]|\d+\.)\s+')
def keep(l):
    return (not l.strip()) or l.lstrip().startswith('|') or l.startswith('#')
out = []; i = 0
while i < len(lines):
    l = lines[i]
    if keep(l) or (l.startswith('    ') and not ITEM.match(l) and (i == 0 or not lines[i - 1].strip())):
        out.append(l); i += 1; continue
    # one item or paragraph: this line and its continuations
    j = i + 1
    while j < len(lines) and not keep(lines[j]) and not ITEM.match(lines[j]):
        j += 1
    text = ' '.join(x.strip() for x in lines[i:j])
    m = ITEM.match(l)
    if m:
        ind = m.group(1); first = ind + m.group(2) + ' '; rest = ind + ' ' * (len(m.group(2)) + 1)
        body = l[m.end():].strip() + (' ' + ' '.join(x.strip() for x in lines[i + 1:j]) if j > i + 1 else '')
    else:
        ind = re.match(r'^\s*', l).group(0); first = rest = ind; body = text
    w = textwrap.wrap(body, width=120, initial_indent=first, subsequent_indent=rest, break_on_hyphens=False,
                      break_long_words=False)
    out.extend(w); i = j
new = '\n'.join(out)
assert new.split() == src.split(), 'words changed'
open(fn, 'w').write(new)
print('reflowed', fn, len(src.split('\n')), '->', len(out), 'lines')
