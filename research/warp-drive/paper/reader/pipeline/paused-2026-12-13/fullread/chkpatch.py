import json, sys, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
for u in sys.argv[1:]:
    f = u if u.endswith('.json') else os.path.join(u, 'patches.json')
    ps = json.load(open(f))
    bad = 0
    for p in ps:
        t = open(os.path.join(P, p['file']), encoding='utf-8').read()
        n = t.count(p['old'])
        long = [len(l) for l in p['new'].split('\n') if len(l) > 120]
        ok = (n == 1 and not long)
        bad += not ok
        print(f"{p.get('id','?'):12} {p['file']:28} occ={n} long={long} {'OK' if ok else 'BAD'}")
    print(f'{f}: {len(ps)} patches, {bad} bad')
