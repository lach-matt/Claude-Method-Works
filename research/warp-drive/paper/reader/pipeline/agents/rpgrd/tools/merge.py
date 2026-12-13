import sys, re
root = sys.argv[1]  # reader dir in the scratch tree
prf = open(sys.argv[2], encoding='utf-8').read().split('\n')
ch_path = root + '/chapters/87-ten-l5.md'
ch = open(ch_path, encoding='utf-8').read().split('\n')
if ch and ch[-1] == '':
    ch = ch[:-1]; trail = True
else:
    trail = False

end = prf.index('### Placement')
section = prf[0:end]
while section[-1] == '':
    section = section[:-1]
assert section[0].startswith('### The sharpened constants'), section[0]
print('section lines', len(section))

def block(start_marker_line, kind):
    # returns (old, new) lists for item text in the placement part
    i = start_marker_line
    # find 'Old:' then blank then lines until blank
    while not prf[i].endswith('Old:'):
        i += 1
    i += 2
    old = []
    while prf[i] != '':
        old.append(prf[i]); i += 1
    while prf[i] != 'New:':
        i += 1
    i += 2
    new = []
    while i < len(prf) and prf[i] != '':
        new.append(prf[i]); i += 1
    return old, new

def find_item(n):
    for k, l in enumerate(prf):
        if l.startswith('*%d. ' % n):
            return k
    raise SystemExit('no item %d' % n)

def replace(old, new):
    global ch
    m = len(old)
    hits = [k for k in range(len(ch) - m + 1) if ch[k:k+m] == old]
    assert len(hits) == 1, (hits, old[0])
    k = hits[0]
    ch = ch[:k] + new + ch[k+m:]
    return k

o2, n2 = block(find_item(2), 2)
o3, n3 = block(find_item(3), 3)
# item 1: insert after last line of rem:tl5-hf4-level
last = [k for k, l in enumerate(ch) if l == 'at 10 l5.']
print('at 10 l5. lines', [x+1 for x in last])
k3 = replace(o3, n3)
k2 = replace(o2, n2)
print('item2 at', k2+1, 'item3 at', k3+1)
last = [k for k, l in enumerate(ch) if l == 'at 10 l5.']
assert last[-1] == len(ch) - 1, (last, len(ch))
ch = ch + [''] + section
open(ch_path, 'w', encoding='utf-8').write('\n'.join(ch) + ('\n' if trail else ''))
print('new length', len(ch))
