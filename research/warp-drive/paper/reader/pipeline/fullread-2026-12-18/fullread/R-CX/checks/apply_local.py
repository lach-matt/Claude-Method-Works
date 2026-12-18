"""R-CX local copy of merge/apply_all.py (only change: --override UNIT=PATH, and the work directory must lie
under fullread/R-CX). Apply every final patch of the full re-read to a copy of chapters/, in a fixed order, and report.

Order: (1) whole-file copies (front-c, ref-r) replace the chapter; (2) per unit, patches.final.json if a
second reader produced one, else patches.json; (3) extra patch lists named on the command line.
A patch whose old string does not occur exactly once at its turn is NOT applied; it is reported as
CONFLICT with the count, so a human merges it. Nothing in the repository is written.
Usage: apply_all.py WORKDIR [--skip ID ...] [--only-units RR01,RR02] [--extra file.json ...]
"""
import json, os, sys, shutil, hashlib
S = '/tmp/claude-0/s/973586964190/scratchpad'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
args = sys.argv[1:]
work = args.pop(0)
skip, extra, only = set(), [], None
CLI_OV = {}
while args:
    a = args.pop(0)
    if a == '--skip': skip.add(args.pop(0))
    elif a == '--extra': extra.append(args.pop(0))
    elif a == '--only-units': only = set(args.pop(0).split(','))
    elif a == '--override': k, v = args.pop(0).split('=', 1); CLI_OV[k] = v
    else: sys.exit('unknown arg ' + a)
assert os.path.abspath(work).startswith(S + '/fullread/R-CX/'), 'work dir must lie under fullread/R-CX'
if os.path.exists(work): shutil.rmtree(work)
shutil.copytree(P, work)
WHOLE = [(S + '/pubaudit/front-c', None), (S + '/pubaudit/ref-r', None)]
log = []
for d, _ in WHOLE:
    for f in sorted(os.listdir(d)):
        if f.endswith('.md') and os.path.exists(os.path.join(P, f)):
            shutil.copy(os.path.join(d, f), os.path.join(work, f))
            log.append(('WHOLE', os.path.basename(d), f, 'copied'))
# unit -> a later reader's final list, which replaces the unit's own (merge/OVERRIDES.tsv: unit<TAB>path)
OVERRIDES = {}
if os.path.exists(S + '/merge/OVERRIDES.tsv'):
    for l in open(S + '/merge/OVERRIDES.tsv'):
        if l.strip() and not l.startswith('#'): k, v = l.rstrip('\n').split('\t')[:2]; OVERRIDES[k] = v
OVERRIDES.update(CLI_OV)
lists = []
fr = S + '/fullread'
for u in sorted(os.listdir(fr)):
    if not u.startswith('RR') or (only and u not in only): continue
    ov = OVERRIDES.get(u)
    if ov and os.path.exists(ov): lists.append((u, ov)); continue
    for name in ('patches.final.json', 'patches.json'):
        j = os.path.join(fr, u, name)
        if os.path.exists(j): lists.append((u, j)); break
lists += [('extra', e) for e in extra]
napplied = nconf = 0
for u, j in lists:
    for p in json.load(open(j)):
        pid = p.get('id', '?')
        if pid in skip:
            log.append(('SKIP', u, pid, p['file'])); continue
        f = os.path.basename(p['file'])  # chapters are flat files; a patch may name chapters/X or a corrected copy's path
        path = os.path.join(work, f)
        t = open(path, encoding='utf-8').read()
        n = t.count(p['old'])
        if n != 1:
            nconf += 1; log.append(('CONFLICT', u, pid, f'{f} occ={n}')); continue
        open(path, 'w', encoding='utf-8').write(t.replace(p['old'], p['new']))
        napplied += 1; log.append(('APPLIED', u, pid, f))
for r in log: print('\t'.join(r))
long = []
for f in sorted(os.listdir(work)):
    if not f.endswith('.md'): continue
    a = open(os.path.join(P, f), encoding='utf-8').read().split('\n')
    b = open(os.path.join(work, f), encoding='utf-8').read().split('\n')
    sa = set(a)
    long += [(f, i + 1, len(l)) for i, l in enumerate(b) if len(l) > 120 and l not in sa]
print(f'# {len(lists)} lists, {napplied} applied, {nconf} conflicts, {len(skip)} skipped ids; new lines >120: {long}')
