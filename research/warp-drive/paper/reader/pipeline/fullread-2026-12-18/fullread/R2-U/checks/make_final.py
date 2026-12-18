#!/usr/bin/env python3
"""Second reader, batch U: write RR46/patches.final.json and check it.

Reads (never writes) the chapter in the repository; writes only ../../RR46/patches.final.json and temporary copies
under ../tmp-*/ (chapters, OUTLINE.md, STYLE.md, assemble.py, lint.py).  Checks: every old string occurs exactly
once; no two patches of the combined set (RR46 final, R2-B combined.final, RR43 patches.final, any json in R2-R/)
overlap in a file; every new line is at most 120 characters; no backtick, backslash or file name in new text; every
[[...]] in new text resolves to a {#label} of chapters/; then the paper's own assemble.py --check and lint.py
--chapters run on the unpatched copy, on the copy with RR46's final set alone, and on the copy with all the sets.
Run: python3 -I make_final.py
"""
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
FR = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
HERE = os.path.join(FR, 'R2-U')
CH = os.path.join(P, 'chapters', '82-vlasov.md')
text = open(CH, encoding='utf-8').read()
L = text.split('\n')


def line(n):
    return L[n - 1]


def wrap(par, width=119, indent=''):
    return '\n'.join(textwrap.wrap(par, width=width, initial_indent=indent, subsequent_indent=indent,
                                   break_long_words=False, break_on_hyphens=False))


ref = {p['id']: p for p in json.load(open(os.path.join(FR, 'RR46', 'patches.json'), encoding='utf-8'))}
final = []

# RR46-m1, corrected: also states, at the sentence that says which values enter, that the tubes lie in the set
# where u agrees with the formula, and says why the set avoids the axes.
final.append({
    'id': 'RR46-m1', 'file': '82-vlasov.md',
    'old': line(1707) + '\n' + line(1708),
    'new': '{r ≥ 2, |ϑ − π/4| ≤ 0.6} × [−0.65, 0.65], which stays off the axes, where ϑ is not differentiable in x;'
           ' only its values\non a neighbourhood in Ω × S¹ of the (x, α) with x in the tubes of the set S below, in'
           ' r ≥ 2.64, |ϑ − π/4| ≤ 0.5775\nand |α| ≤ 0.6, enter.',
})
# RR46-m1b, corrected: the bound on the tubes is cited as the sum that (V2) computes (its printed interval
# [0.2078, π/2 − 0.2078] gives 0.57760, not 0.5775), and stated before the neighbourhood it justifies.
final.append({
    'id': 'RR46-m1b', 'file': '82-vlasov.md',
    'old': line(1753) + '\n' + line(1754),
    'new': 'initial direction. The tubes of S lie in r ≥ 2.64, and in |ϑ − π/4| ≤ 0.18 + 0.3975 = 0.5775 by (V2)'
           ' below, so u is an\neikonal in each label, with ℓ_α future directed, on the neighbourhood'
           ' ({r > 2, |ϑ − π/4| < 0.6} × (−0.65, 0.65))\n∩ (Ω × S¹) of 𝒟(S).',
})
for pid in ('RR46-n1', 'RR46-n2', 'RR46-n3', 'RR46-n4'):
    final.append(ref[pid])

# RR46-r2-1 (n): lem:vlasov-axis-phases differentiates u in the chart at x0; by the chapter's convention an invariant
# function is a function on Q, and the witness is smooth in (r, theta) but not in x at the axes, where the conclusion
# fails.  Say that u is differentiable at x0 in the chart X.
_pre = '**Lemma {#lem:vlasov-axis-phases}** (Invariant null phases at an axis.) '
_old = line(212)[len(_pre):] + '\n' + line(213)
assert line(212).startswith(_pre)
_body = wrap('Let x0 be a point of the axis {ρ2 = 0} with r(x0) > 0 and u an invariant function differentiable at x0 in '
             'the chart X. Then du(x0) ∈ span(dτ, dr). If u is null at x0 and du(x0) ≠ 0, then du(x0) lies on',
             width=119)
_first = 'Let x0 be a point of the axis {ρ2 = 0} with'
assert _body.startswith(_first + ' ')
final.append({'id': 'RR46-r2-1', 'file': '82-vlasov.md', 'old': _old,
              'new': _first + '\n' + wrap(_body[len(_first) + 1:].replace('\n', ' '), width=119)})

bad = []
labels = set()
for f in os.listdir(os.path.join(P, 'chapters')):
    if f.endswith('.md'):
        labels |= set(re.findall(r'\{#([a-z]+:[a-z0-9\-]+)\}', open(os.path.join(P, 'chapters', f),
                                                                     encoding='utf-8').read()))
