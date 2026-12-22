import re, sys, hashlib
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
pf = open(R + 'proofs/P-HF.md', encoding='utf-8').read()
assert hashlib.md5(pf.encode()).hexdigest() == '593f7309cee01b12fa3b25568132e24c'
P = pf.split('\n')
if P[-1] == '':
    P = P[:-1]
ip = P.index('### Placement')
ic = P.index('### Crosswalk rows')
section = P[:ip]
while section and section[-1].strip() == '':
    section.pop()
# parse items
items = {}
cur = None
mode = None
for i in range(ip + 1, ic):
    line = P[i]
    m = re.match(r'^\*(\d+)\. ', line)
    if m:
        cur = int(m.group(1)); items[cur] = {'head': line, 'head_line': i + 1, 'old': [], 'new': []}; mode = 'head'
        if line.rstrip().endswith('Old:'):
            mode = 'old'
        continue
    if cur is None:
        continue
    if line == 'New:':
        mode = 'new'; continue
    if mode == 'head':
        items[cur]['head'] += '\n' + line
        if line.rstrip().endswith('Old:'):
            mode = 'old'
        continue
    items[cur][mode].append(line)
def strip(b):
    b = list(b)
    while b and b[0].strip() == '': b.pop(0)
    while b and b[-1].strip() == '': b.pop()
    return b
for k in items:
    items[k]['old'] = strip(items[k]['old']); items[k]['new'] = strip(items[k]['new'])
assert sorted(items) == list(range(1, 9)), sorted(items)
ch = open(R + 'chapters/87-ten-l5.md', encoding='utf-8').read()
C = ch.split('\n')
assert C[-1] == ''
C = C[:-1]
assert len(C) == 3145, len(C)
expected = {2: (3051, 3053), 3: (3055, 3071), 4: (3073, 3084), 5: (3086, 3112), 6: (3114, 3117), 7: (3119, 3129), 8: (3143, 3145)}
repl = []
for k in range(2, 9):
    old = items[k]['old']; new = items[k]['new']
    n = len(old)
    hits = [j for j in range(len(C) - n + 1) if C[j:j + n] == old]
    print('item', k, 'old lines', n, 'hits (1-based start)', [h + 1 for h in hits], 'expected', expected[k], 'new lines', len(new))
    if len(hits) != 1:
        sys.exit('STOP: item %d old text occurs %d times' % (k, len(hits)))
    s = hits[0] + 1; e = hits[0] + n
    assert (s, e) == expected[k], (k, s, e)
    repl.append((hits[0], hits[0] + n, new))
# apply from bottom
repl.sort()
for a, b, new in reversed(repl):
    C[a:b] = new
# item 1: append the section with one blank line before
C = C + [''] + section
out = '\n'.join(C) + '\n'
open(sys.argv[1], 'w', encoding='utf-8').write(out)
print('section lines', len(section), 'out lines', len(C))
