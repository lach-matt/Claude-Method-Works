"""Applies RR12/patches.final.json, then R-W-RR12/patches.final.json, to the scratch copy given as argv[1]; checks at
each turn that the old string occurs exactly once, that no line the replacement creates exceeds 120 characters, that
no created wrapped line starts with "|", and that no created line names a file or program (".py", ".md", "tools/").
Negative control: a patch whose old string is absent, and one whose new line is too long, must both be refused."""
import json, os, sys

root = sys.argv[1]
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
BADWORDS = ('.py', '.md', '.tsv', '.json', 'tools/', 'python')


def verdict(t, p):
    n = t.count(p['old'])
    if n != 1:
        return 'occ=%d' % n, None
    i = t.index(p['old']); a = t.rfind('\n', 0, i) + 1
    j = i + len(p['old']); b = t.find('\n', j); b = len(t) if b < 0 else b
    seg = t[a:i] + p['new'] + t[j:b]
    old_lines = set(t[a:b].split('\n'))
    made = [l for l in seg.split('\n') if l not in old_lines]
    long = [len(l) for l in made if len(l) > 120]
    pipe = [l for l in made[1:] if l.startswith('|')]
    names = [l for l in made if any(w in l for w in BADWORDS)]
    if long or pipe or names:
        return 'long=%s pipe=%d names=%d' % (long, len(pipe), len(names)), None
    return 'OK', t.replace(p['old'], p['new'])


# negative controls on a toy text
toy = 'alpha beta\ngamma\n'
assert verdict(toy, {'old': 'delta', 'new': 'x'})[0].startswith('occ=0')
assert verdict(toy, {'old': 'gamma', 'new': 'g' * 121})[0].startswith('long=')
assert verdict(toy, {'old': 'gamma', 'new': 'see tools/x.py'})[0].startswith('long=[] pipe=0 names=1')
print('negative controls: refused as expected')

bad = 0
for f in [os.path.join(S, 'RR12/patches.final.json'), os.path.join(S, 'R-W-RR12/patches.final.json')]:
    for p in json.load(open(f, encoding='utf-8')):
        fn = os.path.join(root, 'chapters', p['file'])
        t = open(fn, encoding='utf-8').read()
        v, t2 = verdict(t, p)
        print('%-12s %-28s %s' % (p['id'], p['file'], v))
        if t2 is None:
            bad += 1
            continue
        open(fn, 'w', encoding='utf-8').write(t2)
print('bad', bad)
