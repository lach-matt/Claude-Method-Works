"""Build RR31/patches.final.json from the referee's patches.json: m1 (both entries) and m2 corrected, n1 kept.

Usage: python3 -I r2_build_final.py <referee patches.json> <out patches.final.json>
"""
import json
import sys

src, out = sys.argv[1], sys.argv[2]
ref = json.load(open(src, encoding='utf-8'))
assert [e['id'] for e in ref] == ['RR31-m1', 'RR31-m1', 'RR31-m2', 'RR31-n1'], [e['id'] for e in ref]

M1A = "\n".join([
    "Summing over j, the last sum is absorbed for c small. This gives [[eq:iv-3-2]] at k + 1.",
    "",
    "*Every c < c_♯.* The absorptions ask c ≤ c_k, with c_k > 0 depending on k, α₀ and α_I (at k = 0 through",
    "the constant of the bulk term). For c_k < c < c_♯, solve first on Ω ∩ {x_I > c_k/2}, which lies away from ℐ⁺:",
    "its part where ρ is small, depending on c_k, lies in a set {τ ≤ 1 − δ}, δ depending on c_k, where",
    "[[prop:iv-4-1]] applies, its absorptions using the weight e^(−Λτ) and no smallness of x_I; the rest of it is",
    "compact, where the standard energy estimate applies; glued as in [[rem:iv-4-2]], these give the estimate with",
    "H^(k+1)_b on the left. Then solve on Ω ∩ {x_I < c_k} by the case c ≤ c_k, with Σ_in replaced by",
    "(Σ_in ∩ {x_I < c_k}) ∪ (Ω ∩ x_I⁻¹(c_k)), spacelike by [[eq:iv-3-1]], the data there entering as sources as in",
    "[[rem:iv-4-2]]; on the overlap the weights are equivalent. This gives [[eq:iv-3-2]] for every c < c_♯, with C",
    "depending on c. The statement on",
    "{x_I ≥ c/2} holds as 𝒱_(e,b) = 𝒱_b there, so [[eq:iv-3-2]] gives one b-derivative more. ∎",
])

M1B = "\n".join([
    "[[eq:iv1-2-1]] when Ω ⊂ {x_I < c_m}, c_m > 0 depending on m, k, α₀ and α_I. For a general Ω of [[sec:iv-3]],",
    "the estimate near the interior of I₀ for the system, in the tame form of the proof of [[lem:iv2-2-2]], the",
    "estimate on compact sets and the gluing of [[rem:iv-4-2]] give it on Ω ∩ {x_I > c_m/2}, and the case above gives",
    "it on Ω ∩ {x_I < c_m}, as in the part *Every c < c_♯* of the proof of [[prop:iv-3-1]], with C depending also on",
    "c. At m = 3 the constant depends on ‖h‖_(H⁸) ([Hin23a, (3.54)]). ∎",
])

M2 = "\n".join([
    "α′ ∉ 3/2 + σ_Υ and α′ ∉ Re π₁ℰ₀. If α′ = ℓ_I, the first holds by the hypotheses, but the second is not among",
    "them: if ℓ_I ∈ Re π₁ℰ₀, run Step 2 with ℓ_I + δ in place of ℓ_I, δ > 0 so small that ℓ_I + δ still satisfies",
    "the strict hypotheses on ℓ_I, avoids 3/2 + σ_Υ and Re π₁ℰ₀, and leaves no integer in",
    "(4(ℓ_I − ℓ^♭_I) + 1, 4(ℓ_I + δ − ℓ^♭_I) + 1); the class at the weight ℓ_I + δ lies in that at ℓ_I",
    "([[def:s11-b-analysis]] (5): its terms with real part in (ℓ_I, ℓ_I + δ] lie in the remainder at ℓ_I), and the",
    "count of repetitions below holds as stated, with ℓ_I + δ reached in place of ℓ_I. So",
])

final = [
    {'id': 'RR31-m1', 'file': ref[0]['file'], 'old': ref[0]['old'], 'new': M1A},
    {'id': 'RR31-m1', 'file': ref[1]['file'], 'old': ref[1]['old'], 'new': M1B},
    {'id': 'RR31-m2', 'file': ref[2]['file'], 'old': ref[2]['old'], 'new': M2},
    {'id': 'RR31-n1', 'file': ref[3]['file'], 'old': ref[3]['old'], 'new': ref[3]['new']},
]
for e in final:
    for ln in e['new'].split('\n'):
        assert len(ln) <= 120, (e['id'], len(ln), ln)
with open(out, 'w', encoding='utf-8') as fh:
    json.dump(final, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print('written', out, 'entries', len(final))
for e in final:
    print(e['id'], 'max new line', max(len(x) for x in e['new'].split('\n')),
          'same as referee' if e in ref else 'changed')
