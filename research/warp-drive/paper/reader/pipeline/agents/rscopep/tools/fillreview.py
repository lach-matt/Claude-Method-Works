# R-SCOPE-P: fill review_draft.md's @@KEY@@ placeholders from tools/rfill.txt (KEY=value, value may use \n), apply the
# calendar/total corrections, and write S/rscopep/R-SCOPE-P.md. Run again after any change; it never edits the draft.
import hashlib, re, sys
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rscopep'
d = open(R + '/review_draft.md', encoding='utf-8').read()
kv = {}
for l in open(R + '/tools/rfill.txt', encoding='utf-8').read().split('\n'):
    if '=' in l and not l.startswith('#'):
        k, v = l.split('=', 1); kv[k] = v.replace('\\n', '\n')
for k, v in kv.items():
    assert ('@@%s@@' % k) in d, k
    d = d.replace('@@%s@@' % k, v)
fix = [('central about\n1,150–1,450**', 'central about\n1,100–1,450**'),
       ('**Central completion about 2–5 Jan, optimistic about 26 Dec, pessimistic',
        '**Central completion about 1–5 Jan, optimistic about 24 Dec, pessimistic')]
fix += [("That builder task is in no list. Fix: add it to task 6, with",
         "That builder task is in no list. Fix: add it as a builder task ahead of M4 (task 10 in the corrected order), with")]
fix += [("Every job ran alone under SCOPE-P's own `job.sh` wrapper",
         "Every job ran alone, the F runs under SCOPE-P's own `job.sh` wrapper and h.py with the same settings")]
fix += [('Its corrected seam-hot figure is about −0.1 (not −0.7), so G alone',
         'Its corrected seam-hot figure is about −0.1 by the formula and −0.2 by h.py (not −0.7), so G alone'),
        ('(ΔW 0.55–0.65), any s ≥ 1.0 is then negative;',
         '(ΔW 0.55–0.65, which h.py prices at about 0.3 decades of ϱ_t), s = 1.05 leaves about −0.2 to +0.2;')]
for a, b in fix:
    assert d.count(a) == 1, a
    d = d.replace(a, b)
left = re.findall(r'@@[A-Z0-9]+@@', d)
print('left', left)
open(R + '/R-SCOPE-P.md', 'w', encoding='utf-8').write(d)
print('md5', hashlib.md5(d.encode()).hexdigest(), 'lines', d.count('\n') + 1)
