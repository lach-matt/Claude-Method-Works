import re
BAD = re.compile(r'^(\+ |- |\* |> |#|=|\|)')
OPS = {'=', '≤', '≥', '<', '>', '∈', '⊂', ':=', '↦', '×', '+', '−', '∩', '∪', '≠', '⊃', '→', '≡'}
OPEN, CLOSE = '([{', ')]}'
def _glue(par):
    toks = par.split(' ')
    # character offsets of each gap
    pos = []; off = 0
    for t in toks[:-1]:
        off += len(t); pos.append(off); off += 1
    # bracket spans
    stack = []; spans = []
    for i, ch in enumerate(par):
        if ch in OPEN: stack.append(i)
        elif ch in CLOSE and stack:
            a = stack.pop(); spans.append((a, i))
    glue = []
    for k, p in enumerate(pos):
        inner = [b - a for (a, b) in spans if a < p < b]
        g = bool(inner) and min(inner) <= 50
        if toks[k] in OPS or toks[k+1] in OPS: g = True
        if toks[k+1].startswith('[[') or toks[k].endswith(']]'): pass
        glue.append(g)
    atoms = [toks[0]]
    for k in range(len(glue)):
        if glue[k]: atoms[-1] += ' ' + toks[k+1]
        else: atoms.append(toks[k+1])
    return atoms
def _fill(A, width):
    lines = []; cur = []; L = 0; starts = []
    for k, w in enumerate(A):
        if not cur: cur = [w]; L = len(w); starts.append(k)
        elif L + 1 + len(w) <= width: cur.append(w); L += 1 + len(w)
        else: lines.append(' '.join(cur)); cur = [w]; L = len(w); starts.append(k)
    lines.append(' '.join(cur))
    return lines, starts
def wrap(par, width=120):
    atoms = _glue(par)
    A = []
    for a in atoms:
        if len(a) > width * 0.6: A.extend(a.split(' '))
        else: A.append(a)
    for _ in range(50):
        lines, starts = _fill(A, width)
        bad = [i for i in range(1, len(lines)) if BAD.match(lines[i])]
        if not bad: break
        k = starts[bad[0]]
        A = A[:k-1] + [A[k-1] + '\u00a0' + A[k]] + A[k+1:]
    else:
        raise SystemExit('cannot repair')
    return '\n'.join(lines).replace('\u00a0', ' ')
