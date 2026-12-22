"""Applies RR12/patches.final.json, then C-W12/patches.final.json, to the scratch copy given as argv[1].
Checks for each patch: the old string occurs exactly once; no created line exceeds 120 characters; no created
wrapped line starts with |, =, -, +, *, >, the minus sign or 'N.'; no created line names a file or program.
Negative controls: an absent old string, an over-long line, a wrapped line starting with '=' and a file name
must each be refused."""
import json, os, re, sys
root = sys.argv[1]
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
BADWORDS = ('.py', '.md', '.tsv', '.json', 'tools/', 'python')
BAD_START = re.compile(r'^(\||=|-|\+|\*|>|−|\d+\.)')

def verdict(t, p):
    n = t.count(p['old'])
    if n != 1:
        return 'occ=%d' % n, None
    i = t.index(p['old']); a = t.rfind('\n', 0, i) + 1
    j = i + len(p['old']); b = t.find('\n', j); b = len(t) if b < 0 else b
    seg = t[a:i] + p['new'] + t[j:b]
    old_lines = set(t[a:b].split('\n'))
    lines = seg.split('\n')
    made = [(k, l) for k, l in enumerate(lines) if l not in old_lines]
    long = [len(l) for _, l in made if len(l) > 120]
    starts = [l[:12] for k, l in made if k > 0 and lines[k - 1].strip() and BAD_START.match(l)]
    names = [l for _, l in made if any(w in l for w in BADWORDS)]
    if long or starts or names:
        return 'long=%s starts=%s names=%d' % (long, starts, len(names)), None
    return 'OK', t.replace(p['old'], p['new'])

toy = 'alpha beta\ngamma\n'
assert verdict(toy, {'old': 'delta', 'new': 'x'})[0].startswith('occ=0')
assert verdict(toy, {'old': 'gamma', 'new': 'g' * 121})[0].startswith('long=[121]')
assert "starts=['= x']" in verdict(toy, {'old': 'gamma', 'new': 'g\n= x'})[0]
assert verdict(toy, {'old': 'gamma', 'new': 'g\n\n*Para.* x'})[0] == 'OK'  # a paragraph start is not wrapped
assert verdict(toy, {'old': 'gamma', 'new': 'see tools/x.py'})[0].endswith('names=1')
print('negative controls: refused as expected')

bad = 0
for f in [os.path.join(S, 'RR12/patches.final.json'), os.path.join(S, 'C-W12/patches.final.json')]:
    for p in json.load(open(f, encoding='utf-8')):
        fn = os.path.join(root, 'chapters', p['file'])
        t = open(fn, encoding='utf-8').read()
        v, t2 = verdict(t, p)
        print(f"{os.path.basename(os.path.dirname(f)):9} {p['id']:11} {p['file']:28} {v}")
        if t2 is None:
            bad += 1
            continue
        open(fn, 'w', encoding='utf-8').write(t2)
print('bad', bad)
