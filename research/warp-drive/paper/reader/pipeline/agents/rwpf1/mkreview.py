"""mkreview.py (R-WP-F1): assemble the review from the drafts.  usage: python3 mkreview.py FILL.json OUT.md
Every placeholder ⟨NAME⟩ must be filled; the script refuses to write a review with one left."""
import sys, json, re, os, hashlib
R = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(sys.argv[1]))
rd = lambda f: open(os.path.join(R, f), encoding='utf-8').read().rstrip('\n')
fill = {}
for blk in rd('review_fill.md').split('@@')[1:]:
    k, _, v = blk.partition('\n'); fill[k.strip()] = v.rstrip('\n')
head = rd('review_head.md')
fnd = rd('review_draft_findings.md')
fnd = fnd.replace('- Measured: ⟨KSHARP⟩', '- Measured: ' + fill['KSHARP'])
fnd = fnd.replace('**m1 (Σ^Π: the 70 % on the 46-chunk copy is not comparable with the 22 % on the 70 chunks).** ⟨SIGMA⟩',
                  '**m1 (Σ^Π: the 22 % on 70 chunks against 70 % on 46 is the stub share of ϖ′, and the report\'s reason is '
                  'wrong).**\n' + fill['SIGMA'])
chk = rd('review_draft_checks.md').replace('⟨RERUNS⟩', fill['RERUNS']).replace('⟨GAP⟩', fill['GAP'])
chk = chk.replace('## 1. The choice', '## Checks\n\n### 1. The choice')
chk = re.sub(r'^## (\d)\. ', r'### \1. ', chk, flags=re.M)
proc = rd('review_draft_proc.md').replace('## 5. The run procedure the coordinator should use',
                                           '## The run procedure the coordinator should use')
tail = rd('review_tail.md')
out = '\n\n'.join([head, fnd, chk, proc, tail]) + '\n'
for k, v in F.items():
    out = out.replace('⟨%s⟩' % k, v)
left = sorted(set(re.findall(r'⟨[A-Z_0-9]+⟩', out)))
if left:
    raise SystemExit('REFUSED: placeholders left: %s' % left)
if os.path.lexists(sys.argv[2]):
    raise SystemExit('REFUSED: %s exists' % sys.argv[2])
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print('wrote', sys.argv[2], hashlib.md5(out.encode()).hexdigest(), len(out.split('\n')), 'lines')
