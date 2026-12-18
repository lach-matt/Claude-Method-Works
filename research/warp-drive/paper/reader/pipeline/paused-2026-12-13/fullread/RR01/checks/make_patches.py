"""Write patches.json for unit RR01 and check it: each old string occurs exactly once in its file, and every line of
the patched file that the patch touches is at most 120 characters. Run from anywhere; reads the chapters read-only."""
import json, os, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
patches = [
    # RR01-m1: theorem item 6 states the margin of the cited proposition
    {"id": "RR01-m1", "file": "03-theorems.md",
     "old": "columns that reach across it, the spheres with r ≤ √μ(v) − C λ being trapped and those with r ≥ √μ(v) + C λ\n"
            "   untrapped: no inner zero, and the zero converges to √μ at O(λ) ([[prop:one-zero]]).",
     "new": "columns with √μ(v) ≤ v − τ0 − δ1, δ1 > 0 as in [[prop:one-zero]], the spheres with r ≤ √μ(v) − C λ being\n"
            "   trapped and those with r ≥ √μ(v) + C λ untrapped: no inner zero, and the zero converges to √μ at O(λ)\n"
            "   ([[prop:one-zero]])."},
    # RR01-n1: the domain threshold min(1, δ0)/10 takes the name λ_Ω that thm:main already gives it
    {"id": "RR01-n1", "file": "05-inequalities.md",
     "old": "    0 < λ ≤ λ1 := min(1, δ0)/10. ",
     "new": "    0 < λ ≤ λ_Ω := min(1, δ0)/10."},
    {"id": "RR01-n1", "file": "05-inequalities.md",
     "old": "2λ1/a] (angularly).",
     "new": "2λ_Ω/a] (angularly)."},
    {"id": "RR01-n1", "file": "05-inequalities.md",
     "old": "λ/(b − a) ≤ λ1/(1 + δ0) ≤ 1/20",
     "new": "λ/(b − a) ≤ λ_Ω/(1 + δ0) ≤ 1/20"},
    {"id": "RR01-n1", "file": "05-inequalities.md",
     "old": "ones are at least 1 − 2λ1/(1/3) ≥ 1 − 3/5 = 2/5, and at most 1 + 2λ1/a.",
     "new": "ones are at least 1 − 2λ_Ω/(1/3) ≥ 1 − 3/5 = 2/5, and at most 1 + 2λ_Ω/a."},
    {"id": "RR01-n1", "file": "06-uniform-existence.md",
     "old": "and 0 < λ ≤ λ1\n:= min(1, δ0)/10 ([[eq:lambda-one]])",
     "new": "and 0 < λ ≤ λ_Ω\n:= min(1, δ0)/10 ([[eq:lambda-one]])"},
    # outside the unit's line ranges: the same symbol, defined by eq:lambda-one
    {"id": "RR01-n1", "file": "09-past-construction.md",
     "old": "and 0 < λ ≤ min(λ1, d0/20) with\nλ1 := min(1, δ0)/10 as in [[eq:lambda-one]].",
     "new": "and 0 < λ ≤ min(λ_Ω, d0/20) with\nλ_Ω := min(1, δ0)/10 as in [[eq:lambda-one]]."},
    {"id": "RR01-n1", "file": "09-past-construction.md",
     "old": "for 0 < λ ≤ min(λ1, d0/20), with constants independent of τ,",
     "new": "for 0 < λ ≤ min(λ_Ω, d0/20), with constants independent of τ,"},
    {"id": "RR01-n1", "file": "85-equality-edge.md",
     "old": "(c) λ_P is the least of λ1 and d0/20",
     "new": "(c) λ_P is the least of λ_Ω and d0/20"},
    {"id": "RR01-n1", "file": "85-equality-edge.md",
     "old": "hold for every λ ≤ min(λ1, d0/20). ∎",
     "new": "hold for every λ ≤ min(λ_Ω, d0/20). ∎"},
]
ok = True
texts = {}
for p in patches:
    t = texts.get(p['file']) or open(os.path.join(P, p['file']), encoding='utf-8').read()
    cnt = t.count(p['old'])
    if cnt != 1:
        print('NOT UNIQUE', p['file'], cnt, repr(p['old'][:60])); ok = False; continue
    i = t.index(p['old'])
    t = t.replace(p['old'], p['new'])
    texts[p['file']] = t
    a = t.rfind('\n', 0, i) + 1
    b = t.find('\n', i + len(p['new']))
    for ln in t[a:b].split('\n'):
        if len(ln) > 120:
            print('LINE TOO LONG', p['file'], len(ln), ln); ok = False
json.dump(patches, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('patches written:', len(patches), 'checks', 'OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
