# python3.11 -B step44.py [--write] : the warp map's lines for item 1083, on top of step 43 (reads docket68)
import re, sys, os
S = '/tmp/claude-0/s/274122499401/scratchpad/'
D = '/home/user/Claude-Method-Works/research/warp-drive/docket68/'
q = lambda s: s.replace("'", "&#x27;")
t = open(D + 'chainmap.html', encoding='utf8').read()
bad = 0
OLD, NEW = 1082, 1083


def c(a, b, n=1):
    global t, bad
    a, b = q(a), q(b)
    if t.count(a) != n:
        bad += 1
        print('BAD', t.count(a), a[:100])
        return
    t = t.replace(a, b)


c('rulings through item %d' % OLD, 'rulings through item %d' % NEW)
c('all running work finished and handed over to a new session (1082)</p></details>',
  "all running work finished and handed over to a new session (1082); a fuller hand-over for the new session: the board's role, "
  "the collaboration, the major rulings and the protocols (1083)</p></details>")
c('Where it stands, at item %d' % OLD, 'Where it stands, at item %d' % NEW)
c('What each item did, 549 to %d' % OLD, 'What each item did, 549 to %d' % NEW)
c('<h3 id="since1073">1073–1082 · Two sums, what is left, and four things you said</h3>',
  '<h3 id="since1073">1073–1083 · Two sums, what is left, and four things you said</h3>')
c('<details class="list" open><summary>Its 10 items</summary>', '<details class="list" open><summary>Its 11 items</summary>')
row = ('<tr><td class="n">1083</td><td>You said that the new session struggles to take the work up, and asked for a fuller hand-over: '
       "the board's role, the collaboration, the major rulings and the protocols. It is a page of its own, with your own words for each "
       'major ruling taken from the record. No row moved. <span class="id">BOARD-ROLE-2027-01-02.md</span></td></tr>')
a = q('<span class="id">SESSION-HANDOFF-2027-01-02.md</span></td></tr>')
assert t.count(a) == 1, t.count(a)
t = t.replace(a, a + '\n' + q(row))
k = len(re.findall(r'data-checked="%d"' % OLD, t))
assert k == 25, k
t = t.replace('data-checked="%d"' % OLD, 'data-checked="%d"' % NEW)
for part in ('now', 'since'):
    a = 'id="%s" data-item="%d"' % (part, OLD)
    assert t.count(a) == 1, (part, t.count(a))
    t = t.replace(a, 'id="%s" data-item="%d"' % (part, NEW))
print('bad', bad, len(t.encode()))
if bad:
    sys.exit(1)
out = D if '--write' in sys.argv else S + 'r1074/step44out/'
os.makedirs(S + 'r1074/step44out', exist_ok=True)
open(out + 'chainmap.html', 'w', encoding='utf8').write(t)
print('written to', out)
