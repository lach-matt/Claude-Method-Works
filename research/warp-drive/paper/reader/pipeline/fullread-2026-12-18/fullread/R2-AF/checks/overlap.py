"""List every patch (json, under fullread/ and pubaudit/) that touches the N-S04 sites, by the line span of its old
string in the current chapter file."""
import json, os, sys, glob
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
S = '/tmp/claude-0/s/973586964190/scratchpad/'
sites = {
 '23-s04-compactified.md': [(2060, 2400)],
 '24-s05-dynamics.md': [(826, 840), (1145, 1170), (1190, 1300)],
 '25-s06-regularity.md': [(1035, 1120), (1630, 1650)],
 '26-s07-energy.md': [(660, 735), (1250, 1295), (1435, 1450)],
 '28-s09-forward.md': [(380, 430), (530, 560), (600, 625)],
 '71-explicit-constants.md': [(1100, 1150), (1215, 1240)],
}
texts = {f: open(P + f, encoding='utf-8').read() for f in sites}
files = sorted(set(glob.glob(S + 'fullread/**/*.json', recursive=True) + glob.glob(S + 'pubaudit/**/*.json', recursive=True)))
for fn in files:
    try:
        d = json.load(open(fn, encoding='utf-8'))
    except Exception:
        continue
    if isinstance(d, dict):
        d = d.get('patches', [d])
    if not isinstance(d, list):
        continue
    for p in d:
        if not isinstance(p, dict) or p.get('file') not in sites:
            continue
        t = texts[p['file']]
        old = p.get('old', '')
        n = t.count(old) if old else 0
        if n == 0:
            continue
        i = t.find(old)
        l0 = t.count('\n', 0, i) + 1
        l1 = l0 + old.count('\n')
        for a, b in sites[p['file']]:
            if l1 >= a and l0 <= b:
                print(f"{fn[len(S):]}\t{p.get('id')}\t{p['file']}\t{l0}-{l1}\tcount={n}")
