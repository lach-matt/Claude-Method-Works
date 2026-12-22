import re
s = open('texts.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
# m2
rep("""[[lem:iii-i7-2-2]], [[sec:iii-i15-2-8]], [[def:iii-i14-1-2]], [[lem:iii-i14-2-4]], [[lem:iii-j-2-1]], [[prop:iii-j3-5-2]]
and [[lem:gd-r3-5]]; and they are used there only through the following statements, each of which holds with
ℰ^φ_ind in place of ℰ_ind when ω̇_b(0, ·) and ġ^Υ_b(0, ·) are taken in the forms [[eq:is-flat-memb]]:""",
"""[[lem:iii-i7-2-2]], [[lem:iii-i7-4-1]], [[sec:iii-i15-2-8]], [[def:iii-i14-1-2]], [[lem:iii-i14-2-4]], [[lem:iii-j-2-1]],
[[prop:iii-j3-5-2]] and [[lem:gd-r3-5]]; and they are used there only through the following statements, each of which
holds with ℰ^φ_ind in place of ℰ_ind when ω̇_b(0, ·) and ġ^Υ_b(0, ·) are taken in the forms [[eq:is-flat-memb]]:""")
# n2/n3
rep("""ω̇_(b₀)(0, J₁₂) solves ([[prop:iii-f3-2-2]] (4)), and a problem of scalar type 0 for (□^Υ_(b₀))^(0) (the indicial matrix
[[eq:s13-nsl]] at κ = 0, with the terms of c_Υ and c_(Υ,H)) whose right side is minus the scalar type 0 part of the
terms of first order in a₁ of η_((m,a₁J₁₂))(0, J₁₂) + (□^Υ_((m,a₁J₁₂)))^(0)ω̇_(b₀)(0, J₁₂); the coefficient of ρ^(2+𝔡₀)""",
"""ω̇_(b₀)(0, J₁₂) solves ([[prop:iii-f3-2-2]] (4)), and a problem of scalar type 0 for (□^Υ_(b₀))^(0), two equations of
second order whose indicial matrix at infinity is N_s0 (the upper left block of [[eq:s13-nsl]] at κ = 0), with right
side minus the scalar type 0 part of the
terms of first order in a₁ of η_((m₀,a₁J₁₂))(0, J₁₂) + (□^Υ_((m₀,a₁J₁₂)))^(0)ω̇_(b₀)(0, J₁₂); the coefficient of ρ^(2+𝔡₀)""")
# n4
rep("""relative to the order 1, as the terms of ω̇_b(1, 0) at the same root are, these terms need the offset 1 + 𝔡₀ only, and
the index sets ℰ^φ_ind and ℰ^(ι,φ)_ind obtained so omit 𝔡₀ and serve whatever c_b is ([[thm:is-flat-serves]]). With them
(G) holds for every ε_K < μ♭_Z, where μ♭_Z > ε_Υ ([[cor:is-flat]]).""",
"""relative to the order 1, as the terms of ω̇_b(1, 0) at the same root are, these terms need only the offsets
1 + 𝔡₀ + ℕ₀, and the index sets ℰ^φ_ind and ℰ^(ι,φ)_ind obtained so omit 𝔡₀ and serve whatever c_b is
([[thm:is-flat-serves]]). With them (G) holds for every ε_K < μ♭_Z, where μ♭_Z > ε_Υ ([[cor:is-flat]]).""")
# new texts T14-T16
new = '''
D14 = r"""**Theorem {#thm:is-d0}** (When ℰ_ind can omit 𝔡₀ with the memberships as stated.) (a) For ℰ_ind as constructed,
𝔡₀ ∈ π_1ℰ_ind ([[cor:uc-two-offsets]] (b)), at every b."""

D15 = r"""and at every b with A = 0, and c_(m,OAOᵀ)(OȦOᵀ) = c_(m,A)(Ȧ) for O ∈ SO(4). This paper does not determine c_b at a
rotating b. With the memberships of ω̇_b(0, ·) and ġ^Υ_b(0, ·) read relative to the order 1, index sets that omit 𝔡₀
serve whatever c_b is ([[thm:is-flat-serves]])."""

D16 = r"""for any ε_K, ε_+ with 0 < ε_K < ε_+ < μ(h), the choice of [[def:uc-choice]] with these ε_K and ε_+ and with the
index sets as constructed, and that of [[def:cs-choices]], is admissible, and d_acc ≤ d_R ≤ D_acc, d_NM ≤ D_NM and
N_NM ≤ 21D_NM + 6, with D_acc and D_NM of"""

'''
i = s.index('ENTRIES = [')
s = s[:i] + new.lstrip('\n') + '\n' + s[i:]
# shift line numbers by 13
def shift(m):
    return '%s, %d, %d, %s' % (m.group(1), int(m.group(2)) + 13, int(m.group(3)) + 13, m.group(4))
s2, n = re.subn(r'(CH71), (\d+), (\d+), (D\w+|None)', shift, s)
assert n == 13, n
s = s2
rep('''    ("T13", "thm:uc-reduction (iii)", CH71, 2583, 2588, D10),
]''', '''    ("T13", "thm:uc-reduction (iii)", CH71, 2583, 2588, D10),
    ("T14", "thm:is-d0, the title and (a)", CH71, 3670, 3671, D14),
    ("T15", "thm:is-d0 (c), its last sentence", CH71, 3681, 3682, D15),
    ("T16", "thm:tr-transfer (iii)", CH71, 5587, 5588, D16),
]''')
open('texts.py', 'w', encoding='utf-8').write(s)
