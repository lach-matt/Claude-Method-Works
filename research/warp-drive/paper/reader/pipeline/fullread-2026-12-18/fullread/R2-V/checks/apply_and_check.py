"""Copy the paper's tools and chapters to temporary directories under R2-V, apply patch sets, run
assemble.py --check and lint.py --chapters there, and check the lengths of every changed line."""
import json, os, shutil, subprocess, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
R = os.path.join(S, 'R2-V')
sets = {
    'tmp-base': [],
    'tmp-RR48-ref': ['RR48/patches.json'],
    'tmp-RR48-final': ['RR48/patches.final.json'],
    'tmp-all': ['RR47/patches.final.json', 'RR48/patches.final.json', 'R2-V/xunit.json'],
}
for name, files in sets.items():
    d = os.path.join(R, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    for f in ['assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md']:
        shutil.copy(os.path.join(P, f), d)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(d, 'chapters'))
    patches = [p for f in files for p in json.load(open(os.path.join(S, f), encoding='utf-8'))]
    ok = True
    for fn in sorted({p['file'] for p in patches}):
        path = os.path.join(d, 'chapters', fn)
        t0 = t = open(path, encoding='utf-8').read()
        for p in patches:
            if p['file'] != fn:
                continue
            c = t.count(p['old'])
            if c != 1:
                print(name, p['id'], 'occurs', c); ok = False; continue
            t = t.replace(p['old'], p['new'])
        open(path, 'w', encoding='utf-8').write(t)
        old_lines = set(t0.split('\n'))
        long = [(i, len(s)) for i, s in enumerate(t.split('\n'), 1) if s not in old_lines and len(s) > 120]
        print(name, fn, 'changed lines over 120 chars:', long)
        ok &= not long
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for cmd in (['python3', 'assemble.py', '--check'], ['python3', 'lint.py', '--chapters']):
        r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, env=env)
        out = (r.stdout + r.stderr).strip().split('\n')
        print(name, ' '.join(cmd[1:]), 'exit', r.returncode, '|', ' / '.join(out[-3:]))
    print(name, 'patches', len(patches), 'OK' if ok else 'FAIL')
