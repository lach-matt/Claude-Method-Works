"""k07: the final patch set. (1) W-NS04's 17 patches are carried verbatim; (2) each old string occurs exactly once in the
unpatched chapter; (3) each was applied at its turn in the merge (the apply log); (4) house rules on every line the set
adds: at most 120 characters, no wrapped line beginning with | = - + * > or a number and full stop, no file names,
program names or code; (5) negative controls for each test. Run: python3 -I k07_patches.py [merged_dir] [apply_log]"""
import json, re, sys, os
S = '/tmp/claude-0/s/973586964190/scratchpad'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
W = sys.argv[1] if len(sys.argv) > 1 else S + '/fullread/R-W-NS04/final'
LOG = sys.argv[2] if len(sys.argv) > 2 else S + '/fullread/R-W-NS04/checks/apply_and_check.log'
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
fin = json.load(open(S + '/fullread/R-W-NS04/patches.final.json', encoding='utf-8'))
wns = json.load(open(S + '/fullread/W-NS04/patches.json', encoding='utf-8'))
ok('P1 the first 17 patches are W-NS04-1..17 verbatim', fin[:17] == wns)
ok('P2 three additions, R-W-NS04-1..3', [p['id'] for p in fin[17:]] == ['R-W-NS04-1', 'R-W-NS04-2', 'R-W-NS04-3'])
ok('P3 every patch has exactly the keys id, file, old, new', all(set(p) == {'id', 'file', 'old', 'new'} for p in fin))
for p in fin:
    n = open(os.path.join(P, p['file']), encoding='utf-8').read().count(p['old'])
    ok(f"U {p['id']}: old occurs once in the unpatched {p['file'][:3]}", n == 1)
log = open(LOG, encoding='utf-8').read()
for p in fin:
    ok(f"T {p['id']}: APPLIED at its turn in the merge", f"APPLIED\textra\t{p['id']}\t" in log)
ok('T* the merge reports 0 conflicts and no new line over 120', '0 conflicts' in log and 'new lines >120: []' in log)
ok('T** assemble problems 0 and lint 0 hits', 'problems 0' in log and '0 hit(s)' in log and 'assemble rc=0' in log
   and 'lint rc=0' in log)
BAD_START = re.compile(r'^(\||=|-|\+|\*|>|\d+\.)')
CODE = re.compile(r'\.(py|md|json|sh|tsv|tex|js)\b|python|`|\bimport\b|def |sympy|numpy|assemble|lint')
def added_lines(orig, merged):
    a = set(orig.split('\n')); b = merged.split('\n')
    return [(i, l, b[i - 1] if i else '') for i, l in enumerate(b) if l not in a]
def rules(lines):
    bad = []
    for i, l, prev in lines:
        if len(l) > 120: bad.append(('long', i, l))
        if prev.strip() and BAD_START.match(l): bad.append(('start', i, l))
        if CODE.search(l): bad.append(('code', i, l))
    return bad
files = sorted({p['file'] for p in fin})
allbad = []
for f in files:
    orig = open(os.path.join(P, f), encoding='utf-8').read()
    merged = open(os.path.join(W, f), encoding='utf-8').read()
    new = added_lines(orig, merged)
    # only lines that contain text from this set's new strings
    frag = [x for p in fin if p['file'] == f for x in p['new'].split('\n') if len(x) > 12]
    mine = [t for t in new if any(fr in t[1] or t[1] in fr for fr in frag)]
    allbad += [(f,) + b for b in rules(mine)]
    ok(f'R {f}: {len(mine)} added lines checked against the house rules', not rules(mine))
for b in allbad: print('   ', b)
# negative controls
ok('N1 control: a line of 121 characters is caught', rules([(1, 'x'*121, 'y')]) != [])
for st in ['| a', '= a', '- a', '+ a', '*Dynamics.* a', '> a', '12. a']:
    ok(f'N2 control: a wrapped line starting "{st[:3]}" is caught', rules([(1, st, 'previous text')]) != [])
ok('N3 control: a file name in chapter text is caught', rules([(1, 'see the script c01.py here', '')]) != [])
ok('N4 control: an old string that does not occur is counted 0',
   open(os.path.join(P, '23-s04-compactified.md'), encoding='utf-8').read().count('𝖧𝗌 ≤ 0 on every U') == 0)
ok('N5 control: an old string that occurs twice is counted 2',
   open(os.path.join(P, '25-s06-regularity.md'), encoding='utf-8').read().count('(P1)') >= 2)
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
