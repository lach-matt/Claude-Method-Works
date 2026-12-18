import sys, os, subprocess, difflib
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
os.chdir(R); sys.path.insert(0, R)
import assemble as a
TOUCHED = ['03-theorems.md', '46-s27-nonlinear.md', '63-own-data.md', '71-explicit-constants.md', '90-scope.md']
cur = a.load()
def asm(chs):
    n, l, p1 = a.number(chs); f, c, o, p2 = a.resolve(n, l); return f, p1 + p2
after, pa = asm(cur)
before_chs = []
for fn, lines in cur:
    if fn in TOUCHED:
        s = subprocess.run(['git', 'show', 'HEAD:research/warp-drive/paper/reader/chapters/' + fn], capture_output=True,
                           text=True, check=True).stdout
        before_chs.append((fn, s.split('\n')))
    else:
        before_chs.append((fn, lines))
before, pb = asm(before_chs)
print('problems', pa, pb)
print('assembled lines', len(after), 'max len', max(len(x) for x in after), 'over 121:', sum(len(x) > 121 for x in after))
BAD = ('+ ', '- ', '* ', '> ', '#', '=', '|')
sm = difflib.SequenceMatcher(None, before, after, autojunk=False)
changed = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        changed += list(range(j1, j2))
print('changed/new assembled lines', len(changed), 'max len', max(len(after[k]) for k in changed))
for k in changed:
    ln = after[k]
    if len(ln) > 121: print('LONG', k + 1, len(ln), ln[:80])
    if ln.startswith(BAD) and k > 0 and after[k - 1].strip() != '':
        print('WRAPSTART', k + 1, repr(ln[:60]))
    if ln.startswith(BAD): print('starts-with-mark (info)', k + 1, repr(ln[:70]), 'prev blank' if after[k-1].strip()=='' else 'prev NONBLANK')
# source lines
for fn in TOUCHED:
    lines = open('chapters/' + fn, encoding='utf-8').read().split('\n')
    m = max(len(x) for x in lines)
    print('source', fn, 'max', m, 'over:', [i + 1 for i, x in enumerate(lines) if len(x) > 121])
# section lines in assembled: locate
k0 = next(i for i, x in enumerate(after) if 'The order of the data and of the approximant' in x and x.startswith('###'))
k1 = next(i for i in range(k0, len(after)) if after[i].startswith('### The first constants of the linear theory'))
print('section assembled at', k0 + 1, '-', k1, 'heading:', after[k0], '| max len', max(len(x) for x in after[k0:k1]))
