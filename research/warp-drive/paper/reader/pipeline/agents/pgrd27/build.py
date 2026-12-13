"""Assemble P-GRD27.md = sec2.md + blank + wrapped tail (tail_src.md with item3_src.md and item4_src.md) + crosswalk."""
import subprocess, hashlib, re
t = open('tail_src.md').read()
t = t.replace('XXXITEM3\n', open('item3_src.md').read()).replace('XXXITEM4\n', open('item4_src.md').read())
open('tail_full_src.md', 'w').write(t)
subprocess.run(['python3', 'wrap.py', 'tail_full_src.md', 'tail.md'], check=True)
tail = open('tail.md').read().rstrip('\n')
cw = open('crosswalk.txt').read().rstrip('\n')
sec = open('sec2.md').read().rstrip('\n')
out = sec + '\n\n' + tail + '\n\n### Crosswalk rows\n\n' + cw + '\n'
open('P-GRD27.md', 'w').write(out)
L = out.split('\n')
print('P-GRD27.md', len(L) - 1, 'lines md5', hashlib.md5(out.encode()).hexdigest())
for h in ('### Placement', '### Comparison and the factors for the evaluation', '### Crosswalk rows'):
    print(h, [i + 1 for i, l in enumerate(L) if l == h])
print('XXX left:', re.findall(r'XXX\w*', out))
print('long (non-crosswalk):', [(i + 1, len(l)) for i, l in enumerate(L) if len(l) > 121 and '\t' not in l])
for lab in re.findall(r'\{#([^}]+)\}', sec):
    ln = [i + 1 for i, l in enumerate(L) if '{#' + lab + '}' in l][0]
    row = [l for l in L if l.startswith('    ' + lab + '\t')][0]
    assert row.split('\t')[1].endswith(':%d' % ln), (lab, ln, row.split('\t')[1])
print('crosswalk lines match labels')
