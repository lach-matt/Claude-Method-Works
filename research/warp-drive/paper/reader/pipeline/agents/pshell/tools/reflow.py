import re, sys
path, stop = sys.argv[1], sys.argv[2]
REP = {'thm': 'Proposition 83.123', 'lem': 'Proposition 83.123', 'prop': 'Proposition 83.123', 'cor': 'Proposition 83.123',
       'def': 'Proposition 83.123', 'rem': 'Proposition 83.123', 'eq': '(83.123)', 'sec': 'Section 83.123',
       'ch': 'Chapter 83', 'app': 'Appendix A', 'part': 'Part III'}
def resolved(s):
    s = re.sub(r'\[\[(thm|lem|prop|cor|def|rem|eq|sec|ch|app|part):[a-z0-9\-]+\]\]', lambda m: REP[m.group(1)], s)
    s = re.sub(r'\*\*(Theorem|Lemma|Proposition|Corollary|Definition|Remark) \{#[a-z]+:[a-z0-9\-]+\}\*\*',
               lambda m: '**' + m.group(1) + ' 83.123**', s)
    return s
def width(s): return max(len(s), len(resolved(s)))
def bad_start(w): return w in ('+', '-', '*', '>') or w.startswith('=') or w.startswith('#') or w.startswith('|')
def reflow(par, W=121):
    words = par.split()
    lines, cur = [], []
    for w in words:
        if cur and width(' '.join(cur + [w])) > W:
            # break before w; if w is a bad start, move words back
            nxt = [w]
            while bad_start(nxt[0]) and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(cur); cur = nxt
        else:
            cur.append(w)
    if cur: lines.append(cur)
    return [' '.join(l) for l in lines]
text = open(path, encoding='utf-8').read()
i = text.index(stop) if stop in text else len(text)
head, tail = text[:i], text[i:]
out, buf = [], []
def flush():
    if buf:
        out.extend(reflow(' '.join(buf)))
        buf.clear()
for ln in head.split('\n'):
    if not ln.strip():
        flush(); out.append(ln)
    elif ln.startswith('    ') or ln.startswith('#'):
        flush(); out.append(ln)
    else:
        buf.append(ln)
flush()
new = '\n'.join(out)
if not new.endswith('\n') and head.endswith('\n'): new += '\n'
open(path, 'w', encoding='utf-8').write(new + tail)
