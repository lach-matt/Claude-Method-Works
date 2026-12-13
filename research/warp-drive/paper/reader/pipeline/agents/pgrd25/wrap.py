import re, sys
W = 120
BAD = re.compile(r"^(\+ |- |\* |> |#|=|\||\d+[.)] |Proof\b|\*Proof\b|\*\*Proof\b)")
def wrap_par(p):
    words = p.split(' ')
    assert all(words), 'double space in paragraph: ' + p[:60]
    lines, cur = [], []
    i = 0
    while i < len(words):
        w = words[i]
        cand = (' '.join(cur + [w]))
        if cur and len(cand) > W:
            lines.append(cur); cur = []
            continue
        cur.append(w); i += 1
    if cur: lines.append(cur)
    # repair bad starts by moving the last word of the previous line down
    changed = True
    while changed:
        changed = False
        for k in range(1, len(lines)):
            s = ' '.join(lines[k])
            if BAD.match(s):
                if len(lines[k-1]) < 2: raise SystemExit('cannot repair ' + s[:50])
                lines[k].insert(0, lines[k-1].pop())
                changed = True
                # re-flow the rest greedily
                rest = [w for l in lines[k:] for w in l]
                head = lines[:k]
                lines = head + [l for l in [rest]]
                # re-wrap rest
                out, cur = [], []
                for w in rest:
                    if cur and len(' '.join(cur + [w])) > W:
                        out.append(cur); cur = []
                    cur.append(w)
                if cur: out.append(cur)
                lines = head + out
                break
    return [' '.join(l) for l in lines]
src, dst = sys.argv[1], sys.argv[2]
out = []
problems = []
for ln in open(src, encoding='utf-8').read().rstrip('\n').split('\n'):
    if not ln.strip():
        out.append(''); continue
    if ln.startswith('    ') or ln.startswith('###'):
        m = re.search(r'\s+(\{#eq:[a-z0-9\-]+\})$', ln)
        if m:
            content = ln[:m.start()].rstrip(); lab = m.group(1)
            pad = max(3, 118 - len(content) - len(lab))
            ln = content + ' ' * pad + lab
        if len(ln) > W: problems.append((len(ln), ln[:60]))
        out.append(ln); continue
    out.extend(wrap_par(ln))
open(dst, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
for i, l in enumerate(out, 1):
    if len(l) > W: print('LONG', i, len(l), l[:70])
    if i > 1 and out[i-2].strip() and BAD.match(l) and not l.startswith('*Proof.*'): print('BADSTART', i, l[:70])
print('lines', len(out), 'proofs', sum(1 for l in out if re.match(r'^\s*\*?\*?Proof\b', l)), 'qed', sum(l.count('∎') for l in out))
for p in problems: print('DISPLAY', p)
