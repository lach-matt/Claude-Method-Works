import json, sys, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
for u in sys.argv[1:]:
    f = u if u.endswith('.json') else os.path.join(u, 'patches.json')
    ps = json.load(open(f))
    bad = 0
    for p in ps:
        t = open(os.path.join(P, p['file'].split('chapters/')[-1]), encoding='utf-8').read()
        n = t.count(p['old'])
        long = []
        if n == 1:
            # measure the whole resulting lines that the replacement touches, not only the new string
            i = t.index(p['old']); a = t.rfind('\n', 0, i) + 1
            j = i + len(p['old']); b = t.find('\n', j); b = len(t) if b < 0 else b
            seg = t[a:i] + p['new'] + t[j:b]
            old_lines = set(t[a:b].split('\n'))
            long = [len(l) for l in seg.split('\n') if len(l) > 120 and l not in old_lines]
        ok = (n == 1 and not long)
        bad += not ok
        print(f"{p.get('id','?'):12} {p['file'].split('chapters/')[-1]:28} occ={n} long={long} {'OK' if ok else 'BAD'}")
    print(f'{f}: {len(ps)} patches, {bad} bad')
