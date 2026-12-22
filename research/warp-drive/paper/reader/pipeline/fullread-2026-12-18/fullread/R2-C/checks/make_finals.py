#!/usr/bin/env python3
"""R2-C: write the final patch sets for RR07 and RR06 into a staging directory (default R2-C/work/),
from the referees' patches.json plus the second reader's own entries. File fields are normalised to bare chapter
names. Prints each entry's new lines with their character counts.
usage: make_finals.py [OUTDIR]"""
import json, os, sys

S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(S, 'R2-C', 'work')
os.makedirs(out, exist_ok=True)


def norm(p):
    q = dict(p)
    if q['file'].startswith('chapters/'):
        q['file'] = q['file'][len('chapters/'):]
    return {'id': q['id'], 'file': q['file'], 'old': q['old'], 'new': q['new']}


F7 = '23-s04-compactified.md'
rr07 = [norm(p) for p in json.load(open(os.path.join(S, 'RR07', 'patches.json'), encoding='utf-8'))]
rr07 += [
    {'id': 'RR07-r2-1', 'file': F7,
     'old': 'the converse inequality follows by applying (S9) to the minimal extension. ∎',
     'new': 'the converse inequality follows by applying (S9) to the minimal extension. Both maps are onto. In the\n'
            'supported case, ℱ⁻¹g for g in the target is supported in ℝ × Ω̄, as it pairs to 0 with every test function\n'
            'supported off ℝ × Ω̄. In the extendible case, for f in the target put λ(v) := (2π)⁻¹∫ ⟨v̂(σ), f(σ)⟩ dσ,\n'
            'v ∈ C_c^∞(ℝ × Ω), each f(σ) paired through its minimal extension; as v̂(σ) ∈ C_c^∞(Ω), the first bound of\n'
            '[[lem:ii-a-7-3]] (1) at each σ, the Cauchy–Schwarz inequality and (S9) for −𝗌 give |λ(v)| ≤ C‖f‖‖v‖_(H^(−𝗌)).\n'
            'Extended to H^(−𝗌)_𝒱(ℝ × X) with the same norm, λ is ⟨·, ũ⟩ for some ũ ∈ H^𝗌_𝒱(ℝ × X) with ‖ũ‖ ≤ C‖f‖\n'
            '([[lem:ii-a-7-1]] (2), without parameter). By Plancherel, ∫ ⟨v̂(σ), (ℱũ)(σ) − f(σ)⟩ dσ = 0 for all such v;\n'
            'testing with v = φ(t)ψ(x) gives (ℱũ)(σ) = f(σ) on Ω for almost every σ, so u := ũ|_(ℝ×Ω) has û = f. ∎'},
    {'id': 'RR07-r2-2', 'file': F7,
     'old': 'equal 1 near ∂Ω, with\nsupp ψ′ in the interior of {ψ = 1}.',
     'new': 'equal 1 near ∂Ω, with\nsupp ψ in the union of the patches chosen below and supp ψ′ in the interior of {ψ = 1}.'},
]
rr06 = [norm(p) for p in json.load(open(os.path.join(S, 'RR06', 'patches.json'), encoding='utf-8'))]

for name, ps in (('RR07', rr07), ('RR06', rr06)):
    path = os.path.join(out, name + '.patches.final.json')
    json.dump(ps, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', path, len(ps), 'entries')
    for p in ps:
        for ln in p['new'].split('\n'):
            print(f"  {p['id']:10} {len(ln):4d} {ln}")
