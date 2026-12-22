#!/usr/bin/env python3
"""C-C: build C-C/patches.final.json from RR07/patches.final.json (md5 432bd4ac), replacing only the new text of
RR07-r2-1; every other entry is copied byte for byte. Prints the changed line lengths and the md5 of the input."""
import hashlib, json, os
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
src = os.path.join(S, 'RR07', 'patches.final.json')
raw = open(src, 'rb').read()
print('input md5', hashlib.md5(raw).hexdigest())
ps = json.loads(raw.decode('utf-8'))
NEW = (
"the converse inequality follows by applying (S9) to the minimal extension. Both maps are onto. In the\n"
"supported case, ℱ⁻¹g for g in the target is supported in ℝ × Ω̄: by Plancherel it pairs to 0 with every test\n"
"function v supported off ℝ × Ω̄, as v̂(σ) is supported off Ω̄ and g(σ) in Ω̄. In the extendible case, for f in the\n"
"target put λ(v) := (2π)⁻¹∫ ⟨v̂(σ), f(σ)⟩ dσ, v ∈ C_c^∞(ℝ × Ω). The integrand pairs v̂(σ) ∈ C_c^∞(Ω), continuous in\n"
"σ, with the distribution f(σ) on Ω, so it is measurable and needs no extension; with the minimal extension of\n"
"f(σ), the first bound of [[lem:ii-a-7-3]] (1) at each σ, the Cauchy–Schwarz inequality and (S9) for −𝗌\n"
"give |λ(v)| ≤ C‖f‖‖v‖_(H^(−𝗌)). Extended to H^(−𝗌)_𝒱(ℝ × X) with the same norm, λ is ⟨·, ũ⟩ for some\n"
"ũ ∈ H^𝗌_𝒱(ℝ × X) with ‖ũ‖ ≤ C‖f‖ ([[lem:ii-a-7-1]] (2), without parameter). By Plancherel,\n"
"∫ ⟨v̂(σ), (ℱũ)(σ) − f(σ)⟩ dσ = 0 for all such v; testing with v = φ(t)ψ(x), φ ∈ C_c^∞(ℝ) and ψ in a countable\n"
"dense subset of C_c^∞(Ω), gives (ℱũ)(σ) = f(σ) on Ω for almost every σ, so u := ũ|_(ℝ×Ω) has û = f. ∎")
out = []
for p in ps:
    q = dict(p)
    if p['id'] == 'RR07-r2-1':
        q['new'] = NEW
    out.append(q)
# C-C-1 (n, consistency with RR07-M1a/M1b): the sentence after lem:ii-a-7-d now invokes a lemma that asks Omega to lie
# on one side of its boundary; say so for {r > r_0}, as M1b does in the proposition.
out.append({'id': 'C-C-1', 'file': '23-s04-compactified.md',
            'old': 'interior of X̃, so it has property (D) for every order.',
            'new': 'interior of X̃, on one side of which it lies, so it has property (D) for every order by\n'
                   '[[lem:ii-a-7-d]].'})
for l in NEW.split('\n'):
    print(len(l), l)
dst = os.path.join(S, 'C-C', 'patches.final.json')
open(dst, 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
print('written', dst, hashlib.md5(open(dst, 'rb').read()).hexdigest())
# every entry other than r2-1 unchanged
for p, q in zip(ps, out[:len(ps)]):
    print(p['id'], 'unchanged' if p == q else 'CHANGED')
