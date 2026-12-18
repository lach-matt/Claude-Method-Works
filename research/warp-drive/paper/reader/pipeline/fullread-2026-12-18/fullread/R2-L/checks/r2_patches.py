#!/usr/bin/env python3
"""R2-L, unit RR17: build the final patch set, check it, apply it to a scratch copy of the edition and run the
edition's own assemble --check and lint --chapters there (never on the edition itself).

Usage: python3 r2_patches.py            (writes RR17/patches.final.json, builds R2-L/tmpP-base and R2-L/tmpP-final)
Checks per patch: old occurs exactly once in its file; every resulting line touched by the replacement has at most
120 characters; every [[label]] in the new text is defined in some chapter (or exported by OUTLINE.md); no file or
program names (the lint's own scan of the patched file is the second check of this).
"""
import json, os, re, shutil, subprocess, sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
REF = json.load(open(os.path.join(S, 'RR17/patches.json'), encoding='utf-8'))
CH23 = '32-s13-gauge-potential.md'
CH37 = '46-s27-nonlinear.md'


def ref(i):
    p = dict(REF[i]); p['file'] = p['file'].split('chapters/')[-1]; return p


final = []
# RR17-M1, first entry, corrected: keep the value 1 at b_0, which Chapters 46 and 47 cite this sentence for.
assert REF[0]['old'] == "with ϑ_ℋ = 1 ([[lem:iii-d-5-1]]), (G)"
final.append({"id": "RR17-M1", "file": CH23,
              "old": "a compact neighbourhood 𝒦 of 𝗉_0 with e_Υ ≥ 0, satisfies (H1)–(H5) with ϑ_ℋ = 1 ([[lem:iii-d-5-1]]), "
                     "(G) for every α\nwith α + 2 ∈ (0, 2) ([[lem:iii-d-4-1]]: (0, 2) lies in the gap (0, ι^Υ_(s1,2)), "
                     "which is (0, 2) when",
              "new": "a compact neighbourhood 𝒦 of 𝗉_0 with e_Υ ≥ 0, satisfies (H1)–(H5) with ϑ_ℋ < 2, and ϑ_ℋ = 1 at "
                     "b_0\n([[lem:iii-d-5-1]]), (G) for every α with α + 2 ∈ (0, 2) ([[lem:iii-d-4-1]]: (0, 2) lies in "
                     "the gap\n(0, ι^Υ_(s1,2)), which is (0, 2) when"})
# RR17-M1, entries 2-6, and m1, n1 (two), n2, n3 (two): kept as they are.
for i in range(1, 12):
    final.append(ref(i))
# RR17-r2-1 (completes M1): the restatement of prop:iii-d1-4-1 in the definition of an admissible point.
final.append({"id": "RR17-r2-1", "file": CH37,
              "old": "Im σ ≥ 0, (□^Υ_b)^(σ) is invertible, as a map 𝒳_σ → 𝒴_σ when σ ≠ 0, and as a map 𝒳_0 → 𝒴_0 for every "
                     "s > 3/2 and every\nα with α + 2 ∈ (0, ι^Υ_(s1,2)) when σ = 0 (the spaces of [[sec:iii-d1-1]]); "
                     "this is the conclusion of",
              "new": "Im σ ≥ 0, (□^Υ_b)^(σ) is invertible, as a map 𝒳_σ → 𝒴_σ when σ ≠ 0, and as a map 𝒳_0 → 𝒴_0 for every "
                     "s > ½ + ϑ_ℋ,\nϑ_ℋ the horizon threshold of (□^Υ_b)^(·), and every α with α + 2 ∈ (0, ι^Υ_(s1,2)) "
                     "when σ = 0 (the spaces of\n[[sec:iii-d1-1]]); this is the conclusion of"})
