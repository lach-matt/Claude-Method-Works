import sys, re
P, root = sys.argv[1], sys.argv[2]
L = open(P, encoding='utf-8').read().split('\n')
R = lambda a, b: L[a-1:b]
items = [
 ('1','81',(443,476),(7,430)), ('2','81',(483,488),(492,495)), ('3','81',(499,502),(506,510)),
 ('4','81',(514,545),(549,554)), ('5a','81',(558,559),(563,564)), ('5b','81',(568,569),(573,574)),
 ('6','81',(578,590),(594,607)), ('7','83',(611,612),(616,617)), ('8a','81',(624,624),(628,628)),
 ('8b','81',(632,633),(637,643)), ('9','81',(647,648),(652,654)), ('10','81',(659,660),(664,666)),
 ('11','81',(670,672),(676,679)), ('12','81',(683,683),(687,688)), ('13a','83',(695,698),(702,708)),
 ('13b','83',(712,713),(717,718)), ('14','83',(722,723),(727,728)),
]
files = {'81': root+'/chapters/81-class-system.md', '83': root+'/chapters/83-localised-data.md'}
orig = {k: open(v, encoding='utf-8').read().split('\n') for k, v in files.items()}
text = {k: list(v) for k, v in orig.items()}
def hits(t, old): return [i for i in range(len(t)-len(old)+1) if t[i:i+len(old)] == old]
for name, ch, o, nw in items:
    old, new = R(*o), R(*nw)
    assert old[0].strip() and old[-1].strip() and new[0].strip() and new[-1].strip(), name
    h0 = hits(orig[ch], old); h = hits(text[ch], old)
    print(name, ch, 'HEAD hits', [x+1 for x in h0], 'now', len(h), 'old', len(old), 'new', len(new))
    if len(h) == 1:
        i = h[0]; text[ch] = text[ch][:i] + new + text[ch][i+len(old):]
    for x in new:
        if len(x) > 121: print('  LONG', len(x))
        if re.match(r'^(\+ |- |\* |> |#|=|\|)', x): print('  BADSTART', x[:40])
for k, v in files.items(): open(v, 'w', encoding='utf-8').write('\n'.join(text[k]))
