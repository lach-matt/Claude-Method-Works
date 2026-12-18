"""RR15: verify each patch's old string occurs exactly once in the chapter and new lines stay within 120 chars."""
import json, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
patches = json.load(open(sys.argv[1]))
good = True
for p in patches:
    txt = open(P + p['file'], encoding='utf-8').read()
    n = txt.count(p['old'])
    new_txt = txt.replace(p['old'], p['new'])
    # lengths of every line touched by the replacement
    start = new_txt.find(p['new'])
    a = new_txt.rfind('\n', 0, start) + 1
    e = new_txt.find('\n', start + len(p['new']))
    lines = new_txt[a:e].split('\n')
    lens = [len(L) for L in lines]
    ok = n == 1 and max(lens) <= 120
    good &= ok
    print(p['id'], 'occurrences', n, 'touched line lengths', lens, 'OK' if ok else 'FAIL')
print('ALL', 'OK' if good else 'FAIL')
