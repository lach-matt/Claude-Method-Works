"""R2-K: apply the referee's own RR22/patches.json (unchanged) to a temporary copy and run assemble --check, lint --chapters."""
import json, os, shutil, subprocess, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
d = os.path.join(S, 'R2-K', 'tmpP', 'referee')
if os.path.isdir(d):
    shutil.rmtree(d)
shutil.copytree(os.path.join(P, 'chapters'), os.path.join(d, 'chapters'))
for fn in ('assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md'):
    shutil.copy2(os.path.join(P, fn), os.path.join(d, fn))
for p in json.load(open(os.path.join(S, 'RR22', 'patches.json'), encoding='utf-8')):
    f = os.path.join(d, 'chapters', p['file'])
    t = open(f, encoding='utf-8').read()
    assert t.count(p['old']) == 1, p['id']
    open(f, 'w', encoding='utf-8').write(t.replace(p['old'], p['new']))
for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(d, args[0])] + args[1:], cwd=d, capture_output=True,
                       text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    print('[referee set] %s -> exit %d; %s' % (' '.join(args), r.returncode, (r.stdout + r.stderr).strip().split('\n')[-1]))
