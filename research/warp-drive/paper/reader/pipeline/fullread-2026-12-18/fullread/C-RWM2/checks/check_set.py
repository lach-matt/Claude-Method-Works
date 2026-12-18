"""C-RWM2 (R-RWM2's checker, unchanged but for its paths and this line): validate patch lists, applied in turn, against the text the merge
feeds them (C-RWM2/checks/base0, built by run_base0.sh) and the house rules.
Checks: (1) each old occurs exactly once at its turn; (2) every line of the result that is not a line of the input
is at most 120 characters; (3) no such line that continues a paragraph begins with |, =, -, +, *, >, a minus sign or
a number and a full stop; (4) no file name, program name or code in the new text; (5) every [[label]] cited in the
new text is defined somewhere in the chapters; (6) no two patches of the list overlap (each old is untouched by the
earlier ones, which (1) implies for a sequential apply, and also occurs once in the input itself).
Negative controls (--selftest): a duplicated old, an over-long line, a wrapped line starting with '*', a file name and
an undefined label must each be caught.
Run: python3 check_set.py LIST.json [LIST2.json ...] [--selftest]   (exit 0 iff all pass; lists applied in order)"""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE0 = os.path.join(HERE, 'base0')
BAD_START = re.compile(r'^(\||=|-|\+|\*|>|−|\d+\.)')
CODE = re.compile(r'\.(py|md|json|sh|tsv|txt)\b|`|python|assemble|lint\b|apply_all|patches', re.I)
LABELS = set()
for f in glob.glob(os.path.join(BASE0, '*.md')):
    LABELS |= set(re.findall(r'\{#([^}\s]+)\}', open(f, encoding='utf-8').read()))


def check(P, verbose=True):
    errs = []
    texts = {}
    for p in P:
        f = os.path.basename(p['file'])
        if f not in texts:
            texts[f] = open(os.path.join(BASE0, f), encoding='utf-8').read()
        orig = open(os.path.join(BASE0, f), encoding='utf-8').read()
        if orig.count(p['old']) != 1:
            errs.append(f"{p['id']}: old occurs {orig.count(p['old'])} times in the input")
        n = texts[f].count(p['old'])
        if n != 1:
            errs.append(f"{p['id']}: old occurs {n} times at its turn"); continue
        texts[f] = texts[f].replace(p['old'], p['new'])
        if CODE.search(p['new']):
            errs.append(f"{p['id']}: code or file name: {CODE.search(p['new']).group(0)!r}")
        for lab in re.findall(r'\[\[([^\]]+)\]\]', p['new']):
            if lab not in LABELS:
                errs.append(f"{p['id']}: undefined label {lab}")
    for f, t in texts.items():
        a = set(open(os.path.join(BASE0, f), encoding='utf-8').read().split('\n'))
        L = t.split('\n')
        for i, l in enumerate(L):
            if l in a:
                continue
            if len(l) > 120:
                errs.append(f'{f}:{i+1}: {len(l)} chars')
            if i > 0 and L[i-1].strip() and BAD_START.match(l):
                errs.append(f'{f}:{i+1}: wrapped line starts with {l[:3]!r}')
    if verbose:
        for e in errs: print('  FAIL', e)
    return errs, texts


if __name__ == '__main__':
    lists = [a for a in sys.argv[1:] if not a.startswith('--')]
    P = [p for a in lists for p in json.load(open(a, encoding='utf-8'))]
    errs, texts = check(P)
    print(f"{' + '.join(os.path.basename(a) for a in lists)}: {len(P)} patches, {len(errs)} problems")
    ok = not errs
    if '--selftest' in sys.argv:
        import copy
        def ctl(name, mutate):
            Q = copy.deepcopy(P); mutate(Q)
            e, _ = check(Q, verbose=False)
            print(f"  control {name}: {'caught' if e else 'MISSED'}")
            return bool(e)
        def dup(Q): Q.append(dict(Q[0], id='ctl-dup'))
        def long(Q): Q[1]['new'] = Q[1]['new'].replace(' ', ' ' + 'x' * 130, 1) if '\n' in Q[1]['new'] else Q[1]['new'] + '\n' + 'y' * 130
        def star(Q): Q[2]['new'] = Q[2]['new'].replace('\n', '\n* ', 1)
        def fname(Q): Q[3]['new'] = Q[3]['new'] + ' see notes.md'
        def label(Q): Q[4]['new'] = Q[4]['new'] + ' [[lem:no-such-label]]'
        ok &= all([ctl('duplicated old', dup), ctl('line over 120', long), ctl("wrapped line starting '*'", star),
                   ctl('file name', fname), ctl('undefined label', label)])
    sys.exit(0 if ok else 1)
