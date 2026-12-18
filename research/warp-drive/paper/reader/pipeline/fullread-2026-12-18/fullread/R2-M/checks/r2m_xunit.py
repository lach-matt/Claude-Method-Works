#!/usr/bin/env python3
"""R2-M: the cross-unit patches RR26-x1... (Ch 34, Ch 35, Ch 49), checked against the other units' patch files and
tested on a temporary copy of the reader's edition with RR29's patches, RR26's final patches and these applied.
Writes S/fullread/R2-M/xunit.json with --write. Never touches the repository."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import textwrap

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
OUT = os.path.join(S, 'R2-M', 'xunit.json')
TMP = os.path.join(S, 'R2-M', 'tmp', 'xunit')

spec = importlib.util.spec_from_file_location('lint_mod', os.path.join(P, 'lint.py'))
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)


def path(f):
    return f if f.startswith('chapters/') else 'chapters/' + f


def read(f):
    return open(os.path.join(P, path(f)), encoding='utf-8').read()


# ---- the patches ----------------------------------------------------------------------------------------------
X = []
# m: the gain of a round of prop:iii-g4-4-4 / prop:iii-g4-5-1 written as eps_ind; the rounds raise the weight by
# eps_g - eps (41-s22:798, 812-813; 71:1321-1324, 1358).
X.append(('chapters/42-s23-augmentation.md', 'τ_i(ε) = 1 + η_2 + iε_ind − (2 + i)ε', 'τ_i(ε) = 1 + η_2 + iε_g − (2 + i)ε'))
X.append(('chapters/42-s23-augmentation.md', 'τ_i(ε) = 1 + ε_+ + iε_ind − (5 + i)ε', 'τ_i(ε) = 1 + ε_+ + iε_g − (5 + i)ε'))
X.append(('chapters/43-s24-tame.md', '(the margin ε_ind − ε)', '(the margin ε_g − ε)'))
X.append(('chapters/43-s24-tame.md', 'each raises the order by at least ε_ind − ε', 'each raises the order by at least ε_g − ε'))
X.append(('chapters/43-s24-tame.md', 'steps rising by ε_ind, and the level-3 loop', 'steps rising by at least ε_g, and the level-3 loop'))
X.append(('chapters/43-s24-tame.md', 'tf-weights ≥ 1 + ε_+ + ε_ind − ε', 'tf-weights ≥ 1 + ε_+ + ε_g − ε'))
# n: Ch 49's list of the bounds on eps omits that of prop:iii-i6-2-1 (eps < eps_U/2 after RR26-M1); rewrap the rest of
# the paragraph at 120.
t71 = read('chapters/71-explicit-constants.md').split('\n')
assert t71[2486].startswith('the bounds on it there give ε < ¼:') and t71[2489].endswith('the proof. ∎')
old71 = '\n'.join(t71[2486:2490])
mod = ' '.join(t71[2486:2490]).replace('give ε < ¼: ε < ½ε_g < ¼ in [[lem:iii-i8-3-2]]',
                                      'give ε < ¼: ε < ½ε_Υ < ¼ in [[prop:iii-i6-2-1]], ε < ½ε_g < ¼ in [[lem:iii-i8-3-2]]')
assert mod != ' '.join(t71[2486:2490])
# wrapped by hand, so that no line breaks inside a formula
new71 = '\n'.join([
    'the bounds on it there give ε < ¼: ε < ½ε_Υ < ¼ in [[prop:iii-i6-2-1]], ε < ½ε_g < ¼ in [[lem:iii-i8-3-2]],',
    '2ε < ε_+ − η_2 in [[sec:iii-i11-1]], and 5ε ≤ 5ε_1 < ε_+ in [[sec:iii-j2-1]], with ε_+ < δ_♯ < ¼ ([[eq:iii-i9-1-1]]).',
    'So β_sctf = 3/2 − ε ∈ (1, 3/2) at every application; and an application at another sctf-weight in [1, 3/2), such as',
    'the weight 3/2 − 2ε of the level-3 solution, has ℓ = 1 as well, by the first part of the proof. ∎'])
assert new71.replace('\n', ' ') == mod
X.append(('chapters/71-explicit-constants.md', old71, new71))

xunit = [{'id': 'RR26-x%d' % (k + 1), 'file': f, 'old': o, 'new': n} for k, (f, o, n) in enumerate(X)]

# ---- the other units' patch files -------------------------------------------------------------------------------
others = {}
for u in ('RR29', 'RR40', 'RR41'):
    others[u] = json.load(open(os.path.join(S, u, 'patches.json'), encoding='utf-8'))
rr26 = json.load(open(os.path.join(S, 'RR26', 'patches.final.json'), encoding='utf-8'))

defs = set()
for f in os.listdir(os.path.join(P, 'chapters')):
    if f.endswith('.md'):
        defs |= {m.group(1) + ':' + m.group(2) for m in lint.DEF_RX.finditer(read(f))}
defs |= {m.group(1) + ':' + m.group(2) for m in lint.DEF_RX.finditer(open(os.path.join(P, 'OUTLINE.md'),
                                                                              encoding='utf-8').read())}


def apply(texts, patches, tag):
    for p in patches:
        f = path(p['file'])
        t = texts.setdefault(f, read(f))
        assert t.count(p['old']) == 1, (tag, p['id'], t.count(p['old']))
        texts[f] = t.replace(p['old'], p['new'], 1)
    return texts


good = True
for p in xunit:
    f = path(p['file'])
    orig = read(f)
    n = orig.count(p['old'])
    i = orig.find(p['old'])
    span = (i, i + len(p['old']))
    msgs = []
    if n != 1:
        msgs.append('old occurs %d times' % n)
    for u, ps in list(others.items()) + [('RR26-final', rr26)]:
        for q in ps:
            if path(q['file']) != f:
                continue
            j = orig.find(q['old'])
            if j < 0:
                msgs.append('%s %s old not found in the file' % (u, q['id']))
                continue
            if not (span[1] <= j or j + len(q['old']) <= span[0]):
                msgs.append('overlaps %s %s' % (u, q['id']))
            if p['old'] in q['new'] or q['old'] in p['new']:
                msgs.append('text shared with %s %s' % (u, q['id']))
    # line lengths and wrapped-line markers in the patched neighbourhood
    t = orig.replace(p['old'], p['new'], 1)
    a = t.rfind('\n', 0, i) + 1
    b = t.find('\n', i + len(p['new']))
    prev = t[:a - 1].rsplit('\n', 1)[-1] if a > 0 else ''
    for ln in t[a:b].split('\n'):
        if len(ln) > 120:
            msgs.append('line of %d characters' % len(ln))
        if prev.strip() and lint.WRAP_START.match(ln) and not lint.HEADING.match(ln) and not lint.HEADING.match(prev):
            msgs.append('wrapped line starts with a marker: %r' % ln[:30])
        if ln.startswith('|'):
            msgs.append('line starts with |')
        prev = ln
    for rx, why in lint.RX:
        if rx.search(p['new']) and not rx.search(p['old']):
            msgs.append('guard: ' + why)
    for m in lint.REF_RX.finditer(p['new']):
        if m.group(1) + ':' + m.group(2) not in defs:
            msgs.append('undefined label ' + m.group(0))
    print('%-9s %-34s %s' % (p['id'], f[9:], 'ok' if not msgs else '; '.join(msgs)))
    good &= not msgs

# once more, after the other units' patches: each old string still occurs exactly once
for combo, seq in (('RR29 + RR26 final', others['RR29'] + rr26), ('RR29 + RR26 final + RR41', others['RR29'] + rr26 +
                                                                    others['RR41'])):
    texts = apply({}, seq, combo)
    try:
        apply(texts, xunit, combo + ' + x')
        print('applies after %s: ok' % combo)
    except AssertionError as e:
        print('applies after %s: FAILS %s' % (combo, e)); good = False

print('new 71 text:')
print(new71)

# ---- tools on a temporary copy -------------------------------------------------------------------------------
if os.path.exists(TMP):
    shutil.rmtree(TMP)
os.makedirs(TMP)
shutil.copytree(os.path.join(P, 'chapters'), os.path.join(TMP, 'chapters'))
for f in ('assemble.py', 'lint.py', 'OUTLINE.md'):
    shutil.copy(os.path.join(P, f), os.path.join(TMP, f))
texts = apply(apply({}, others['RR29'] + rr26, 'pre'), xunit, 'x')
for f, t in texts.items():
    open(os.path.join(TMP, f), 'w', encoding='utf-8').write(t)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
    r = subprocess.run([sys.executable, '-I', os.path.join(TMP, args[0])] + args[1:], cwd=TMP, capture_output=True,
                       text=True, env=env)
    out = r.stdout.strip().split('\n')
    print('%s: exit %d; %s' % (' '.join(args), r.returncode, out[-1]))
    for ln in out[:-1]:
        print('   ', ln[:150])
    good &= r.returncode == 0
print('files patched in the copy:', sorted(texts))

if good and '--write' in sys.argv:
    json.dump(xunit, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, len(xunit), 'patches')
sys.exit(0 if good else 1)
