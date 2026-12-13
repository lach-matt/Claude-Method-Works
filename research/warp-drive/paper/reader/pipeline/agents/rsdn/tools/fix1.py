import sys
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
R = []
def rep(old, new, n=1):
    R.append((old, new, n))

# header note
rep("""`research/warp-drive/paper/reader/notes/parked/DOUBLE-NULL.md`.

**Status:""", """`research/warp-drive/paper/reader/notes/parked/DOUBLE-NULL.md`.

> **Fixed copy by R-S-DN** (review `S/reader/reviews/R-S-DN.md`, S the session's scratchpad; to be filed as
> `notes/reviews/R-S-DN.md`). S-DN's document as committed at 2268b2ab (`notes/reports/S-DN-DOUBLE-NULL.md`, md5
> 49d366f9) with these changes only: the corollary names the collar and ε_* among its hypotheses (m3) and its proof
> sketch gains two sentences (n9); D6's status, §2.3 and the Risks answer the collar question (m2); §2.4 says which
> constants are upper bounds (m1), what the grid check changed (n3) and both uses of ε_* (n8); §2.5's proof remark (n2),
> its budget for (1, D*) (n5) and its estimate for the unmeasured sharpenings (m8, also in the summary and T0); E1, E3,
> E6 and step 5 run the double-null module on a copy of the store (m7) and name the code in force (m5); §4 is brought
> up to the repository at 6eaba9e9, where `pipeline/` now holds A6, A7, A8 and part of A10, with A3 and A4 at
> `notes/parked/dn/` and the recipe to rerun them (m4, m5, m6, n4, n12); the region's exact loss (n1), E3's F4 caveat
> (n13), line references (n6, n10), the search of Appendix C (n7) and the name of the decision (n11). Line numbers
> "87:N" and "C:N" are unchanged in meaning (the two files have not changed).

**Status:""")

rep("(line 100 of that file at md5 0a9eb373), item C10 (c).", "(line 100 of that file at md5 0a9eb373), its fourth item (C10 (c)).")

rep("""leave about 7, 11 and 15 decades for (1, D_A), (2, D*) and (1, D*); two more (a frame form of ε, and a time-dependent
weight on the angular slope) are not measured, and by estimate might close the rest for (1, D_A) and leave one to four
decades for D*. That is undecided until it is measured""", """leave about 7, 11 and 15 decades for (1, D_A), (2, D*) and (1, D*) (the last against (2, D*)'s budget, as (1, D*)'s is
not quoted); two more (a frame form of ε, and a time-dependent weight on the angular slope) are not measured, and by a
rough estimate (not a bound, §2.5) might close the rest for (1, D_A) and leave a few decades for D*. That is undecided
until it is measured""")

rep("carries it over with 𝔰_*^ℵ in place of 𝔰_* (87:12000–12005).", "carries it over with 𝔰_*^ℵ in place of 𝔰_* (87:12000–12007, the clause at 12006–12007).")
rep("87:4748–4752 and 4761–4762", "87:4747–4751 and 4761–4762")

# corollary wording
rep("""> [[thm:tl5-hfaleph4]]. For the ρ and ε_* of the case, the constants of [[def:tl5-dn-constants]] of the two families of
> [[thm:tl5-dn]], formed for ĝ, satisfy""", """> [[thm:tl5-hfaleph4]]. Let ρ ∈ (0, 1] be such that 𝒪̂ ⊃ [−10 − ρ, u_m + ρ] × [1/2 − ρ, v_m + ρ] × S³ and ε_* be as
> in [[def:tl5-dn-constants]], both as given for the case in Appendix C, and suppose that the constants of
> [[def:tl5-dn-constants]] of the two families of [[thm:tl5-dn]], formed for ĝ with this ρ and ε_*, satisfy""")

# proof sketch
rep("""The proof is short once the markers close: `thm:tl5-beyond` (b) gives g with the hypotheses on the metric (§2.2, items
D1–D5 and D7); `thm:tl5-hfaleph4` gives ε ≤ ε̄ (87:5157 through 87:12000–12005); the quantities η₀, η₁ and η₂ of
eq:tl5-dn-eta (87:3338–3341) are nondecreasing in ε for fixed constants, so the hypotheses at ε̄ give them at ε (this
sentence must be written: the text does not say it, §2.3); `thm:tl5-dn` then gives (a); and (b) is
`cor:tl5-cip-staged` (c) (87:1934–1942) with u* − η < u₀.""", """The proof is short once the markers close: `thm:tl5-beyond` (b) gives g with the hypotheses on the metric (§2.2, items
D1–D5 and D7); g is the solution `thm:tl5-hfaleph4` gives (P-CONT's Step 4, and the uniqueness in (b)), so ε ≤ ε̄ and
|g − ĝ|_k̂ < κ_m/2 hold for it (87:5157 through 87:12000–12007); the quantities η₀, η₁ and η₂ of eq:tl5-dn-eta
(87:3336–3338) are nondecreasing in ε for fixed constants, so the hypotheses at ε̄ give them at ε (this sentence must be
written: the text does not say it, §2.3); `thm:tl5-dn` at the true ε then gives (a)–(c) on D′(ε) ⊇ D′(ε̄), which
restrict to D′(ε̄) with D″ replaced by D″ ∩ Ψ⁻¹(D′(ε̄)); and (b) is `cor:tl5-cip-staged` (c) (87:1934–1942) with u* − η
in place of u*, s = 7/2 − η, and u* − η < u₀.""")

rep("""region would be about [−10, −2.08] × [0, 3.42] for D_A and [−10, −1.189] × [0, 3.411] for D*, less a further 3η₀^in in
both directions (PROVED from 87:3443 once η₀ is bounded).""", """region would be about [−10, −2.08] × [0, 3.42] for D_A and [−10, −1.189] × [0, 3.411] for D*, less a further
max(3η₀^in, η₀^out − 0.05) for D_A and max(3η₀^in, η₀^out − 0.059) for D* in both directions, which is 3η₀^in unless η₀^out
exceeds 3η₀^in by more than 0.05 (PROVED from 87:3443 once η₀ is bounded).""")

rep("u ≤ u* − η ≤ −1.18, do not reach", "u ≤ u* − η < −1.189, do not reach")

for o, n, k in R:
    c = t.count(o)
    if c != k:
        sys.exit('COUNT %d != %d for: %r' % (c, k, o[:80]))
    t = t.replace(o, n)
open(P, 'w', encoding='utf-8').write(t)
print('applied', len(R))
