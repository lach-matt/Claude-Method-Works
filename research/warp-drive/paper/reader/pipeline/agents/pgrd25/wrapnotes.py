"""Reflow list-style notes to <= W chars: an item starts with an indent then '- ' or 'N. ', its continuation lines are
indented further; plain paragraphs (no indent) are reflowed too. Lines starting with '###', '**' headers kept as is
when short. usage: wrapnotes.py IN OUT [W]"""
import re, sys
W = int(sys.argv[3]) if len(sys.argv) > 3 else 120
src = open(sys.argv[1]).read().split('\n')
items = []  # (first_prefix, cont_prefix, text) or ('RAW', line)
IT = re.compile(r'^(\s*)(- |\d+\. )')
cur = None
for l in src:
    if l.strip() == '' or l.startswith('###') or l.startswith('    ') and '\t' in l:
        if cur: items.append(cur); cur = None
        items.append(('RAW', l)); continue
    m = IT.match(l)
    if m:
        if cur: items.append(cur)
        ind = m.group(1); mk = m.group(2)
        cur = [ind + mk, ind + ' ' * len(mk), l[len(ind + mk):].strip()]
    elif cur and (l.startswith(cur[1]) or (cur[1] == '' and not l.startswith(' '))):
        cur[2] += ' ' + l.strip()
    else:
        if cur: items.append(cur)
        ind = re.match(r'^(\s*)', l).group(1)
        cur = [ind, ind, l.strip()]
if cur: items.append(cur)
BAD = re.compile(r'^(\+ |- |\* |> |#|=|\||\d+[.)] )')
out = []
for it in items:
    if it[0] == 'RAW': out.append(it[1]); continue
    p1, p2, t = it; words = t.split(' '); lines = []; cw = []; pre = p1
    for w in words:
        if cw and len(pre + ' '.join(cw + [w])) > W:
            if BAD.match(w + ' ') and len(cw) > 1:
                mv = cw.pop(); lines.append(pre + ' '.join(cw)); cw = [mv, w]
            else:
                lines.append(pre + ' '.join(cw)); cw = [w]
            pre = p2
        else:
            cw.append(w)
    lines.append(pre + ' '.join(cw))
    out.extend(lines)
open(sys.argv[2], 'w').write('\n'.join(out))
for i, l in enumerate(out, 1):
    if len(l) > W and '\t' not in l: print('LONG', i, len(l))
