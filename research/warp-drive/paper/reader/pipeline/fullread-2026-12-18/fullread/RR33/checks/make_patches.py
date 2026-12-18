"""Write patches.json for RR33 and check it: each old occurs exactly once in the chapter, new lines <= 120 chars,
and the lines of the patched file containing the new text stay <= 121 chars."""
import json, sys, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
F = '47-s28-gluing.md'
patches = [
    {"id": "RR33-m1", "file": F,
     "old": "the momentum −𝔔_(e_l)/16π, as −2(K − (tr K)δ) is −2 times the momentum density, and similarly for the others.",
     "new": "the momentum 𝔔_(e_l)/16π, as ρ and J, with K as in [[eq:v-0-2]], are 16π times the energy and momentum\n"
            "densities, and similarly for the others."},
    {"id": "RR33-m1", "file": F,
     "old": "So a₁₁ = −6π²m; in ADM units the momentum per unit rapidity is the energy.",
     "new": "So a₁₁ = −6π²m; in ADM units the momentum is −w times the energy to first order,\n"
            "the black hole moving with velocity −(tanh|w|)w/|w|."},
    {"id": "RR33-m1", "file": F,
     "old": "c_J = −4π²m; in ADM units the angular momentum is (πm/4)A_ab, two thirds of the mass per unit spin.",
     "new": "c_J = −4π²m; in ADM units the angular momentum 𝔔_(e_ab)/16π is −(πm/4)A_ab, two thirds of the mass per unit\n"
            "spin in size."},
    {"id": "RR33-m1", "file": F,
     "old": "per unit rapidity equal to the energy, angular momentum πm/4 per unit spin, centre of mass shifted by the translation.",
     "new": "−w times the energy, angular momentum πm/4 per unit spin in size, centre of mass at −c, to first order in (A, w, c)."},
]
text = open(P + F, encoding='utf-8').read()
ok = True
for p in patches:
    c = text.count(p['old'])
    if c != 1:
        print('OLD COUNT', c, p['old'][:60]); ok = False
    for ln in p['new'].split('\n'):
        if len(ln) > 120:
            print('NEW LINE TOO LONG', len(ln), ln); ok = False
new = text
for p in patches:
    new = new.replace(p['old'], p['new'], 1)
for i, ln in enumerate(new.split('\n'), 1):
    if len(ln) > 121:
        print('PATCHED FILE LINE TOO LONG', i, len(ln), ln); ok = False
print('patches ok:', ok)
if ok:
    json.dump(patches, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', os.path.normpath(out))
    for p in patches:
        k = new.find(p['new'])
        a = new.rfind('\n', 0, k) + 1
        b = new.find('\n', k + len(p['new']))
        print('----'); print(new[a:b])
