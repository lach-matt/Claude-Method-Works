import json, sys, os, shutil
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
ps = json.load(open(sys.argv[1]))
files = {}
for p in ps:
    f = p['file']
    if f not in files:
        files[f] = open(os.path.join(P, f), encoding='utf-8').read()
    t = files[f]
    assert t.count(p['old']) == 1, p['id']
    files[f] = t.replace(p['old'], p['new'])
for f, t in files.items():
    open(os.path.join(out, f), 'w', encoding='utf-8').write(t)
    print('wrote', f)
