# python3.11 -B seat1082.py GROUP [--dry] : seats one second-read group (left, stick, ring, grown, axis, stone, ties)
import sys
sys.path.insert(0, '/tmp/claude-0/s/274122499401/scratchpad')
import seatgen
S = '/tmp/claude-0/s/274122499401/scratchpad/'
ix = dict(file=1, kind=2, old=3, new=4)
exec(open(S + 'r1082/notes1082.py', encoding='utf8').read())
REG = ('JOINS-998.tsv', 'PREMISES-998.tsv', 'STATEMENT-998.md', 'WARPTHEOREM.md', 'ROWS-998.tsv', 'table_998.py',
       'warptheorem.py', 'SIGNS-998.md', 'TABLE-998.md')


def clean(r):
    r = [x.replace('page (done in mended/)', 'page (worked in)').replace('mended/', '').replace('in an empty bulk of five directions', 'in a bulk of five directions with nothing else in it') for x in r]
    if r[1].split(',')[0].strip() in REG and r[2].startswith('record'):
        r[2] = "register (M's yes): the register is M's to change"
    return r


def prep(X, name, out, fix=clean):
    R = [l.split('\t') for l in open(X + name, encoding='utf8').read().rstrip('\n').split('\n') if not l.startswith('#')]
    R = [R[0]] + [fix(r) for r in R[1:]]
    open(X + out, 'w', encoding='utf8').write('\n'.join('\t'.join(r) for r in R) + '\n')


def noted(n):
    def fix(r):
        r = clean(r)
        if r[1] == 'M-RULINGS-2026-10-03.md':
            r[2] = 'no: the dated note under item %d carries it' % n
        return r
    return fix


G = sys.argv[1]
if G == 'left':
    X = S + 'r1075/X/'

    def fix(r):
        r = clean(r)
        if r[1] == 'chainmap.html':
            r[2] = 'no: the audit of both maps (1074) had mended this place already'
        return r
    prep(X, 'CHECK-LEFT-1075.tsv', 'CL.tsv', fix)
    cfg = dict(X=X, mended=[''], checks=['CHECK-LEFT-1075.md', 'lemmas/check_left_1075.py', 'LEFT-908.tsv'],
               tsv=[('CHECK-LEFT-1075.tsv', dict(ix, src='CL.tsv'))], notes=[(1075, N1075)],
               subs=[('lemmas/sources_1075.py', "LEFT908 = '/tmp/claude-0/s/274122499401/scratchpad/r908/words/LEFT-908.tsv'",
                      "LEFT908 = D + '/LEFT-908.tsv'   # the list of 908's places that were left, seated with this page"),
                     ('CHECK-LEFT-1075.md', '`mended/` (the page, its list, its programs, and `SOURCES-1075.tsv`)',
                      'the mended files beside this page (the page, its list, its programs, and `SOURCES-1075.tsv`)'),
                     ('CHECK-LEFT-1075.md', '(`work/OWN-LIST.md`)', '(a working file, not seated)')])
elif G == 'stick':
    X = S + 'r1076/XK/'
    prep(X, 'CHECK-STICK-1077.tsv', 'CK.tsv')
    cfg = dict(X=X, mended=[''], checks=['CHECK-STICK-1077.md', 'lemmas/check_stick_1077.py', 'lemmas/CheckStick1077.lean'],
               tsv=[('CHECK-STICK-1077.tsv', dict(ix, src='CK.tsv'))], notes=[(1077, N1077)])
elif G == 'ring':
    X = S + 'r1073/XR/'
    prep(X, 'CHECK-RING-1073.tsv', 'CR.tsv')
    cfg = dict(X=X, mended=[''], checks=['CHECK-RING-1073.md', 'lemmas/check_ring_1073.py', 'lemmas/CheckRing1073.lean'],
               tsv=[('CHECK-RING-1073.tsv', dict(ix, src='CR.tsv'))], notes=[])
elif G == 'grown':
    X = S + 'r1073/XG/'

    def fix(r):
        r = clean(r)
        if r[2].startswith('record'):
            r[2] = "page (the page's own list carries it)"
        return r
    prep(X, 'CHECK-GROWN-1073.tsv', 'CG.tsv', fix)
    W = [l.split('\t') for l in open(X + 'mended/GROWN-1073.tsv', encoding='utf8').read().rstrip('\n').split('\n')]
    recs = [(r[1], r[3], r[4]) for r in W if len(r) >= 6 and r[2] == 'record']
    assert len(recs) == 8, len(recs)
    cfg = dict(X=X, mended=[''], skip=[r'own_half_page'],
               checks=['CHECK-GROWN-1073.md', 'lemmas/check_grown_1073.py', 'lemmas/CheckGrown1073.lean'],
               tsv=[('CHECK-GROWN-1073.tsv', dict(ix, src='CG.tsv'))], recs=recs, notes=[(1073, N1073)],
               subs=[('CHECK-GROWN-1073.md', 'are in `mended/`, all clean', 'are seated beside this page, all clean'),
                     ('CHECK-GROWN-1073.md', 'in `mended/GROWN-1073.tsv`', 'in `GROWN-1073.tsv`')])
elif G == 'axis':
    X = S + 'r1076/XW/'
    prep(X, 'CHECK-AXIS-1078.tsv', 'CW.tsv', noted(1078))
    cfg = dict(X=X, mended=[''], checks=['CHECK-AXIS-1078.md', 'lemmas/check_axis_1078.py', 'lemmas/CheckAxis1078.lean'],
               tsv=[('CHECK-AXIS-1078.tsv', dict(ix, src='CW.tsv'))], notes=[(1078, N1078)],
               subs=[('CHECK-AXIS-1078.md', '`mended/` (page, table, program,', 'the mended files beside this page (page, table, program,'),
                     ('CHECK-AXIS-1078.md', '(done in `mended/`)', '(worked in)')])
elif G == 'stone':
    X = S + 'r1080/XI/'
    prep(X, 'CHECK-STONE-1080.tsv', 'CI.tsv', noted(1080))
    cfg = dict(X=X, mended=[''], checks=['CHECK-STONE-1080.md', 'lemmas/check_stone_1080.py', 'lemmas/CheckStone1080.lean'],
               tsv=[('CHECK-STONE-1080.tsv', dict(ix, src='CI.tsv'))], notes=[(1080, N1080)], subs=SUBS_STONE)
elif G == 'ties':
    X = S + 'r1076/XE/'
    def fix(r):
        r = noted(1079)([x.replace('S/r1076/E/', '') for x in r])
        if r[2].startswith('record'):
            r[3], r[4] = r[3].replace(' / ', '⏎'), r[4].replace(' / ', '⏎')
        return r
    prep(X, 'CHECK-TIES-1079.tsv', 'CE.tsv', fix)
    cfg = dict(X=X, mended=[''], checks=CHECKS_TIES, tsv=[('CHECK-TIES-1079.tsv', dict(ix, src='CE.tsv'))],
               notes=[(1079, N1079)], subs=SUBS_TIES)
seatgen.run(cfg)
