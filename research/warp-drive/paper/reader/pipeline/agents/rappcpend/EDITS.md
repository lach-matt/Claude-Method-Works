# EDITS: the corrected edit list for APPC-PEND (reader R-APPCPEND)

Base: branch ccr-af9edcf6-9a60sz at 6aa2658e; proofs/P-APPC2.md md5 b9a9c802 (1,455 lines); chapters/98-references.md
md5 605cc07f (195 lines). Every block below is exact: copy it byte for byte (the fences are not part of it). Each old
text occurs exactly once in its file (counted below on the base). The report's blocks E2, E3, E5 and P1–P3 are
rewrapped to its indentation and occur only up to line breaks (m1); these are the file's own line breaks.

Apply E1–E6 in any order (they do not overlap). Tested: a scratch tree from git archive 6aa2658e with the fixed copy
P-APPCPEND.fixed.md (md5 2bbf8082) merged into chapter 87 by its Placement, Appendix C (lines 1 to the last line of
sec:appc-spot of P-APPC2 after E1–E6) as chapters/97-approximant.md, and R1–R2 in chapter 98: lint --chapters 63 files,
5502 labels, 7 hits (the seven computational pending markers); assemble --check 5502 labels, 0 problems; the in-memory
check [] 14 (the same seven, each as pending and as unresolved). P-APPC2 after E1–E6: md5 c54cb18e, 1,456 lines.

## 1. proofs/P-APPC2.md, appendix text

### E1. marker 1, [[pending:lem-tl5-cip-axis]], lines 136–139 (proof of lem:appc-approximant (a)). As the writer's, byte-exact.

Old (occurs 1 time in P-APPC2.md):

```text
because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1 and x = 1 and b = (1 − x²)s
([[pending:lem-tl5-cip-axis]]); its form is the double-null form, and the invariances hold for every metric of the
class. (b) Each correction is (v − 1/2)^κ times a smooth function, and m, n, s vanish for the seed. (c) is the
definition. ∎
```

New:

```text
because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n vanish at x = −1 and x = 1 and b = (1 − x²)s
([[lem:tl5-cip-fields]], in the coordinates (u, v)); its form is the double-null form, and the invariances hold for
every metric of the class. (b) Each correction is (v − 1/2)^κ times a smooth function, and m, n, s vanish for the
seed. (c) is the definition. ∎
```

### E2. marker 4, [[pending:appc-evolution-identity]], lines 693–698 (rem:appc-rhs-origin reduced to its last two sentences). The writer's, with "(c)" made "(c) of [[def:appc-cell]]" (n6).

Old (occurs 1 time in P-APPC2.md):

```text
**Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) In exact arithmetic, with exact jets of a metric of the
class, X_R, X_m, X_n, X_W and X_s are the values of ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and ∂_v²s determined by the five
equations f̃_11 − f̃_xx = 0, f̃_22 − f̃_xx = 0, f̃_xx = 0, f̃_ln = 0 and f̃_lx = 0 of [[eq:appc-regular]], the first two
divided by 1 + x and 1 − x, which divide them as polynomials [[pending:appc-evolution-identity]]. This is why a fixed
point of the cell maps approximates the solution of the characteristic problem. Neither the definition of ĝ nor its
certificate uses it.
```

New:

```text
**Remark {#rem:appc-rhs-origin}** (What the sequence evaluates.) The rule follows the characteristic problem through
(c) of [[def:appc-cell]], whose outputs X_R, X_m, X_n, X_W and X_s stand for ∂_u∂_vR, ∂_u∂_vm, ∂_u∂_vn, ∂_u∂_vW and
∂_v²s; this is why a fixed point of the cell maps approximates the solution of the characteristic problem. Neither the
definition of ĝ nor its certificate uses it.
```

### E3. marker 5, [[pending:ref-ieee-754]], line 716 (def:appc-short). As the writer's; the old text is one line of the file.

Old (occurs 1 time in P-APPC2.md):

```text
defined these are the operations of the binary64 format of the IEEE standard [[pending:ref-ieee-754]], with rounding to
```

New:

```text
defined these are the operations of the binary64 format of the IEEE standard [IEEE19], with rounding to
```

