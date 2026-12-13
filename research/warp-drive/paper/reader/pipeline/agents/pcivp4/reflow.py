import re, sys
p = sys.argv[1]
W = 121
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9_\-]*)\]\]")
RW = {"thm": "Theorem 83.123", "lem": "Lemma 83.123", "prop": "Proposition 83.123", "cor": "Corollary 83.123",
      "def": "Definition 83.123", "rem": "Remark 83.123", "eq": "(83.123)", "ch": "Chapter 83", "sec": "Section 83.12.4",
      "app": "Appendix A", "part": "Part III"}
def rl(s): return len(REF.sub(lambda m: RW[m.group(1)], s))
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|")
def bad(s): return s.startswith(BAD)
def wrap(words):
    lines, cur = [], []
    i = 0
    while i < len(words):
        w = words[i]
        cand = ' '.join(cur + [w])
        if not cur or (len(cand) <= W and rl(cand) <= W):
            cur.append(w); i += 1
        else:
            lines.append(cur); cur = []
    if cur: lines.append(cur)
    # fix bad starts by moving last word of previous line down
    changed = True
    while changed:
        changed = False
        for k in range(1, len(lines)):
            if bad(' '.join(lines[k])):
                if len(lines[k-1]) > 1:
                    lines[k].insert(0, lines[k-1].pop()); changed = True
                    # rewrap the tail
                    tail = [w for l in lines[k:] for w in l]
                    lines = lines[:k] + wrap_plain(tail)
                    break
    return [' '.join(l) for l in lines]
def wrap_plain(words):
    lines, cur = [], []
    for w in words:
        cand = ' '.join(cur + [w])
        if not cur or (len(cand) <= W and rl(cand) <= W): cur.append(w)
        else: lines.append(cur); cur = [w]
    if cur: lines.append(cur)
    return lines
src = open(p, encoding='utf-8').read().split('\n')
start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
end = int(sys.argv[3]) if len(sys.argv) > 3 else len(src)
out = src[:start-1]
i = start - 1
while i < end:
    ln = src[i]
    if not ln.strip() or ln.startswith('    ') or ln.startswith('#') or ln.startswith('|') or ln.startswith('- '):
        out.append(ln); i += 1; continue
    j = i
    para = []
    while j < end and src[j].strip() and not src[j].startswith('    ') and not src[j].startswith('#'):
        para.append(src[j]); j += 1
    words = ' '.join(para).split()
    out.extend(wrap(words))
    i = j
out.extend(src[end:])
open(p, 'w', encoding='utf-8').write('\n'.join(out))
