"""Apply X-OPEN/patches.json, in list order, to a copy of X-OPEN/base and check the result.

Tree: X-OPEN/tree/ with assemble.py, lint.py, STYLE.md and OUTLINE.md copied from the paper directory beside
chapters/ (the patched copy of base). Runs assemble.py --check and lint.py --chapters there, then checks that
  - every patch's old occurs exactly once at its turn;
  - every new or changed line is at most 120 characters and no wrapped line begins with |, =, -, +, *, > or N.;
  - every S_A left in Chapters 51-53 is a line of base classified as the function, read in context below;
  - every line changed in 81, 82, 83 is a set site (or a line rewrapped beside one) and nothing else moved;
  - Chapter 53 lines 3300-4060 are unchanged.
Writes only under X-OPEN. Exit status 0 when everything holds.
"""
import difflib, json, os, re, shutil, subprocess, sys

X = '/tmp/claude-0/s/973586964190/scratchpad/fullread/X-OPEN'
PAPER = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
BASE, TREE = os.path.join(X, 'base'), os.path.join(X, 'tree')
fail = []

if os.path.exists(TREE):
    shutil.rmtree(TREE)
os.makedirs(TREE)
shutil.copytree(BASE, os.path.join(TREE, 'chapters'))
for f in ('assemble.py', 'lint.py', 'STYLE.md', 'OUTLINE.md'):
    shutil.copy(os.path.join(PAPER, f), os.path.join(TREE, f))

patches = json.load(open(os.path.join(X, 'patches.json'), encoding='utf-8'))
for p in patches:
    path = os.path.join(TREE, 'chapters', os.path.basename(p['file']))
    t = open(path, encoding='utf-8').read()
    n = t.count(p['old'])
    if n != 1:
        fail.append('%s: old occurs %d times' % (p['id'], n)); continue
    open(path, 'w', encoding='utf-8').write(t.replace(p['old'], p['new']))
print('# applied %d patches' % len(patches))

def run(args):
    r = subprocess.run([sys.executable] + args, cwd=TREE, capture_output=True, text=True)
    print('$ python3 %s\n%s' % (' '.join(args), (r.stdout + r.stderr).rstrip()))
    return r.returncode, r.stdout
rc, out = run(['assemble.py', '--check'])
if rc != 0 or 'problems 0' not in out: fail.append('assemble.py --check')
rc, out = run(['lint.py', '--chapters'])
if rc != 0 or ' 0 hit(s)' not in out: fail.append('lint.py --chapters')

# line rules on new or changed lines
for f in sorted(os.listdir(BASE)):
    b = open(os.path.join(BASE, f), encoding='utf-8').read().split('\n')
    a = open(os.path.join(TREE, 'chapters', f), encoding='utf-8').read().split('\n')
    sb = set(b)
    for i, l in enumerate(a):
        if l in sb: continue
        if len(l) > 120: fail.append('%s:%d longer than 120' % (f, i + 1))
        if i and a[i - 1].strip() and re.match(r'(\||=|-|\+|\*|>|\d+\.)', l):
            fail.append('%s:%d wrapped line begins with a structural character' % (f, i + 1))

SA = re.compile(r'(?<![A-Za-z])S_A(?![A-Za-z0-9^♮])')
NEW = re.compile(r'𝖲')
FN_LINES = {
    '81-class-system.md': [278, 281, 283, 292, 319, 1198, 1201, 1203, 1204, 2371, 2374, 2375, 2388, 2389, 2405, 2499],
    '82-vlasov.md': [1024, 1027, 1029, 1055],
    '83-localised-data.md': [1322, 2919, 2920, 2922, 2963, 3031, 3090, 3572, 3574, 4492, 4493, 4512, 4581],
}
print('\n# S_A left in Chapters 51-53 (each must be a base line classified as the function)')
for f in FN_LINES:
    b = open(os.path.join(BASE, f), encoding='utf-8').read().split('\n')
    a = open(os.path.join(TREE, 'chapters', f), encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, b, a, autojunk=False)
    amap = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): amap[j1 + k] = i1 + k
    left = [(j + 1, l) for j, l in enumerate(a) if SA.search(l)]
    for j, l in left:
        bi = amap.get(j - 1)
        ok = bi is not None and (bi + 1) in FN_LINES[f]
        if not ok: fail.append('%s:%d S_A left on a line that is not a function line' % (f, j))
        print('%s %s:%d (base %s) %s' % ('ok ' if ok else 'BAD', f[:2], j, bi + 1 if bi is not None else '?', l.strip()[:150]))
    got = sorted(amap[j - 1] + 1 for j, _ in left if amap.get(j - 1) is not None)
    want = sorted(n for n in FN_LINES[f] if SA.search(b[n - 1]))  # lines with only S_A^ax, S_A^♮ carry no bare S_A
    if got != want: fail.append('%s: function lines expected %s, found %s' % (f, want, got))
    ax = [n for n in FN_LINES[f] if not SA.search(b[n - 1])]
    print('# %s: function lines with S_A^ax or S_A^♮ only, untouched: %s' % (f[:2], ax))
    # changed lines
    changed = [(tag, i1 + 1, i2, j1 + 1, j2) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
    print('# %s: %d changed block(s); %d line(s) with 𝖲' % (f, len(changed), sum(1 for l in a if NEW.search(l))))
    for tag, i1, i2, j1, j2 in changed:
        old_txt = ' '.join(' '.join(b[i1 - 1:i2]).split())
        new_txt = ' '.join(' '.join(a[j1 - 1:j2]).split())
        repl = re.sub(r'(?<![A-Za-z])S(?=(_A|′_A|_in|_out|_𝔨)(?![A-Za-z0-9^♮]))', '𝖲', old_txt)
        if repl != new_txt:
            fail.append('%s: base %d-%d changed beyond the renaming' % (f, i1, i2))

z_b = open(os.path.join(BASE, '83-localised-data.md'), encoding='utf-8').read().split('\n')[3299:4060]
z_a = open(os.path.join(TREE, 'chapters', '83-localised-data.md'), encoding='utf-8').read().split('\n')[3299:4060]
print('\n# Chapter 53 lines 3300-4060 unchanged:', z_a == z_b, '; S_A there:',
      [(3300 + i, 'function') for i, l in enumerate(z_b) if SA.search(l)])
if z_a != z_b: fail.append('Chapter 53 zone 3300-4060 changed')

# files other than 46, 81, 82, 83 untouched
for f in sorted(os.listdir(BASE)):
    if f in ('46-s27-nonlinear.md', '81-class-system.md', '82-vlasov.md', '83-localised-data.md'): continue
    if open(os.path.join(BASE, f), encoding='utf-8').read() != open(os.path.join(TREE, 'chapters', f), encoding='utf-8').read():
        fail.append('%s changed' % f)
print('\n# symbols: 𝖲 (U+1D5B2) in base: %d; c_ext in base: %d' % (
    sum(open(os.path.join(BASE, f), encoding='utf-8').read().count('𝖲') for f in os.listdir(BASE)),
    sum(len(re.findall(r'\bc_ext\b', open(os.path.join(BASE, f), encoding='utf-8').read())) for f in os.listdir(BASE))))
print('\nRESULT:', 'PASS' if not fail else 'FAIL')
for m in fail: print('  ', m)
sys.exit(1 if fail else 0)