### E4. marker 6, [[pending:ref-fips-180-4]], line 871 (def:appc-digest). As the writer's.

Old (occurs 1 time in P-APPC2.md):

```text
of the Secure Hash Standard [[pending:ref-fips-180-4]] applied to the sequence of its character numbers, one byte per
```

New:

```text
of the Secure Hash Standard [NIST15] applied to the sequence of its character numbers, one byte per
```

### E5. markers 2 and 3, lines 1207–1211 (sec:appc-norm). The writer's, with the bound stated as sums of products of suprema (n5) and the formula with τ₁, τ₂ removed (m2).

Old (occurs 1 time in P-APPC2.md):

```text
every quantity that argument uses: the derivatives in (u, v, x) follow by [[eq:tl5-chain]] with the element's chart, and
the Lie derivatives of Ric(ĝ) along the commutation fields of the level-K estimate, weighted by μ^(|I|/2), are explicit
combinations of these derivatives, of f_ab themselves and of the fields' jets, as [[pending:lem-tl5-f3-residual]] states.
With the weight φ of the weighted norm, whose rates are those of [[pending:lem-tl5-l7-rates]], the target of element (i,
j) is
```

New:

```text
every quantity that argument uses: the derivatives in (u, v, x) follow by [[eq:tl5-chain]] with the element's chart, and
the Lie derivatives of Ric(ĝ) along the commutation fields of the level-K estimate, weighted by μ^(|I|/2), are bounded
on U_ij by sums of products of the suprema over U_ij of these derivatives with suprema there of explicit functions of
the fields' jets and of the point ([[lem:tl5-hf-residual]], whose hypothesis on the f̃_ab holds by
[[lem:appc-regular]]). With the weight φ of the weighted norm, formed as in [[prop:tl5-hf-linear]] from its admissible
rates a_o, a_i ([[def:tl5-hf-norm]]; at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpsi4]]),
the target of element (i, j) is
```

### E6. new: eq:appc-target and the sentence after it, lines 1213–1217 (m3). φ is defined only on the tilted domain.

Old (occurs 1 time in P-APPC2.md):

```text
    f_ij := f e^(φ_ij/2),   φ_ij := min over U_ij of φ,                                                 {#eq:appc-target}

where f is the target of the case ([[sec:appc-outcomes]]); since e^(−φ/2) ≤ e^(−φ_ij/2) on U_ij, a pointwise bound f_ij
on U_ij for every element gives the weighted norm of the residual at most the bound that f gives with φ ≡ 0 on the
whole region.
```

New:

```text
    f_ij := f e^(φ_ij/2),   φ_ij := min of φ over the points of U_ij in the tilted domain,              {#eq:appc-target}

where f is the target of the case ([[sec:appc-outcomes]]) and the tilted domain is that of [[def:tl5-wg-domains]], on
which φ is defined and the weighted norm is taken; an element with no point of U_ij in it needs no target f_ij. Since
e^(−φ/2) ≤ e^(−φ_ij/2) at the points of U_ij in the tilted domain, a pointwise bound f_ij on U_ij for every element
gives the weighted norm of the residual at most the bound that f gives with φ ≡ 0 on the whole region.
```

## 2. chapters/98-references.md

### R1. Insert the new entry immediately before the line below (which occurs 1 time); the line itself is kept.

```text
- [IK03] A. Ishibashi, H. Kodama, *Stability of higher-dimensional Schwarzschild black holes*, Prog. Theor. Phys. 110
```

Inserted before it:

```text
- [IEEE19] Microprocessor Standards Committee of the IEEE Computer Society, *IEEE Standard for Floating-Point
  Arithmetic*, IEEE Std 754-2019 (revision of IEEE Std 754-2008), IEEE, Piscataway, NJ (2019).
  doi:10.1109/IEEESTD.2019.8766229
```

### R2. Insert the new entry immediately before the line below (which occurs 1 time); the line itself is kept.

```text
- [Poi02] E. Poisson, *A reformulation of the Barrabès–Israel null-shell formalism*, preprint (2002).
```

Inserted before it:

```text
- [NIST15] National Institute of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information
  Processing Standards Publication 180-4, U.S. Department of Commerce, Washington, DC (2015).
  doi:10.6028/NIST.FIPS.180-4
```

R1 is the writer's [IEEE19]. R2 is the writer's [NIST15] with "Gaithersburg, MD" replaced by "Washington, DC", the
publisher location of the DOI's Crossref record; the Department of Commerce is not in Gaithersburg (n7).

## 3. Optional: P-APPC2's own Placement and crosswalk (not appendix text)

### P1. Placement item 2, its first two bullets (lines 1283–1288). The writer's, byte-exact.

Old (occurs 1 time):

```text
- [[pending:lem-tl5-cip-axis]], [[pending:lem-tl5-f3-residual]] and [[pending:lem-tl5-l7-rates]]: as in the draft.
- [[pending:appc-evolution-identity]] (in [[rem:appc-rhs-origin]]): the identity that the sequence of (c) of
  [[def:appc-cell]] evaluates, in exact arithmetic, the solution of the five equations named there for the five second
  derivatives. Neither the definition nor the certificate uses it; it needs a written derivation from [[eq:appc-regular]]
  (exact divisions by 1 ± x and the solution of a 4 × 4 system of determinant −1/(Ω⁸R)), or the remark can be reduced
  to its last two sentences.
```

New:

```text
- The axis lemma, the residual along the commutation fields and the rates are cited: [[lem:tl5-cip-fields]] and
  [[lem:tl5-hf-residual]] are new lemmas of chapter 87 (proof file P-APPCPEND, merged with or before this appendix), and
  the weight with its rates is that of [[prop:tl5-hf-linear]], [[def:tl5-hf-norm]], [[def:tl5-hf4-constants]] and (b) of
  [[thm:tl5-hfpsi4]]. [[rem:appc-rhs-origin]] is reduced to its last two sentences: the identity it stated has no
  written derivation of the sequence of (c) itself, and neither the definition nor the certificate uses it.
```

### P2. Placement item 2, its last two bullets (lines 1327–1332). The writer's, byte-exact.

Old (occurs 1 time):

```text
- [[pending:ref-ieee-754]]: a bibliography entry for the IEEE standard, for example "[IEEE19] IEEE Standard for
  Floating-Point Arithmetic, IEEE Std 754-2019", cited as [IEEE19]. (A title quoted in the references is exempt from the
  word list of the lint; elsewhere the text says "binary64 format" and defines the arithmetic itself.)
- [[pending:ref-fips-180-4]]: a bibliography entry for the Secure Hash Standard, for example "[NIST15] National Institute
  of Standards and Technology, *Secure Hash Standard (SHS)*, Federal Information Processing Standards Publication 180-4
  (2015)", added to the references and cited as [NIST15].
```

New:

```text
- [IEEE19] and [NIST15] are cited; their entries are added to the references (item 3).
```

### P3. The crosswalk row of rem:appc-rhs-origin (line 1403). The writer's, byte-exact (tab-separated).

Old (occurs 1 time):

```text
    rem:appc-rhs-origin	paper/reader/proofs/P-APPC2.md@PENDING:693	P-APPC2, Remark	the sequence is the axis-regular evolution system (pending identity); not used
```

New:

```text
    rem:appc-rhs-origin	paper/reader/proofs/P-APPC2.md@PENDING:693	P-APPC2, Remark	what the outputs of the sequence stand for; not used (the identity with the axis-regular evolution system not stated)
```

### P4. Placement item 3, its last sentence (lines 1355–1356): the sentence P2's "(item 3)" points to (n9).

Old (occurs 1 time):

```text
[[sec:tl5-beyond]] will cite [[app:approximant]] when the continuation theorem is stated; that change belongs to the
file that states it.
```

New:

```text
[[sec:tl5-beyond]] will cite [[app:approximant]] when the continuation theorem is stated; that change belongs to the
file that states it. The appendix cites [[lem:tl5-cip-fields]] and [[lem:tl5-hf-residual]], so the proof file P-APPCPEND
is merged with or before it, and the bibliography entries [IEEE19] and [NIST15] (report APPC-PEND, section 2.2) are added
to the references.
```

