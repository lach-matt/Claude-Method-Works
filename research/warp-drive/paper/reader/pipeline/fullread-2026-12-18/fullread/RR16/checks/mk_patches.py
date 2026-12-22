# RR16: build patches.json for 31-s12-mp-dynamics.md and verify it (reads the chapter only, never writes to it).
# Each old must occur exactly once; every line of the patched text that a patch touches must be <= 120 characters;
# no backticks, no LaTeX backslashes. The patched text is built in memory only.
import json, hashlib, os, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/31-s12-mp-dynamics.md'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
FN = 'research/warp-drive/paper/reader/chapters/31-s12-mp-dynamics.md'
raw = open(P, 'rb').read()
assert hashlib.md5(raw).hexdigest() == '5a67db4fd8c2b450b4c1dfbc55b0b9ca', 'chapter changed since it was read'
text = raw.decode('utf-8')
L = text.split('\n')
def lines(a, b):  # 1-based inclusive
    return '\n'.join(L[a-1:b])
def manual(s, new):
    # the new text is the substituted text with line breaks chosen by hand
    assert ' '.join(new.split('\n')) == s, 'manual line breaks change the text'
    return new

patches = []
# RR16M1 (a): the statement of the proposition
old = L[397]
assert old.startswith('Γ̄_u = {φ_u = 0} ∩ Σ^s ∩ {r > r_h}')
new = ('Γ̄_u ∩ {r > r_h} = {φ_u = 0} ∩ Σ^s ∩ {r > r_h}, Γ̄_s = {φ_s = 0} ∩ Σ^s ∩ {r > r_h}, and every neighbourhood\n'
       'O ⊂ {r > r_h} of Γ. Inside the horizon Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}: the branch of {φ_u = 0}\n'
       'on which r < r_ph crosses ℋ and continues there.')
patches.append(('RR16M1a', old, new))
# RR16M1 (b): the forward-only claim
old = 'Inside the horizon no curve tends to Γ, as shown below.'
new = ('Inside the horizon no curve tends to Γ forward, and\n'
       'backward only the continuation of the inner branch of {φ_u = 0} does, as shown below.')
patches.append(('RR16M1b', old, new))
# RR16M1 (c): the interior part of Γ̄_u, in the horizon paragraph
old = 'the curve reaches {r < r₀ − δ₀} in finite parameter. On the singular root, which near ℋ is the component'
new = ('the curve reaches {r < r₀ − δ₀} in finite parameter. With C = 4m the regular root is ξ = 2z₀ for every r, since\n'
       '4f − 4 + 4m r⁻² = 0, and it is invariant, since H_(G^(0)_(z₀))ξ = 8m r⁻³ − f′ξ² = 0; on it ṙ = 2u, and outside ℋ\n'
       'it is the branch fξ_s = z₀u of {φ_u = 0} with r < r_ph. As ψ′ = 1 and T_m′ = 0 on {r < 2R₁}, ξ = ξ_* + 2z₀ there.\n'
       'A curve inside that tends to Γ backward crosses ℋ, hence on the regular root, and outside lies on that branch; so\n'
       'Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}. On the singular root, which near ℋ is the component')
patches.append(('RR16M1c', old, new))
# RR16M1 (d): part (b) of the proof
old = '(b) Γ̄_u is the union of Γ and the two branches of {φ_u = 0}, on each of which r is monotone. So'
new = ('(b) Γ̄_u is the union of Γ, the two branches of {φ_u = 0} and the continuation of the inner one inside ℋ, on each\n'
       'of which r is monotone. So')
