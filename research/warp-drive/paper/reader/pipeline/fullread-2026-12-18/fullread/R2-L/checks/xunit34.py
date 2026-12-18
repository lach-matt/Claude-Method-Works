#!/usr/bin/env python3
"""R2-L, cross-unit item on cor:iii-f2-1-2 (Ch 25): build R2-L/xunit-34.json, check it, and run the edition's own
assemble --check and lint --chapters on scratch copies (never on the edition itself).

Checks per patch: old occurs exactly once in its file; its span overlaps no old span of RR17/patches.final.json,
RR20 and RR21 (patches.json / patches.final.json where present); every resulting line touched has at most 120
characters and no wrapped line of the new text starts with "|"; every [[label]] resolves; no file or program names.
Scratch copies: tmpP-x34 (RR17 final + these) and tmpP-x34all (RR17 final + RR20 + RR21 + these).
"""
import json, os, re, shutil, subprocess, sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
R = os.path.join(S, 'R2-L')
CH25 = '34-s15-linearised.md'

mine = [
    {"id": "RR17-x1", "file": CH25,
     "old": "For b near b_0 and the parameters of\n[[sec:iii-f1-1]], L_b^(·) satisfies, with (Dyn), the hypotheses "
            "(H1)–(H5) of [[sec:i-a-1]], with ϑ_ℋ < ϑ_L + δ, and",
     "new": "Let δ > 0. For b in a neighbourhood\nof b_0 that depends on δ, and the parameters of [[sec:iii-f1-1]], "
            "L_b^(·) satisfies, with (Dyn), the\nhypotheses (H1)–(H5) of [[sec:i-a-1]], with ϑ_ℋ < ϑ_L + δ, and"},
    {"id": "RR17-x1", "file": CH25,
     "old": "Hence, for\ns > ½ + ϑ_L and admissible orders: L_b^(σ)",
     "new": "Hence, for\ns > ½ + ϑ_L, with δ < s − ½ − ϑ_L, so that the neighbourhood depends on s, and admissible "
            "orders:\nL_b^(σ)"},
]


def load(path):
    if os.path.exists(path):
        return [dict(p, file=p['file'].split('chapters/')[-1].split('/')[-1]) for p in json.load(open(path, encoding='utf-8'))]
    return []


others = {}
for u, names in (('RR17', ['patches.final.json']), ('RR20', ['patches.json', 'patches.final.json']),
                 ('RR21', ['patches.json', 'patches.final.json'])):
    for n in names:
        ps = load(os.path.join(S, u, n))
        if ps:
            others[f'{u}/{n}'] = ps

labels = set()
for f in os.listdir(os.path.join(P, 'chapters')):
    if f.endswith('.md'):
        labels |= set(re.findall(r"\{#([a-z]+:[a-z0-9][a-z0-9_\-]*)\}",
                                 open(os.path.join(P, 'chapters', f), encoding='utf-8').read()))
labels |= set(re.findall(r"\{#([a-z]+:[a-z0-9][a-z0-9_\-]*)\}", open(os.path.join(P, 'OUTLINE.md'), encoding='utf-8').read()))
FORBID = re.compile(r"\.py\b|\.md\b|\.tsv\b|\.json\b|checks/|sympy|python|program|script|\bcode\b|docket|finding|repair|"
                    r"\bpass\b|seated|ledger|warp", re.I)


def text(f):
    return open(os.path.join(P, 'chapters', f), encoding='utf-8').read()


bad = 0
for p in mine:
    t = text(p['file'])
    n = t.count(p['old'])
    i = t.find(p['old']); j = i + len(p['old'])
    a = t.rfind('\n', 0, i) + 1; b = t.find('\n', j)
    seg = t[a:i] + p['new'] + t[j:b]
    longest = max(len(l) for l in seg.split('\n'))
    pipe = [l for l in p['new'].split('\n')[1:] if l.startswith('|')]
    refs = re.findall(r"\[\[([a-z]+:[a-z0-9][a-z0-9_\-]*)\]\]", p['new'])
    unres = [r for r in refs if r not in labels]
    forb = FORBID.findall(p['new'])
    overl = []
    for src, ps in others.items():
        for q in ps:
            if q['file'] != p['file']:
                continue
            k = t.find(q['old'])
            if k < 0:
                continue
            if k < j and i < k + len(q['old']):
                overl.append(f"{src}:{q['id']}")
    # mine must not overlap each other either
    for q in mine:
        if q is p or q['file'] != p['file']:
            continue
        k = t.find(q['old'])
        if k < j and i < k + len(q['old']):
            overl.append(f"self:{q['id']}")
    ok = n == 1 and longest <= 120 and not pipe and not unres and not forb and not overl
    bad += not ok
    print(f"{p['id']:8} {p['file']:22} occ={n} span={i}-{j} longest={longest:3d} pipe={len(pipe)} refs={len(refs)} "
          f"unresolved={unres} forbidden={forb} overlaps={overl} {'OK' if ok else 'BAD'}")
print(f"{len(mine)} patches, {bad} bad; compared against {', '.join(f'{k} ({len(v)})' for k, v in others.items())}")

json.dump(mine, open(os.path.join(R, 'xunit-34.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def build(dst, patches):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)
    for f in ('assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md'):
        shutil.copy(os.path.join(P, f), dst)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(dst, 'chapters'))
    for p in patches:
        fn = os.path.join(dst, 'chapters', p['file'])
        t = open(fn, encoding='utf-8').read()
        assert t.count(p['old']) == 1, (p['id'], t.count(p['old']))
        open(fn, 'w', encoding='utf-8').write(t.replace(p['old'], p['new'], 1))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    out = {}
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        r = subprocess.run([sys.executable, '-I', '-B'] + args, cwd=dst, capture_output=True, text=True, env=env)
        out[args[0]] = (r.returncode, r.stdout + r.stderr)
    return out


allp = others.get('RR17/patches.final.json', [])
rest = [q for k, v in others.items() if not k.startswith('RR17') for q in v]
for name, ps in (('tmpP-x34', allp + mine), ('tmpP-x34all', allp + rest + mine)):
    out = build(os.path.join(R, name), ps)
    for k, (rc, txt) in out.items():
        lines = txt.strip().split('\n')
        print(f"[{name}, {len(ps)} patches] {k}: exit {rc}; last: {lines[-1][:150]}")
        for l in [l for l in lines if '34-s15' in l][:20]:
            print('   ', l[:200])
