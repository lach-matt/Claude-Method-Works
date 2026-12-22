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
SOFT = {':=', '=', '<', '≤', '>', '≥', '⊂', '∈', '×', '⊗', '−', '+', '∩', '∪', '↦', '·', '→', '∘', '|'}
def bad_start(w): return w in ('+', '-', '*', '>') or w.startswith('=') or w.startswith('#') or w.startswith('|')
def nice(last, first):
    return first not in SOFT and not bad_start(first) and last not in SOFT and not last.endswith('(')
def reflow(par, W=121):
    words = par.split()
    lines, cur = [], []
    for w in words:
        if cur and width(' '.join(cur + [w])) > W:
            cand = cur + [w]
            chosen = None
            for back in range(1, 6):   # break before index len(cand)-back
                k = len(cand) - back
                if k <= 1: break
                if nice(cand[k-1], cand[k]):
                    chosen = k; break
            if chosen is None:
                k = len(cand) - 1
                while k > 1 and bad_start(cand[k]): k -= 1
                chosen = k
            lines.append(cand[:chosen]); cur = cand[chosen:]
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
        out.extend(reflow(' '.join(buf))); buf.clear()
for ln in head.split('\n'):
    if not ln.strip() or ln.startswith('    ') or ln.startswith('#'):
        flush(); out.append(ln)
    else:
        buf.append(ln)
flush()
open(path, 'w', encoding='utf-8').write('\n'.join(out) + tail)
