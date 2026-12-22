import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
def parse(path):
    txt = open(path, encoding='utf-8').read().split('\n')
    items = []; i = 0; cur = None
    while i < len(txt):
        m = re.match(r'### (\S+)\. .*?([0-9a-z\-]+\.md) lines (\d+)–(\d+)', txt[i])
        if m: cur = (m.group(1), m.group(2))
        if txt[i] == '```old':
            j = txt.index('```', i+1); old = txt[i+1:j]; i = j
            k = txt.index('```new', i); l = txt.index('```', k+1); new = txt[k+1:l]; i = l
            items.append((cur, old, new))
        i += 1
    return items
mine = parse('P-UB1.md'); ub2 = parse(R + 'proofs/P-UB2.md')
ub2main = [x for x in ub2 if not x[0][0].startswith('F')]
print(len(mine), len(ub2), len(ub2main))
for fname in ('71-explicit-constants.md', '96-tables.md'):
    L = open(R + 'chapters/' + fname, encoding='utf-8').read().split('\n')
    def find(blk):
        n=len(blk); return [i for i in range(len(L)-n+1) if L[i:i+n]==blk]
    spans = []
    for who, its in (('UB1', mine), ('UB2', ub2main)):
        for (tid, f), old, new in its:
            if f != fname: continue
            pos = find(old); assert len(pos) == 1, (who, tid, len(pos))
            spans.append((pos[0], pos[0]+len(old)-1, who, tid))
    spans.sort()
    for a, b in zip(spans, spans[1:]):
        if a[1] >= b[0]: print('OVERLAP', a, b)
    print(fname, 'blocks', len(spans), 'no overlap check done')
