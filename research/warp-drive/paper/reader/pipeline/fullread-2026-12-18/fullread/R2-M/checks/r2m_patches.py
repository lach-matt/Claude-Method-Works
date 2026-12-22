#!/usr/bin/env python3
"""R2-M (second reader of RR26): validate RR26's patches.json, build patches.final.json, and test both on
temporary copies of the reader's edition (never on the repository).

Per patch: the file exists; old occurs exactly once in the chapter as read and once in the text patched so far;
no two old strings overlap; every line the new text touches has at most 120 characters; the new text has no hit
of the house guard's forbidden patterns (taken from the edition's own lint, loaded by path); every [[kind:key]]
in the new text is defined in the chapters or exported by the outline.
Then: copy chapters/, assemble.py, lint.py and OUTLINE.md to a baseline and a patched directory under
R2-M/tmp/, run "assemble.py --check" and "lint.py --chapters" in both, and compare the hit lists.
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
REF = os.path.join(S, 'RR26', 'patches.json')
FINAL = os.path.join(S, 'RR26', 'patches.final.json')
TMP = os.path.join(S, 'R2-M', 'tmp')

spec = importlib.util.spec_from_file_location('lint_mod', os.path.join(P, 'lint.py'))
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)

# labels defined in the chapters and exported by the outline
defs = set()
for f in os.listdir(os.path.join(P, 'chapters')):
    if f.endswith('.md'):
        for m in lint.DEF_RX.finditer(open(os.path.join(P, 'chapters', f), encoding='utf-8').read()):
            defs.add(m.group(1) + ':' + m.group(2))
otext = open(os.path.join(P, 'OUTLINE.md'), encoding='utf-8').read()
defs |= {m.group(1) + ':' + m.group(2) for m in lint.DEF_RX.finditer(otext)}


def validate(patches, tag):
    good = True
    texts, origs, spans = {}, {}, {}
    for k, p in enumerate(patches):
        fn = os.path.join(P, p['file'])
        if not os.path.isfile(fn):
            print(tag, k, p['id'], 'NO FILE', p['file']); good = False; continue
        if fn not in texts:
            texts[fn] = origs[fn] = open(fn, encoding='utf-8').read()
            spans[fn] = []
        old, new = p['old'], p['new']
        n0, n1 = origs[fn].count(old), texts[fn].count(old)
        if n0 != 1 or n1 != 1:
            print(tag, k, p['id'], 'OLD NOT UNIQUE', n0, n1, repr(old[:60])); good = False; continue
        i = origs[fn].index(old)
        for a, b in spans[fn]:
            if not (i + len(old) <= a or b <= i):
                print(tag, k, p['id'], 'OVERLAP'); good = False
        spans[fn].append((i, i + len(old)))
        t = texts[fn]
        j = t.index(old)
        t = t[:j] + new + t[j + len(old):]
        texts[fn] = t
        ls = t.rfind('\n', 0, j) + 1
        le = t.find('\n', j + len(new))
        for line in t[ls:le].split('\n'):
            if len(line) > 120:
                print(tag, k, p['id'], 'LINE > 120:', len(line)); good = False
        for rx, why in lint.RX:
            mo, mn = rx.search(old), rx.search(new)
            if mn and not mo:
                print(tag, k, p['id'], 'GUARD HIT in new text:', why, repr(mn.group(0))); good = False
        for m in lint.REF_RX.finditer(new):
            key = m.group(1) + ':' + m.group(2)
            if key not in defs:
                print(tag, k, p['id'], 'UNDEFINED LABEL', key); good = False
    print('%s: %d patches, %s' % (tag, len(patches), 'all checks pass' if good else 'PROBLEMS'))
    return good, texts


def run_tools(root, texts=None):
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(root, 'chapters'))
    for f in ('assemble.py', 'lint.py', 'OUTLINE.md'):
        shutil.copy(os.path.join(P, f), os.path.join(root, f))
    for fn, t in (texts or {}).items():
        dst = os.path.join(root, 'chapters', os.path.basename(fn))
        open(dst, 'w', encoding='utf-8').write(t)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    out = {}
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        r = subprocess.run([sys.executable, '-I', os.path.join(root, args[0])] + args[1:], cwd=root,
                           capture_output=True, text=True, env=env)
        out[args[0]] = (r.returncode, r.stdout.strip().split('\n'))
        print('  %s %s: exit %d; last line: %s' % (os.path.basename(root), ' '.join(args), r.returncode,
                                                   out[args[0]][1][-1]))
    return out


ref = json.load(open(REF, encoding='utf-8'))
ok_ref, texts_ref = validate(ref, 'RR26 patches.json')

# ---- the final set -------------------------------------------------------------------------------------------
final = [dict(p) for p in ref]
# RR26-M1, last patch: Hin26's range is alpha_K - 2 < eps_K with eps_K < eps_ind (39-s20:1280, and [Hin26,
# Proposition 11.34]); say only what differs, the gain.
k10 = [k for k, p in enumerate(final) if p['old'] == 'The range α_K − 2 < ε_ind is that of [Hin26].']
assert len(k10) == 1
final[k10[0]]['new'] = ('The range α_K − 2 < ε_Υ is set by\n'
                        'the gain ε_Υ at tf of [[prop:iii-g4-5-1]]; the gain of [Hin26, Proposition 9.35] is ε_ind.')
# own finding RR26-r2-1 (n): the cap 5/2 is also used in Step 3.5 ("α_K − 2 < 1/2 < 1 − 2ε").
final.append({'id': 'RR26-r2-1', 'file': 'chapters/39-s20-boost.md',
              'old': 'The cap 5/2 here is used only in Steps 1–2, through',
              'new': 'The cap 5/2 here is used in Steps 1–2, through'})
ok_fin, texts_fin = validate(final, 'patches.final.json')

print('tools on copies:')
base = run_tools(os.path.join(TMP, 'base'))
pr = run_tools(os.path.join(TMP, 'patched-ref'), texts_ref)
pf = run_tools(os.path.join(TMP, 'patched-final'), texts_fin)
for name, o in (('patched-ref', pr), ('patched-final', pf)):
    for tool in o:
        new_hits = sorted(set(o[tool][1][:-1]) - set(base[tool][1][:-1]))
        gone = sorted(set(base[tool][1][:-1]) - set(o[tool][1][:-1]))
        print('  %s %s: %d new hit(s), %d removed' % (name, tool, len(new_hits), len(gone)))
        for h in new_hits:
            print('    NEW', h)

# what is left of eps_ind in the chapter after the final set
t = texts_fin[os.path.join(P, 'chapters/39-s20-boost.md')]
print('eps_ind left at lines:', [n + 1 for n, l in enumerate(t.split('\n')) if 'ε_ind' in l])
print('eps_Υ now at lines:', [n + 1 for n, l in enumerate(t.split('\n')) if 'ε_Υ' in l])

if ok_fin and '--write' in sys.argv:
    json.dump(final, open(FINAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', FINAL, len(final), 'entries')
sys.exit(0 if (ok_ref and ok_fin) else 1)
