"""R-PHI-F: compare the addendum's printed per-site tables (§1, §2) with add_chk.py's output, number by number."""
import re
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
A = open(S + '/reader/reports/PHI-F.addendum.md').read().split('\n')
M = open(S + '/rphif/out/A1_add_chk.txt').read().split('\n')
num = lambda s: re.findall(r'-?\d+\.\d+|\d+', s)
def strip_labels(s):
    for w in ('mr_d00', 'mr_d04', 'loss_t4sx3', 'loss_sx3', 'loss_t4', 'loss_s3', 'loss_x3', 't4 by k', 't4 ', 's3 ', 'x3 '):
        s = s.replace(w, ' ')
    return s
mu1 = {l[:16].strip(): l for l in M if ' c0 ' in l}
cas = {l[:16].strip(): l for l in M if re.match(r'seed .*\| t4 ', l) and ' mu ' in l[:30]}
sec = None; n = bad = 0
for l in A:
    if l.startswith('## 1.'): sec = 1
    if l.startswith('## 2.'): sec = 2
    if l.startswith('## 3.'): sec = 3
    m = re.match(r'\| (seed \d \w+\(\d,\d\)) \| (.*)', l)
    if not m or sec not in (1, 2): continue
    name = m.group(1); mine = (mu1 if sec == 1 else cas)[name]
    a = num(m.group(2).replace('2⁻', '')); b = set(num(strip_labels(mine[16:])))
    if sec == 2: b |= set(num(mine)) | {'1e-05', '1e-06', '3e-05', '3e-06'}
    miss = [v for v in a if v not in b and not (sec == 2 and re.match(r'^\d+$', v) and v in ('1', '05', '06', '3', '7'))]
    n += len(a)
    if miss: bad += 1; print('MISMATCH §%d' % sec, name, miss)
print('numbers compared:', n, '; rows with a mismatch:', bad)
