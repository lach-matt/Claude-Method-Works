"""Overlap check for the C-W12 confirming read.

Reads the repository chapters read-only, the pubaudit/front-c corrected copy of 27-s08,
the final repair sets, and every other unit's patch file naming 20-s01, 21-s02 or 27-s08.
Reports, for each foreign patch, whether its old string occurs in the base text, whether
its span intersects the span of any repair patch, and whether the two sets commute.
Usage: python3 overlap.py OURSET.json   (the second set; RR12's final set is applied first)
"""
import json, sys, os
SP = '/tmp/claude-0/s/973586964190/scratchpad'
REPO = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
FILES = ['20-s01-spectral-bounded.md', '21-s02-spectral-high.md', '27-s08-iota-normal.md']
RR12 = SP + '/fullread/RR12/patches.final.json'
OURS = sys.argv[1] if len(sys.argv) > 1 else SP + '/fullread/R-W-RR12/patches.final.json'
FOREIGN = [SP + '/fullread/RR04/patches.json', SP + '/fullread/RR05/patches.json',
           SP + '/fullread/RR05/patches.final.json']

def load(f):
    d = json.load(open(f))
    out = []
    for p in d:
        fl = os.path.basename(p['file'])
        if fl in FILES:
            out.append(dict(id=p.get('id'), file=fl, old=p['old'], new=p['new'], src=f))
    return out

def apply(texts, patches, strict=True):
    t = dict(texts)
    bad = []
    for p in patches:
        n = t[p['file']].count(p['old'])
        if n != 1:
            bad.append((p['id'], p['file'], n))
            if strict:
                continue
        t[p['file']] = t[p['file']].replace(p['old'], p['new'], 1)
    return t, bad

def spans(text, patches, fname):
    s = []
    for p in patches:
        if p['file'] != fname:
            continue
        i = text.find(p['old'])
        if i >= 0 and text.count(p['old']) == 1:
            s.append((i, i + len(p['old']), p['id']))
    return s

base = {f: open(os.path.join(REPO, f), encoding='utf-8').read() for f in FILES}
frontc = dict(base)
frontc['27-s08-iota-normal.md'] = open(SP + '/pubaudit/front-c/27-s08-iota-normal.md', encoding='utf-8').read()
rr12 = load(RR12)
ours = load(OURS)
foreign = []
for f in FOREIGN:
    foreign += load(f)

ok = True
for label, start in (('repo', base), ('front-c', frontc)):
    t1, bad1 = apply(start, rr12)
    t2, bad2 = apply(t1, ours)
    print(f'[{label}] RR12 set: {len(rr12)} patches, failures {bad1}')
    print(f'[{label}] second set: {len(ours)} patches, failures {bad2}')
    ok &= not bad1 and not bad2

# foreign patches: are they already in the repo, or pending?
print()
for p in foreign:
    nb = base[p['file']].count(p['old'])
    nn = base[p['file']].count(p['new']) if p['new'] else 0
    state = 'pending' if nb == 1 else ('applied' if nn >= 1 else f'old occurs {nb}x, new {nn}x')
    p['state'] = state
    print(f"{os.path.relpath(p['src'], SP)} {p['id']} {p['file']}: {state}")

# span intersections in the post-RR12 text (our second set is defined there)
print()
t1, _ = apply(base, rr12)
inter = []
for f in FILES:
    ourspans = spans(base[f], rr12, f) + spans(t1[f], ours, f)
    for p in foreign:
        if p['file'] != f or p['state'] != 'pending':
            continue
        for tx in (base[f], t1[f]):
            i = tx.find(p['old'])
            if i < 0:
                inter.append((p['id'], 'old destroyed by RR12'))
                continue
            for a, b, pid in ourspans:
                if i < b and a < i + len(p['old']):
                    inter.append((p['id'], pid))
print('span intersections with pending foreign patches:', sorted(set(inter)) or 'none')
ok &= not inter

# commutation: foreign pending first, then ours; and ours first, then foreign
pend = [p for p in foreign if p['state'] == 'pending']
# keep only the final RR05 set when both are present
ids_final = {p['id'] for p in pend if p['src'].endswith('RR05/patches.final.json')}
pend = [p for p in pend if not (p['src'].endswith('RR05/patches.json') and ids_final)]
tA, badA = apply(base, pend)
tA, badA2 = apply(tA, rr12)
tA, badA3 = apply(tA, ours)
tB, badB = apply(base, rr12)
tB, badB2 = apply(tB, ours)
tB, badB3 = apply(tB, pend)
print('foreign-then-ours failures:', badA, badA2, badA3)
print('ours-then-foreign failures:', badB, badB2, badB3)
same = all(tA[f] == tB[f] for f in FILES)
print('both orders give the same text:', same)
ok &= not (badA2 or badA3 or badB3) and same

# negative control: a fabricated foreign patch that overlaps the first of our patches is detected
neg = dict(ours[0]); neg['id'] = 'NEG'; neg['old'] = ours[0]['old'][:40]
tN, _ = apply(base, rr12)
hit = any(neg['old'] in tN[neg['file']][a:b] for a, b, _ in spans(tN[neg['file']], ours, neg['file']))
print('negative control (overlapping fabricated patch detected):', hit)
ok &= hit
print('RESULT', 'OK' if ok else 'PROBLEM')