patches.append(('RR16M1d', old, new))
# RR16n1: rho := |x| clashes with rho = 1/r of the same lemma
old = lines(241, 243)
assert old.startswith('χ_∞(ρ)(8m₀ρ⁻²') and old.endswith('So β ∈ (−1, 1] on [r₀ − 2δ₀,')
s = ' '.join(L[240:243])
for a, b in [('χ_∞(ρ)(8m₀ρ⁻² − 2m(ρ² − m)⁻¹), ρ := |x| (', 'χ_∞(|x|)(8m₀|x|⁻² − 2m(|x|² − m)⁻¹) ('),
             ('∞), ρ² ≥ 4m₀', '∞), |x|² ≥ 4m₀'), ('(8m₀ − 2m)ρ² − 8m₀m', '(8m₀ − 2m)|x|² − 8m₀m'),
             ('1 − 8m₀ρ⁻² ≥ −1', '1 − 8m₀|x|⁻² ≥ −1'), ('only at ρ = 2R₁', 'only at |x| = 2R₁')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
assert 'ρ' not in s
patches.append(('RR16n1', old, manual(s,
    'χ_∞(|x|)(8m₀|x|⁻² − 2m(|x|² − m)⁻¹) ([[eq:iii-b-3-3]], [[eq:iii-b-3-6]]). Off supp χ_∞, in particular on [r₀ − 2δ₀,\n'
    '2R₁], β = 1. On supp χ_∞ ⊂ [2R₁, ∞), |x|² ≥ 4m₀ and m < 3m₀/2, so (8m₀ − 2m)|x|² − 8m₀m > 20m₀² − 12m₀² > 0, the\n'
    'bracket is positive and β < 1; and β ≥ 1 − 8m₀|x|⁻² ≥ −1, with equality only at |x| = 2R₁, where χ_∞ = 0. So\n'
    'β ∈ (−1, 1] on [r₀ − 2δ₀,')))
# RR16n2: epsilon_Gamma must not exceed epsilon_H, as (d) and the later results speak of g~_b
old = lines(838, 840)
s = ' '.join(L[837:840])
assert s.count('ε_Γ ∈ (0, ε_R]') == 1
s = s.replace('ε_Γ ∈ (0, ε_R]', 'ε_Γ ∈ (0, min(ε_R, ε_H)]')
patches.append(('RR16n2', old, manual(s,
    '**Lemma {#lem:vi-b1-2-1}** (The critical radius.) There is ε_Γ ∈ (0, min(ε_R, ε_H)] such that for |b − b₀| < ε_Γ:\n'
    '∂_r²ℛ > 0 on Ī_Γ × 𝒲̄; ∂_rℛ(·; ω, η) has a unique zero r_c(ω, η) ∈ I_Γ; and with ℛ_c := ℛ(r_c) and\n'
    '𝒮 := (ℛ − ℛ_c)/(r − r_c)², the functions r_c, ℛ_c on 𝒲̄ and 𝒮 on Ī_Γ × 𝒲̄ are smooth in (b, ·), 𝒮 > 0, and dℛ_c ≠ 0 on')))
# RR16n3: bounded derivative needs one common period, not periodic orbits alone
old = lines(366, 367)
s = ' '.join(L[365:367])
a = 'Its orbits are periodic, so De^(s𝖵_s)|_(TΓ) is bounded uniformly in s,'
assert s.count(a) == 1
s = s.replace(a, 'Its orbits are closed with one common period, as |η| is fixed on Γ, so the flow on Γ is periodic and '
                 'De^(s𝖵_s)|_(TΓ) is bounded uniformly in s,')
patches.append(('RR16n3', old, manual(s,
    'Its orbits are closed with one common period, as |η| is fixed on Γ, so the flow on Γ is periodic and\n'
    'De^(s𝖵_s)|_(TΓ) is bounded uniformly in s, and the tangential bound of (K3) holds with C_ϵ = C for every ϵ > 0.\n'
    'Normal directions: the linearisation of 𝖵_s at Γ is block triangular. The (δr, δξ)-block is')))

ok = True
patched = text
for pid, old, new in patches:
    c = text.count(old)
    if c != 1:
        print(pid, 'old occurs', c, 'times'); ok = False
    if '`' in new or '\\' in new:
        print(pid, 'backtick or backslash in new'); ok = False
    patched = patched.replace(old, new)
for pid, old, new in patches:
    i = patched.index(new)
    a = patched.rfind('\n', 0, i) + 1
    b = patched.find('\n', i + len(new))
    for ln in patched[a:b].split('\n'):
        if len(ln) > 120:
            print(pid, 'line too long', len(ln), ln); ok = False
    for ln in new.split('\n'):
        if len(ln) > 120:
            print(pid, 'new line too long', len(ln)); ok = False
json.dump([{'id': pid, 'file': FN, 'old': old, 'new': new} for pid, old, new in patches],
          open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for pid, old, new in patches:
    print('---', pid); print(new)
print('ALL PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