### P5. The crosswalk row of eq:appc-target (line 1453), for E6 (tab-separated).

Old (occurs 1 time):

```text
    eq:appc-target	paper/reader/proofs/P-APPC2.md@PENDING:1213	P-APPC2, display	kept from P-APPC
```

New:

```text
    eq:appc-target	paper/reader/proofs/P-APPC2.md@PENDING:1213	P-APPC2, display	kept from P-APPC; the minimum taken over the points of U_ij in the tilted domain, where phi is defined
```

## 4. Crosswalk line numbers of P-APPC2 after E1–E6

E2 removes two lines, E5 adds two, E6 adds one; E1, E3, E4 keep the count. So the rows up to rem:appc-rhs-origin (693)
are unchanged; the rows from sec:appc-iteration (700 → 698) through eq:appc-certificate (1203 → 1201) decrease by 2
(49 rows); eq:appc-target stays at 1213; sec:appc-outcomes 1219 → 1220 and sec:appc-spot 1236 → 1237. P-APPC2 with
E1–E6, P1–P5 and these row numbers: md5 9986b695, 1,452 lines. The rows that change:

```text
sec:appc-iteration	700 -> 698
def:appc-short	705 -> 703
eq:appc-short	712 -> 710
def:appc-iteration	719 -> 717
sec:appc-segments	755 -> 753
def:appc-resample	757 -> 755
def:appc-handoff	768 -> 766
rem:appc-segments	776 -> 774
sec:appc-rule-output	783 -> 781
def:appc-element-values	785 -> 783
eq:appc-rule-z	804 -> 802
sec:appc-parameters	810 -> 808
sec:appc-rule-properties	825 -> 823
rem:appc-rule-defined	827 -> 825
rem:appc-rule	836 -> 834
rem:appc-picard	844 -> 842
sec:appc-digest	850 -> 848
def:appc-canonical	855 -> 853
def:appc-digest	870 -> 868
eq:appc-sums	878 -> 876
rem:appc-digest	883 -> 881
sec:appc-regular	894 -> 892
eq:appc-checked	908 -> 906
eq:appc-hat	913 -> 911
eq:appc-sigma	921 -> 919
lem:appc-regular	923 -> 921
eq:appc-regular	930 -> 928
eq:appc-sing	968 -> 966
sec:appc-certification	1006 -> 1004
sec:appc-exact	1016 -> 1014
lem:appc-reexpand	1021 -> 1019
sec:appc-seed	1031 -> 1029
eq:appc-seed-eq	1035 -> 1033
eq:appc-seed-jets	1042 -> 1040
lem:appc-seed-holo	1048 -> 1046
lem:appc-newton	1056 -> 1054
sec:appc-box	1069 -> 1067
lem:appc-analytic	1087 -> 1085
lem:appc-majorant	1102 -> 1100
lem:appc-coefficients	1116 -> 1114
eq:appc-ealpha	1122 -> 1120
prop:appc-element-bound	1142 -> 1140
eq:appc-element-bound	1148 -> 1146
sec:appc-overlaps	1163 -> 1161
eq:appc-delta	1167 -> 1165
lem:appc-lipschitz	1172 -> 1170
prop:appc-overlap	1184 -> 1182
sec:appc-norm	1199 -> 1197
eq:appc-certificate	1203 -> 1201
sec:appc-outcomes	1219 -> 1220
sec:appc-spot	1236 -> 1237
```

## 5. The new proof file

Use P-APPCPEND.fixed.md (md5 2bbf80829709e0488cebadb5d54be881, 222 lines) in place of proofs/P-APPCPEND.md (md5
39b8b421). Its Block 1 is one line longer (n1), so its crosswalk rows read 6, 65, 82 and 95 (they are updated in it).
Merged by its Placement, chapter 87 becomes 9,641 lines, md5 0061f4d3; chapter 98 after R1–R2 has 201 lines, md5
41ba2c47. lem:tl5-cip-fields is Lemma 57.46, lem:tl5-hf-residual Lemma 57.126, its displays (57.70) and (57.71).