for p in final:
    c = text.count(p['old'])
    if c != 1:
        bad.append('%s: old occurs %d times' % (p['id'], c))
    for ln in p['new'].split('\n'):
        if len(ln) > 120:
            bad.append('%s: new line of %d characters' % (p['id'], len(ln)))
    if re.search(r'`|\\|\.py\b|\.md\b|\.tsv\b|\.json\b', p['new']):
        bad.append('%s: code or file name in new text' % p['id'])
    for r in re.findall(r'\[\[([a-zA-Z]+:[a-z0-9_\-]+)\]\]', p['new']):
        if r not in labels:
            bad.append('%s: unresolved [[%s]]' % (p['id'], r))
    print('%-9s old lines %d, new lines %d, longest new %d' % (
        p['id'], p['old'].count('\n') + 1, p['new'].count('\n') + 1, max(len(x) for x in p['new'].split('\n'))))

json.dump(final, open(os.path.join(FR, 'RR46', 'patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False,
          indent=1)

others = json.load(open(os.path.join(FR, 'R2-B', 'combined.final.json'), encoding='utf-8'))
rr43 = os.path.join(FR, 'RR43', 'patches.final.json')
others43 = json.load(open(rr43, encoding='utf-8')) if os.path.exists(rr43) else []
extra = sorted(os.listdir(os.path.join(FR, 'R2-R')))
print('R2-R holds:', extra)
for f in extra:
    if f.endswith('.json'):
        others43 += json.load(open(os.path.join(FR, 'R2-R', f), encoding='utf-8'))


def spans(patches, srcdir):
    out = {}
    for p in patches:
        t = open(os.path.join(srcdir, 'chapters', p['file']), encoding='utf-8').read()
        if t.count(p['old']) != 1:
            bad.append('%s: old occurs %d times in %s' % (p['id'], t.count(p['old']), p['file']))
            continue
        i = t.index(p['old'])
        out.setdefault(p['file'], []).append((i, i + len(p['old']), p['id']))
    for f, ss in out.items():
        ss.sort()
        for a, b in zip(ss, ss[1:]):
            if a[1] > b[0]:
                bad.append('overlap in %s: %s and %s' % (f, a[2], b[2]))
    return out


allp = final + others + others43
seen = {}
for p in allp:  # one patch may sit in two sets (RR01-r2-2 is in R2-B's combined set and in RR01's final set)
    seen.setdefault((p['file'], p['old']), p)
allp = list(seen.values())
sp = spans(allp, P)
print('patches of the combined set in 82-vlasov.md, in text order:', [x[2] for x in sorted(sp.get('82-vlasov.md', []))])


def copy(name, patches):
    d = os.path.join(HERE, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(d, 'chapters'))
    for f in ('OUTLINE.md', 'STYLE.md', 'assemble.py', 'lint.py'):
        shutil.copy(os.path.join(P, f), d)
    for p in patches:
        fp = os.path.join(d, 'chapters', p['file'])
        t = open(fp, encoding='utf-8').read()
        assert t.count(p['old']) == 1, p['id']
        open(fp, 'w', encoding='utf-8').write(t.replace(p['old'], p['new']))
    res = []
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        r = subprocess.run([sys.executable, '-I', os.path.join(d, args[0])] + args[1:], cwd=d, capture_output=True,
                           text=True)
        tail = (r.stdout.strip().split('\n') or [''])[-1]
        res.append((args[0], r.returncode, tail, r.stdout))
    return d, res


report = {}
for name, patches in (('tmp-base', []), ('tmp-RR46', final), ('tmp-all', allp)):
    d, res = copy(name, patches)
    for prog, rc, tail, out in res:
        print('%-9s %-12s exit %d  %s' % (name, prog, rc, tail))
        if rc != 0:
            bad.append('%s %s exit %d' % (name, prog, rc))
        report[(name, prog)] = out
    if name != 'tmp-base':
        pt = open(os.path.join(d, 'chapters', '82-vlasov.md'), encoding='utf-8').read().split('\n')
        print('%-9s 82-vlasov.md lines %d, over 120: %d' % (name, len(pt), sum(1 for x in pt if len(x) > 120)))
print('base      82-vlasov.md lines %d, over 120: %d' % (len(L), sum(1 for x in L if len(x) > 120)))
for k in ('tmp-RR46', 'tmp-all'):
    if report[(k, 'lint.py')] != report[('tmp-base', 'lint.py')]:
        print('lint output differs from base for', k)
        print(report[(k, 'lint.py')][-3000:])
        bad.append('lint output differs from base for ' + k)
print('\nproblems:', bad if bad else 'none')
sys.exit(1 if bad else 0)
