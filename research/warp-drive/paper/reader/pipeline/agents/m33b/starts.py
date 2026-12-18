import sys, os, re, collections
d = sys.argv[1]; sys.path.insert(0, d); os.chdir(d)
import assemble as a
ch = a.load()
n, l, p1 = a.number(ch); f, c, o, p2 = a.resolve(n, l)
# locate chapters 33 and 34 in the assembled output by numbered chapter structure: the assembled list f is the concatenation of
# each chapter's lines in order (number() keeps line counts); compute offsets
off = 0; spans = {}
for fname, lines in ch:
    spans[fname] = (off, off + len(lines)); off += len(lines)
assert off == len(f), (off, len(f))
RX = re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def hits(lines):
    out = []
    for i, x in enumerate(lines):
        if i and lines[i - 1].strip() and RX.match(x): out.append(x)
    return out
res = {}
for fn in ('33-s14-constraint-damping.md', '34-s15-linearised.md'):
    s, e = spans[fn]
    src = dict(ch)[fn]; asm = f[s:e]
    res[fn] = (hits(src), hits(asm), max(len(x) for x in asm), max(len(x) for x in src))
    print(fn, 'src hits', len(res[fn][0]), 'asm hits', len(res[fn][1]), 'max asm', res[fn][2], 'max src', res[fn][3])
import pickle; pickle.dump(res, open(sys.argv[2], 'wb'))
