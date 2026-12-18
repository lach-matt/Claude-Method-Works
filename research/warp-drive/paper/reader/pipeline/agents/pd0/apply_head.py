s = open('head.md', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
rep("""Proof file for the coordinator. Nothing in chapters/, crosswalk/ or elsewhere in the repository was edited; this is
the only file written there, and nothing was committed. Every old text in section 6 is copied from the chapters at
HEAD edafc288 (equal to the working tree for these files): chapter 71 md5 ef1085259abb5d8008f7300656235055; chapter 34
(read, not changed) md5 86555dcd5b63c36b3c3266b8c7e14a3d. Each old text occurs once, as whole lines, and no two
overlap. All thirteen texts were applied together to a scratch copy of the reader directory: lint --chapters 0 hits,
assemble --check 0 problems, and, in the scratch copy only, assemble followed by lint --paper 0 hits (section 8).""",
"""Proof file for the coordinator. Nothing in chapters/, crosswalk/ or elsewhere in the repository was edited; this is
the only file written there, and nothing was committed. Every old text in section 6 is copied from the chapters at
HEAD 99e16794 (P-TR merged; equal to the working tree for these files): chapter 71 md5
bb53f3e845095a3cd821bf51f8c12414; chapter 34 (read, not changed) md5 86555dcd5b63c36b3c3266b8c7e14a3d. Each old text
occurs once, as whole lines, and no two overlap. All sixteen texts were applied together to a scratch copy of the
reader directory: lint --chapters 0 hits, assemble --check 0 problems, and, in the scratch copy only, assemble
followed by lint --paper 0 hits (section 8).

Revised after the review R-P-D0 (no Major), which read this file at ace76b95:

- m1: new texts T14 and T15 qualify the title of thm:is-d0 and add one sentence to its (c) pointing to
  thm:is-flat-serves.
- m2: lem:iii-i7-4-1 added to the list of lem:is-flat-uses (T3) and to the audit of section 3.2.
- m3: new text T16 makes thm:tr-transfer (iii) take the index sets as constructed, so it stays true once T6 lands.
- n1, n2 and n3 in T3 (cor:is-flat proof, rem:is-cb-open); n4 in T5; n5 in section 7; n6 in section 5.
- m4: the list of sites in section 4 is replaced by a pointer to the chain's evaluation step, which handles them.
- The line numbers of section 6 are those of HEAD (the edafc288 numbers + 13 for T1–T13).""")
rep("""- 40:125–148, 282, 444: result: sec:iii-i7-1 (eq:iii-i7-1-1), lem:iii-i7-2-2, sec:iii-i15-2-8; what it uses: ω̇(ḃ) ∈
  𝒜^((1,0)∪(1+ℰ)), ġ(ḃ) ∈ 𝒜^𝒢; holds with ℰ^φ because: (i)""",
"""- 40:125–148, 282, 444, 532: result: sec:iii-i7-1 (eq:iii-i7-1-1), lem:iii-i7-2-2, sec:iii-i15-2-8, lem:iii-i7-4-1 (b)
  (ι⁺-order 2 of χ_K ġ_b(ḃ_j), χ_K h_b(Ṡ⁽⁰⁾_j)); what it uses: ω̇(ḃ) ∈ 𝒜^((1,0)∪(1+ℰ)), ġ(ḃ) ∈ 𝒜^𝒢; holds with ℰ^φ
  because: (i)""")
rep("""- Unchanged and still true: thm:is-d0 (its "if and only if" concerns the memberships in their original form),
  cor:uc-two-offsets,""",
"""- thm:is-d0 (T14, T15): the title says "with the memberships as stated", and (c) ends by pointing to
  thm:is-flat-serves; its "if and only if" concerns the memberships in their original form and is unchanged.
- thm:tr-transfer (iii) (T16): "and with the index sets as constructed", so that (iii) names one index set once
  def:uc-choice takes ℰ^φ_ind; at h other than 10⁻⁶ the paper does not prove thm:is-flat-serves, and (iii) is
  proved, as before, for the index sets as constructed.
- Unchanged and still true: cor:uc-two-offsets,""")
old4 = s[s.index("These are guidance for the chain's own evaluation step"):s.index("## 5. Merge notes")]
rep(old4, """These are guidance for the chain's own evaluation step, which produces the printed integers and changes every site
that quotes the bound or the choice: in chapter 71, in sec:tr (beyond T16) and in the chapters 00, 01, 03 and 90.
Those sites are not drafted here; their list at HEAD, including the ones P-TR added, is the review's (R-P-D0, m4) and
goes with that step. cor:is-lower stays true but no longer bounds the chosen index sets from below.

""")
rep("""- T1–T13 are in chapter 71, pairwise disjoint, at HEAD line numbers; apply from the bottom up, or by matching the old
  texts, which are unique.
- T3 replaces cor:is-flat as a whole and inserts the six new results before it, after thm:is-d0.""",
"""- T1–T16 are in chapter 71, pairwise disjoint, at HEAD line numbers; apply from the bottom up, or by matching the old
  texts, which are unique.
- T3 replaces cor:is-flat as a whole and inserts the six new results before it, after thm:is-d0; T14 and T15 change
  thm:is-d0 itself.
- T16 is outside the thirteen texts of the original file: it keeps thm:tr-transfer (iii) true after T6. The rest of
  sec:tr that would change if 𝔡₀ were dropped at other values of h too (the review's m3) needs a proof at h and is
  not drafted.""")
rep("""𝔠 occurs only in chapters 46, 63, 64 and 82, unrelated).""",
    """𝔠 occurs only in chapters 46, 63, 64, 82 and 87, unrelated).""")
open('head.md', 'w', encoding='utf-8').write(s)
