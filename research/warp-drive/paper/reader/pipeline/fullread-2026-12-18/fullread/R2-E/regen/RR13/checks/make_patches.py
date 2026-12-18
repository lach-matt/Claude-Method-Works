"""RR13: build patches.json and check it against the chapter as read (md5 745e5d3b1ba705eb2fbbaf8b89d56265).

Checks: each old occurs exactly once; all patches apply together to a copy (in memory only); every line of the
patched copy that a patch touched is at most 120 characters.  Writes ../patches.json.  Never writes the chapter.
"""
import json, hashlib, os, sys
CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/28-s09-forward.md'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
raw = open(CH, 'rb').read()
md5 = hashlib.md5(raw).hexdigest()
print('chapter md5', md5)
text = raw.decode('utf-8')
F = '28-s09-forward.md'

P = [
 ('RR13-m1',
  "≤ max(τ_−^(Im σ),\nτ_1^(−γ_+)) on the support,\n\n    ‖F(σ)‖_(H^ν) ≤ C_(ν,L) |1 + σ²|^(−L) max(τ_−^(Im σ), τ_1^(−γ_+)).",
  "≤\n(τ_−/τ_1)^(max(γ_+,0)) τ_−^(Im σ) on the support (for Im σ < 0 as τ^(Im σ) ≤ τ_1^(Im σ) and Im σ ≥ −γ_+),\n\n"
  "    ‖F(σ)‖_(H^ν) ≤ C_(ν,L) |1 + σ²|^(−L) τ_−^(Im σ)."),
 ('RR13-m2',
  "Then σ ↦ (ℳv)(σ) is entire with values in H^(m,(a,c))_(0,b)(ι⁺), and",
  "Then σ ↦ (ℳv)(σ) is entire with values in H^(m,(a,c))_(0,b)(ι⁺), and, for m ≥ 0 (for m < 0 see below),"),
 ('RR13-m2',
  "supported in a slightly larger compact\nτ-interval, Σ ‖v_α‖ ≤ C‖v‖; the weights commute with the fields up to bounded factors.",
  "supported in [τ_1/λ, λτ_2]\nfor a given λ > 1, Σ ‖v_α‖ ≤ C_λ‖v‖; the weights commute with the fields up to bounded factors. So for m < 0,\n"
  "[[eq:ii-f-6-7]] holds with τ_1/λ, λτ_2 in place of τ_1, τ_2 and a constant C_λ, for every λ > 1."),
 ('RR13-m2',
  "the support lies in {t ≥ log T} = {t_* ≥ T}. As φ is\narbitrary, supp w ⊂ {t_* ≥ T}. ∎",
  "the support lies in {t ≥ log T} = {t_* ≥ T}. For m ≤ 0\n"
  "the bound on F(σ) holds only with T/λ for T, λ > 1 (as noted after [[eq:ii-f-6-7]]), and the argument gives\n"
  "{t_* ≥ T/λ} for every λ > 1, which is the same. As φ is arbitrary, supp w ⊂ {t_* ≥ T}. ∎"),
 ('RR13-m3',
  "There is a unique u on {τ_0⁻¹ ≤ t_* < T}, vanishing near t_* = τ_0⁻¹, with P_+ u = f there",
  "There is a unique u on {τ_1⁻¹ < t_* < T}, vanishing on {t_* < τ_0⁻¹}, with P_+ u = f there"),
 ('RR13-m4',
  "    f_2 := f_1 − P_+ u_mid = −[P_+, χ_(t_*)] u_aux",
  "    f_2 := f_1 − P_+ u_mid = (1 − χ_(t_*)) f_1 − [P_+, χ_(t_*)] u_aux"),
 ('RR13-m5',
  "with χ_0 ∈ C_c^∞([0, 2)) equal to 1 on [0, 1]. This is [Hin26c,\n(10.54)–(10.55)] in dimension 4 + 1.",
  "with χ_0 ∈ C_c^∞([0, 2)), 0 ≤ χ_0 ≤ 1, equal to 1 on [0, 1].\nThis is [Hin26c, (10.54)–(10.55)] in dimension 4 + 1."),
 ('RR13-m5',
  "τ-invariance near cf), and t_* is non-decreasing along the future flow ([[lem:ii-f-7-2]] (c)). So every point of the",
  "τ-invariance near cf), and t_* is non-decreasing along the future flow ([[lem:ii-f-7-2]] (c), whose proof applies\n"
  "to the dual metric G_θ of P^ε_+, θ = 1 − (1 − χ)(1 − χ_0(τ/ε)) ∈ [0, 1]). So every point of the"),
 ('RR13-n1',
  "ũ by D_Λ ũ;",
  "ũ by Λ² D_Λ ũ;"),
 ('RR13-n2',
  "ψ̃ ∈ C^∞(ℝ) equal 1 on (−∞, T + 2] and 0 on [T + 3, ∞), and on Ω put",
  "ψ̃ ∈ C^∞(ℝ) equal 1 on (−∞, T + 2] and 0 on [T + 3, ∞), both [0, 1]-valued, and on Ω put"),
 ('RR13-n2',
  "ψ̃ = 1 on (−∞, 2], ψ̃ = 0 on [3, ∞), and on Ω",
  "ψ̃ = 1 on (−∞, 2], ψ̃ = 0 on [3, ∞), both [0, 1]-valued, and on Ω"),
 ('RR13-n3',
  "In the strip 0 ≤ Im σ ≤ η_0, which is empty unless γ_+ < 0 and where the families\n"
  "[[eq:ii-f-3-2]] and the invertibility are not available, [[eq:ii-f-6-7]] alone gives",
  "In the strip 0 ≤ Im σ ≤ η_0 (the real line, covered above,\n"
  "unless γ_+ < 0), where the families [[eq:ii-f-3-2]] and the invertibility are not available, [[eq:ii-f-6-7]] alone\n"
  "gives"),
 ('RR13-n4',
  "solution of P^ε_+ u = f on {t_* < 2ε⁻¹}",
  "solution of P^ε_+ u = f on {t_* < 4ε⁻¹}"),
]

bad = 0
new_text = text
for pid, old, new in P:
    n = text.count(old)
    if n != 1:
        print('BAD occurrence', pid, n); bad += 1
    new_text = new_text.replace(old, new, 1)
# lines touched: compare line sets
old_lines = set(text.split('\n'))
long_lines = [(i + 1, len(l)) for i, l in enumerate(new_text.split('\n')) if l not in old_lines and len(l) > 120]
for i, n in long_lines:
    print('LONG line %d: %d chars' % (i, n))
bad += len(long_lines)
touched = [(i + 1, len(l), l) for i, l in enumerate(new_text.split('\n')) if l not in old_lines]
for i, n, l in touched:
    print('%5d %3d %s' % (i, n, l))
json.dump([{'id': pid, 'file': F, 'old': old, 'new': new} for pid, old, new in P],
          open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', os.path.normpath(OUT), len(P), 'patches;', bad, 'problems')
sys.exit(1 if bad else 0)
