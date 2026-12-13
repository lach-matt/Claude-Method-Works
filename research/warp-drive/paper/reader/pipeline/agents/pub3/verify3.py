import re, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, 'P-UB3.md'), encoding='utf-8').read()
sec = t.split('### Placement', 1)[1].split('### Crosswalk rows', 1)[0]
items = re.split(r'\n#### (U\w+)\. (\S+), ', sec)
dst = os.path.join(HERE, 'verify')
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(os.path.join(HERE, 'base'), dst)
files = {}
n = 0
for i in range(1, len(items), 3):
    key, fname, body = items[i], items[i + 1], items[i + 2]
    olds = re.findall(r'```old\n(.*?)\n```', body, re.S); news = re.findall(r'```new\n(.*?)\n```', body, re.S)
    old, new = olds[0], news[0]   # the first old (the alternative for U42 comes after)
    p = os.path.join(dst, 'chapters', fname)
    txt = files.get(p) or open(p, encoding='utf-8').read()
    c = txt.count(old)
    if c != 1: print('PROBLEM', key, 'old occurs', c); continue
    k = txt.index(old); assert (k == 0 or txt[k-1] == '\n') and txt[k+len(old)] == '\n'
    files[p] = txt.replace(old, new); n += 1
for p, txt in files.items(): open(p, 'w', encoding='utf-8').write(txt)
print('applied', n, 'texts')
for cmd in (['lint.py', '--chapters'], ['assemble.py', '--check']):
    r = subprocess.run([sys.executable, '-I'] + cmd, cwd=dst, capture_output=True, text=True); print(r.stdout.strip()[-300:])
code = ("import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); "
        "f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\\n'.join(f),assembled=True)))")
r = subprocess.run([sys.executable, '-c', code], cwd=dst, capture_output=True, text=True); print(r.stdout.strip(), r.stderr.strip()[-300:])
r = subprocess.run(['diff', '-rq', os.path.join(HERE, 'work', 'chapters'), os.path.join(dst, 'chapters')], capture_output=True, text=True)
print('same as work:', r.stdout.strip() or 'identical')