# RR17-r2-2 (n): the remark after lem:iii-d-5-1 claims the value without saying where it is computed.
final.append({"id": "RR17-r2-2", "file": CH23,
              "old": "dimension 4 + 1 it is the same at γ_(Υ,H) = 0, and for this c_(Υ,H) it is exactly 3/2",
              "new": "dimension 4 + 1, at b_0, it is the same at γ_(Υ,H) = 0, and for this c_(Υ,H) it is exactly 3/2"})
# RR17-r2-3 (n): a polyhomogeneous term written as smooth.
final.append({"id": "RR17-r2-3", "file": CH23,
              "old": "ω̆′_(b_S) ∈ ρ⁵C^∞ are all O(ρ^(2+ϵ)) for some ϵ > 0, and h̆¹_b and h̆¹_(b_S) have the\nsame ρ² term.",
              "new": "ω̆′_(b_S) ∈ 𝒜^((5,0)∪(5+ℰ_ind)) are all O(ρ^(2+ϵ)) for some ϵ > 0, and h̆¹_b and\n"
                     "h̆¹_(b_S) have the same ρ² term."})

# ---------------------------------------------------------------- checks
labels = set()
for f in os.listdir(os.path.join(P, 'chapters')):
    if f.endswith('.md'):
        labels |= set(re.findall(r"\{#([a-z]+:[a-z0-9][a-z0-9_\-]*)\}", open(os.path.join(P, 'chapters', f), encoding='utf-8').read()))
outline = open(os.path.join(P, 'OUTLINE.md'), encoding='utf-8').read()
labels |= set(re.findall(r"\{#([a-z]+:[a-z0-9][a-z0-9_\-]*)\}", outline))
FORBID = re.compile(r"\.py\b|\.md\b|\.tsv\b|\.json\b|checks/|sympy|python|program|script|\bcode\b|docket|finding|repair|"
                    r"\bpass\b|seated|ledger|warp", re.I)
bad = 0
texts = {}
for p in final:
    if p['file'] not in texts:
        texts[p['file']] = open(os.path.join(P, 'chapters', p['file']), encoding='utf-8').read()
    t = texts[p['file']]
    n = t.count(p['old'])
    i = t.find(p['old']); a = t.rfind('\n', 0, i) + 1; j = i + len(p['old']); b = t.find('\n', j)
    seg = t[a:i] + p['new'] + t[j:b]
    longest = max(len(l) for l in seg.split('\n'))
    refs = re.findall(r"\[\[([a-z]+:[a-z0-9][a-z0-9_\-]*)\]\]", p['new'])
    unres = [r for r in refs if r not in labels]
    forb = FORBID.findall(p['new'])
    ok = n == 1 and longest <= 120 and not unres and not forb
    bad += not ok
    print(f"{p['id']:10} {p['file']:28} occ={n} longest={longest:3d} refs={len(refs)} unresolved={unres} "
          f"forbidden={forb} {'OK' if ok else 'BAD'}")
print(f"{len(final)} patches, {bad} bad")

json.dump(final, open(os.path.join(S, 'RR17/patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- scratch copies, assemble --check, lint --chapters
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
        assert t.count(p['old']) == 1, p['id']
        open(fn, 'w', encoding='utf-8').write(t.replace(p['old'], p['new'], 1))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    out = {}
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        r = subprocess.run([sys.executable, '-I', '-B'] + args, cwd=dst, capture_output=True, text=True, env=env)
        out[args[0]] = (r.returncode, r.stdout + r.stderr)
    return out


R = os.path.join(S, 'R2-L')
for name, ps in (('tmpP-base', []), ('tmpP-final', final)):
    out = build(os.path.join(R, name), ps)
    for k, (rc, txt) in out.items():
        lines = txt.strip().split('\n')
        print(f"[{name}] {k}: exit {rc}; {len(lines)} line(s) of output; last: {lines[-1][:150]}")
        hits = [l for l in lines if '32-s13' in l or '46-s27' in l]
        for l in hits[:20]:
            print('   ', l[:200])
