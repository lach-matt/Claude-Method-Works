import re, sys
p = sys.argv[1]
L = open(p, encoding='utf-8').read().split('\n')
end = [i for i, l in enumerate(L) if l.startswith('### Placement')][0]
bad = re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def wrap(words, W=121):
    lines, cur = [], []
    for w in words:
        if cur and len(' '.join(cur + [w])) > W:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur: lines.append(cur)
    # fix bad starts by moving the last word of the previous line down
    changed = True
    while changed:
        changed = False
        for k in range(1, len(lines)):
            if bad.match(' '.join(lines[k])) and len(lines[k-1]) > 1:
                lines[k].insert(0, lines[k-1].pop()); changed = True
                if len(' '.join(lines[k])) > W:
                    # push overflow to next line
                    if k + 1 < len(lines): lines[k+1].insert(0, lines[k].pop())
                    else: lines.append([lines[k].pop()])
    return [' '.join(x) for x in lines]
out, i = [], 0
while i < len(L):
    if i < end and L[i] and not L[i].startswith('    ') and not L[i].startswith('#'):
        j = i
        while j < len(L) and L[j] and not L[j].startswith('    '):
            j += 1
        para = L[i:j]
        if any(len(x) > 121 or (k > 0 and bad.match(x)) for k, x in enumerate(para)):
            words = ' '.join(para).split(' ')
            new = wrap(words)
            print('reflowed', i + 1, '-', j, file=sys.stderr)
            out += new
        else:
            out += para
        i = j
    else:
        out.append(L[i]); i += 1
open(p, 'w', encoding='utf-8').write('\n'.join(out))
