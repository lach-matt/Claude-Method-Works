"""R-CX check 5: does the set compose with the rest of the merge?

Replays the merge order of final.log and, for every applied entry, asks whether its new text survives intact in the
merged chapter.  An entry whose new text a later entry rewrote is reported with that later entry (a chained repair,
expected only where two readers edit the same sentence on purpose).  Required: every RR45 entry and every entry of the
lists named in the brief (RR48 and RR49 finals, R2-V xunit, R-W-RR49 final, RR51 final) survives, and no entry of
any other list rewrites a line of RR45's new text.  Negative control: a planted later entry that rewrites a phrase of
RR45-M1's new text is detected.
Usage: python3 compose_check.py MERGED_DIR LOG
"""
import json, os, sys
S = '/tmp/claude-0/s/973586964190/scratchpad'
merged, logf = sys.argv[1], sys.argv[2]
rows = [l.rstrip('\n').split('\t') for l in open(logf) if l.startswith(('APPLIED', 'SKIP', 'CONFLICT'))]
# rebuild unit -> list path in the merge's order
OV = {'RR07': S + '/fullread/C-C/patches.final.json', 'RR45': None}
for a in sys.argv[3:]:
    k, v = a.split('=', 1); OV[k] = v
def list_path(u):
    if u in OV and OV[u]:
        return OV[u]
    for name in ('patches.final.json', 'patches.json'):
        j = os.path.join(S, 'fullread', u, name)
        if os.path.exists(j):
            return j
entries = {}
for u in sorted(os.listdir(S + '/fullread')):
    if u.startswith('RR') and list_path(u):
        for p in json.load(open(list_path(u))):
            entries[(u, p['id'])] = p
EXTRA = [S + '/pubaudit/ref-r/patches.json', S + '/merge/extra/cpf-m4.json', S + '/fullread/R2-M/xunit.json',
         S + '/fullread/R2-L/xunit-34.json', S + '/fullread/R2-V/xunit.json', S + '/fullread/C-W12/patches.final.json',
         S + '/fullread/N-S04/patches.final.json', S + '/fullread/R-W-RR49/patches.final.json']
src_of = {}
for e in EXTRA:
    for p in json.load(open(e)):
        entries[('extra', p['id'])] = p; src_of[p['id']] = e
applied = [(r[1], r[2]) for r in rows if r[0] == 'APPLIED']
lost = []
for k, (u, pid) in enumerate(applied):
    p = entries[(u, pid)]
    f = os.path.join(merged, os.path.basename(p['file']))
    if p['new'] and p['new'] not in open(f, encoding='utf-8').read():
        later = [(u2, q2) for (u2, q2) in applied[k + 1:]
                 if os.path.basename(entries[(u2, q2)]['file']) == os.path.basename(p['file'])
                 and any(seg and seg in entries[(u2, q2)]['old'] for seg in p['new'].split('\n') if len(seg) > 30)]
        lost.append((u, pid, later))
for x in lost:
    print('REWRITTEN LATER', x)
fails = 0
must = {'RR45', 'RR48', 'RR49', 'RR51'}
must_extra = {S + '/fullread/R2-V/xunit.json', S + '/fullread/R-W-RR49/patches.final.json'}
bad = [x for x in lost if x[0] in must or (x[0] == 'extra' and src_of.get(x[1]) in must_extra)]
print(('PASS' if not bad else 'FAIL') + ' every entry of RR45, RR48, RR49, RR51, R2-V xunit and R-W-RR49 survives intact'
      ' (%d applied entries checked, %d rewritten later by a chained repair)' % (len(applied), len(lost)))
fails += bool(bad)
n45 = sum(1 for u, _ in applied if u == 'RR45')
want = len(json.load(open(OV['RR45']))) if OV.get('RR45') else 7
print(('PASS' if n45 == want else 'FAIL') + ' all %d RR45 entries applied (%d)' % (want, n45)); fails += n45 != want
# no other entry touches the lines of RR45's new texts
rr45_lines = {seg for (u, pid) in applied if u == 'RR45' for seg in entries[(u, pid)]['new'].split('\n') if len(seg) > 30}
touch = [(u, pid) for (u, pid) in applied if u != 'RR45'
         and any(seg in entries[(u, pid)]['old'] or seg in entries[(u, pid)]['new'] for seg in rr45_lines)]
print(('PASS' if not touch else 'FAIL') + ' no other entry rewrites or repeats a line of RR45\'s new text %s' % (touch or ''))
fails += bool(touch)
# negative control
m1 = entries[('RR45', 'RR45-M1')]['new'].split('\n')[30]
fake = {'old': m1, 'new': m1.replace('ς', 'ξ'), 'file': '81-class-system.md'}
det = any(seg in fake['old'] for seg in rr45_lines)
print(('PASS' if det else 'FAIL') + ' negative control: a planted entry rewriting a line of RR45-M1 is detected')
fails += not det
print('%d checks failed' % fails)
sys.exit(1 if fails else 0)
