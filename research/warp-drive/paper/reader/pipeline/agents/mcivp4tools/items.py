import re, sys
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P = open(R + 'proofs/P-CIVP4.md', encoding='utf-8').read().split('\n')
# Placement section: lines 1079..1240 (1-based)
start = next(i for i, l in enumerate(P) if l == '### Placement')
end = next(i for i, l in enumerate(P) if l == '### Crosswalk rows')
items = {}
cur = None
i = start
while i < end:
    l = P[i]
    m = re.match(r'^\*(\d+)\. ', l)
    if m:
        cur = int(m.group(1)); items[cur] = {'line': i + 1}
    if cur and (l.endswith('Old:') or l.endswith('New:')):
        kind = l[-4:-1]
        # block begins after one blank line, ends at next blank line
        j = i + 1
        assert P[j] == '', (cur, kind, j)
        j += 1
        blk = []
        while P[j] != '':
            blk.append(P[j]); j += 1
        items[cur][kind] = (j - len(blk) + 1, blk)  # 1-based start line in proof
        i = j
        continue
    i += 1
if __name__ == '__main__':
    files = {4: '83-localised-data', 5: '83-localised-data', 6: '90-scope', 7: '03-theorems', 8: '83-localised-data',
             9: '83-localised-data', 10: '83-localised-data', 11: '83-localised-data'}
    for k, v in sorted(items.items()):
        if 'Old' not in v: print(k, 'no Old/New'); continue
        f = files[k]
        C = open(R + 'chapters/' + f + '.md', encoding='utf-8').read().split('\n')
        old = v['Old'][1]
        n = len(old)
        hits = [s + 1 for s in range(len(C) - n + 1) if C[s:s + n] == old]
        print(k, f, 'old proof lines', v['Old'][0], '-', v['Old'][0] + n - 1, 'new proof line', v['New'][0], 'occurrences', len(hits), hits)
