#!/usr/bin/env python3
"""Build RR18/patches.final.json: the referee's patches kept or corrected, plus the second reader's."""
import json, os
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
ref = {p['id']: p for p in json.load(open(os.path.join(S, 'RR18/patches.json')))}
F33 = '33-s14-constraint-damping.md'
final = []
# RR18-M1a, corrected: it also carries R2 n1 (the equivalence holds for e > 0 only); one entry, as the two
# repairs touch the same three lines.
final.append({
    'id': 'RR18-M1a',
    'file': F33,
    'old': 'Hence ℓ(ζ) is negative definite if and only\n'
           'if ⟨c, ζ⟩ < 0 and 2(1 − e)⟨c, ζ⟩² + eG(c)G(ζ) > 0. With the trace weight 1 in place of 2/3, the damping symbol has this\n'
           'form with e′ = (3e − 1)/2 < 0, for which B is indefinite.',
    'new': 'Hence, for e > 0, ℓ(ζ) is negative\n'
           'definite if and only if ⟨c, ζ⟩ < 0 and 2(1 − e)⟨c, ζ⟩² + eG(c)G(ζ) > 0. With the trace weight 1 in place of 2/3, the\n'
           'damping symbol has this form with e′ = (3e − 1)/2, which is negative for e < 1/3; for such e, B is indefinite.',
})
for k in ['RR18-M1b', 'RR18-m1', 'RR18-m2', 'RR18-n1', 'RR18-n2']:
    final.append(ref[k])
# R2: def:iii-b-6-1 asks for the exact equality that the c_C of sec:iv4-0 does not meet (RR18-m2 extended).
final.append({
    'id': 'RR18-r2-1',
    'file': '30-s11-myers-perry.md',
    'old': 'with c_C = |x|⁻¹(dt − v_C d|x|) for large |x|, v_C ∈ (0, 1), all three smooth on\n'
           '{|x| ≥ ½r_♭} ∪ ∂X̄ (the domain of [[lem:s11-ks-domain]]), and e_Υ, γ_Υ, γ_(Υ,H), e_C, γ_C ∈ ℝ. For a metric g₀,',
    'new': 'with c_C = |x|⁻¹(dt − v_C d|x|) + a_C(|x|) d|x| for large |x|, where a_C ∈ |x|⁻³C^∞,\n'
           'v_C ∈ (0, 1), all three smooth on {|x| ≥ ½r_♭} ∪ ∂X̄ (the domain of [[lem:s11-ks-domain]]), and e_Υ, γ_Υ,\n'
           'γ_(Υ,H), e_C, γ_C ∈ ℝ. For a metric g₀,',
})
# R2: the restatement in the nonlinear chapter's list of fixed inputs.
final.append({
    'id': 'RR18-r2-2',
    'file': '46-s27-nonlinear.md',
    'old': 'are supported in {|x| < 5R₁}, and equal |x|⁻¹dt or |x|⁻¹(dt − v_C d|x|) for large |x|. The proofs use the forms',
    'new': 'are supported in {|x| < 5R₁}, and for large |x| equal |x|⁻¹dt or |x|⁻¹(dt − v_C d|x|) + a_C(|x|) d|x| with\n'
           'a_C ∈ |x|⁻³C^∞. The proofs use the forms',
})
# R2: the paraphrase of the definition in the resolvent chapter, kept true after RR18-r2-1.
final.append({
    'id': 'RR18-r2-3',
    'file': '70-resolvent-bounds.md',
    'old': 'r⁻¹(dt − v_C dr), and c_(Υ,H) only through its support; the choices c_(Υ,H) = −½χ(r)dr of [[sec:iii-d1-1]] and c_C of\n'
           '[[sec:iv4-0]], built from [[eq:s14-cform]], are of this form.',
    'new': 'r⁻¹(dt − v_C dr) + a_C(r) dr, and c_(Υ,H) only through its support; the choices c_(Υ,H) = −½χ(r)dr of\n'
           '[[sec:iii-d1-1]] and c_C of [[sec:iv4-0]], built from [[eq:s14-cform]], are of this form.',
})
out = os.path.join(S, 'RR18/patches.final.json')
json.dump(final, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(final), 'entries')
