import subprocess, difflib, re
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
rv = open(R+'notes/reviews/R-V87.md', encoding='utf-8').read()
i = rv.index('**N1 and N2 together')
seg = rv[i:].split('\n')
blk = []
started = False
for ln in seg[1:]:
    if ln.startswith('    '):
        started = True; blk.append(ln[4:])
    elif started and ln.strip()=='' :
        break
print('combined block lines:', [len(l) for l in blk])
for l in blk: print(repr(l))
cur = open(R+'chapters/87-ten-l5.md', encoding='utf-8').read().split('\n')
app = cur[1083:1086]  # lines 1084..1086 1-based? find
# locate
idx = [k for k,l in enumerate(cur) if l.startswith('[3.715, 3.728] × 10⁻⁵. In particular')][0]
app = cur[idx:idx+3]
print('applied at lines', idx+1, idx+3, [len(l) for l in app])
print('byte-equal lines:', app == blk)
par = subprocess.run(['git','show','507590f1^:research/warp-drive/paper/reader/chapters/87-ten-l5.md'],capture_output=True,text=True,cwd=R).stdout.split('\n')
new = subprocess.run(['git','show','507590f1:research/warp-drive/paper/reader/chapters/87-ten-l5.md'],capture_output=True,text=True,cwd=R).stdout.split('\n')
print('HEAD file == 507590f1 file:', new == cur)
print('lines parent/new', len(par), len(new))
wp = ' '.join(par).split(); wn = ' '.join(new).split()
print('words parent/new', len(wp), len(wn))
sm = difflib.SequenceMatcher(None, wp, wn, autojunk=False)
for op in sm.get_opcodes():
    if op[0] != 'equal':
        print(op[0], wp[op[1]:op[2]], '->', wn[op[3]:op[4]])
# line diff
for d in difflib.unified_diff(par, new, lineterm='', n=0):
    print(d)
# combined block vs reviewer's text from old with both nits words
old3 = par[idx:idx+3]
wo = ' '.join(old3).split(); wb = ' '.join(blk).split()
sm2 = difflib.SequenceMatcher(None, wo, wb, autojunk=False)
print('--- old sentence vs combined block:')
for op in sm2.get_opcodes():
    if op[0] != 'equal':
        print(op[0], wo[op[1]:op[2]], '->', wb[op[3]:op[4]])
