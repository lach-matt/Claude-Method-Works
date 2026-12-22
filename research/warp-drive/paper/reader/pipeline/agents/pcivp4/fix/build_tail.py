import re, sys, json
HEAD = 'head/'
W = 121
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9_\-]*)\]\]")
RW = {"thm": "Theorem 83.123", "lem": "Lemma 83.123", "prop": "Proposition 83.123", "cor": "Corollary 83.123",
      "def": "Definition 83.123", "rem": "Remark 83.123", "eq": "(83.123)", "ch": "Chapter 83", "sec": "Section 83.12.4",
      "app": "Appendix A", "part": "Part III"}
def rl(s): return len(REF.sub(lambda m: RW[m.group(1)], s))
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|")
def wrap(text, indent=''):
    words = text.split()
    lines, cur = [], []
    for w in words:
        cand = indent + ' '.join(cur + [w])
        if not cur or (len(cand) <= W and rl(cand) <= W):
            cur.append(w)
        else:
            lines.append(cur); cur = [w]
    if cur: lines.append(cur)
    # avoid bad starts
    for k in range(1, len(lines)):
        while ' '.join(lines[k]).startswith(BAD) and len(lines[k-1]) > 1:
            lines[k].insert(0, lines[k-1].pop())
    out = [indent + ' '.join(l) for l in lines]
    for o in out:
        assert len(o) <= W and rl(o) <= W, o
    return out

def old(fname, first, n):
    L = open(HEAD + fname, encoding='utf-8').read().split('\n')
    idx = [i for i, l in enumerate(L) if l == first]
    assert len(idx) == 1, (fname, first, len(idx))
    i = idx[0]
    return i + 1, L[i:i + n]

items = json.load(open('items.json', encoding='utf-8'))
out = []
for it in items:
    if it.get('text'):
        out.extend(it['text']); continue
    ln, o = old(it['file'], it['first'], it['n'])
    new = wrap(it['new'], it.get('indent', ''))
    head = it['head'].replace('@LINES@', f"line {ln}" if len(o) == 1 else f"lines {ln}–{ln + len(o) - 1}")
    out.extend(wrap(head))
    out.append('')
    out.extend(o)
    out.append('')
    out.append('New:')
    out.append('')
    out.extend(new)
    out.append('')
open('placement.md', 'w', encoding='utf-8').write('\n'.join(out))
print(len(out))
