"""Apply N-S04's patch set (and, separately, the final set) to a scratch copy of the edition and run the two checks.
Usage: python3.11 -I apply_n1.py PATCHFILE [PATCHFILE ...]   (applied in order)
Checks per patch: old occurs exactly once at its turn; new lines <= 120 characters; no file/program-like names; [[...]]
labels resolve (left to assemble.py --check)."""
import json, os, re, shutil, subprocess, sys, tempfile
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
work = tempfile.mkdtemp(prefix='r2af-', dir='/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AF')
for name in ('chapters',):
    shutil.copytree(os.path.join(P, name), os.path.join(work, name))
for name in ('assemble.py', 'lint.py', 'STYLE.md', 'OUTLINE.md'):
    shutil.copy(os.path.join(P, name), work)
bad = 0
fileish = re.compile(r'\.(py|md|tsv|json|out|txt)\b|checks/|/tmp|warp', re.I)
for pf in sys.argv[1:]:
    for p in json.load(open(pf, encoding='utf-8')):
        fn = os.path.join(work, 'chapters', p['file'])
        t = open(fn, encoding='utf-8').read()
        n = t.count(p['old'])
        i = t.find(p['old'])
        t2 = t.replace(p['old'], p['new'], 1) if n == 1 else t
        # the full lines the new text sits on, after the change
        a = t2.rfind('\n', 0, i) + 1
        b = t2.find('\n', i + len(p['new']))
        lines = t2[a:b].split('\n')
        long_ = [len(l) for l in lines if len(l) > 120]
        fh = fileish.findall(p['new'])
        ok = n == 1 and not long_ and not fh
        bad += not ok
        print(f"{p['id']}: count={n} maxlen={max(len(l) for l in lines)} long={long_} fileish={fh} -> {'OK' if ok else 'BAD'}")
        open(fn, 'w', encoding='utf-8').write(t2)
# negative control: the same patch applied twice must fail the count test
print('control: second application count =', open(os.path.join(work, 'chapters', '26-s07-energy.md'),
      encoding='utf-8').read().count('with 𝖧𝗌 ≤ 0) controls ũ there.'))
for cmd in (['python3.11', 'assemble.py', '--check'], ['python3.11', 'lint.py', '--chapters']):
    r = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
    print('$', ' '.join(cmd), '->', r.returncode)
    print((r.stdout + r.stderr).strip()[-600:])
shutil.rmtree(work)
print('patches bad:', bad)
