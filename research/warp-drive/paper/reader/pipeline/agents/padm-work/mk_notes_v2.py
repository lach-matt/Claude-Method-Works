import os
SP = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(SP, "wrap.py"), encoding="utf-8").read())
def P(t): return wrap(" ".join(t.split()))
def Q(t): return t.strip("\n")   # verbatim block

I = []
I.append(P("""*Merge order.* P-LB is merged (commit a722cb42); the old texts of items 30–38 and 40–42 are its merged texts.
The proof files P-T78 and P-T49 must be merged before this file, or together with it: Parts A–C cite
eq:tf-lambda, eq:tf-lambda-point, prop:tf-gauge-explicit and lem:tf-lin-reduction (P-T78, its items 1 and 4), the
parts (a) and (b) of lem:iii-d-7-1 (P-T78, item 2), the explicit statement of prop:iii-f1-3-3 (P-T78, item 5) and
thm:t49-point (P-T49, item 1). Where two files change the same place, apply the combined item of this file and not
the other file's item, as listed below. The merged tree was checked on a scratch copy built in this order: the
current chapters (P-LB merged), then P-T78 items 1, 2, 4 and 5, then P-T49 items 1 and 2, then every item of this
file. The check lint.py --chapters reports one hit, the pending marker computational-1 in P-T49's rem:t49-count, which is
not this file's, and assemble.py --check reports 4647 labels and 0 problems."""))
I.append(P("""*P-LB (merged).* No P-LB statement or number changes. Its section in [[ch:explicit-constants]] cited rows c1–c3
and u5 and assumed h ∈ 𝖧; items 33–38 re-key these to row c1, (P0), (P2) and [[prop:vi-c-adm-exist]], and restate
[[thm:ec-lb-proved]] at an admissible point. The bound holds at every admissible point because (P0) contains
h ≤ 10⁻⁶: the proof of [[thm:ec-lb-proved]] uses h ≤ 10⁻⁶ in [[lem:ec-lb-ind]] and in 6Θ_η < 2·10⁻⁵, and
otherwise only (C1), (C4′) and z ∈ (0, ½]. This is why the definition carries h ≤ 10⁻⁶ rather than its two
consequences s_C > 100 and (C1), which are all that [[thm:settling]] uses: with them in its place the set could be
larger (by points with h ∈ (10⁻⁶, (1 − e_C)/200) at which (C1) holds, none of which any result of the paper
certifies), and [[thm:ec-lb-proved]] and the sentences of items 40–43 would need the qualifier "with h ≤ 10⁻⁶".
Items 30, 31, 32, 40, 41 and 42 change the words "outside" in P-LB's merged texts to "not shown to lie in", since
the definition no longer excludes the computational point."""))
I.append(P("""*P-T78.* Its items 1, 2, 4 and 5 do not overlap this file. Its items 6–10 do: apply this file's items in their
place, as follows. P-T78 item 6 (rows u3 and u4): item 21 of this file, which removes rows u2–u5 and puts row a1,
whose (P4) is P-T78's explicit criterion Λ_tf < 1 together with the tf-admissibility of □^C_b at the weights in
(1, 2) that Step 4 of the proof of prop:iii-f1-3-3 still uses. P-T78 item 7 (step (2) of [[thm:vi-c-2-1]]): item
27, the new steps (1)–(2). P-T78 item 8 ([[rem:ec-point-outside]]): item 31, Part C, which states P-T78's result at
the point (Λ_tf < 1.0111·10⁻⁴, and the tf-admissibility of □^Υ_b by lem:iii-d-7-1 (a)). P-T78 item 9
([[rem:ec-not-evaluated]]): item 32, which keeps P-T78's parenthesis "the conditions of tf-admissibility on the
gauge are explicit, [[prop:tf-gauge-explicit]]". P-T78 item 10 ([[sec:scope-constants]]): item 44, which keeps
P-T78's parenthesis "e_Υ ≤ ½ and γ_Υ ≤ ¼ suffice". P-T78's item 11 list stays true, except that the paragraph of
[[sec:iii-k-0]] it names is rewritten by item 18. P-T78's crosswalk notes for sec:vi-c-1 (rows u3 and u4) and
thm:vi-c-2-1 (step (2)) are replaced by this file's notes; its twelve new rows stand. The definition uses P-T78's
criterion in (P4) where it is enough, which is for the gauge half: the explicit inequality Λ_tf < 1 replaces the
thresholds ε_L and γ_1, and it holds whenever e_Υ ≤ ½. It is not enough alone, since Step 4 of the proof of
prop:iii-f1-3-3 still needs the tf-admissibility of □^C_b at the weights in (1, 2); so (P4) keeps that as its
second half."""))
I.append(P("""*P-T49.* Its item 7 ([[rem:ec-point-outside]]) overlaps item 31 of this file: apply item 31, which contains its
sentence as "the point also avoids the countable exclusions of [[eq:iv4-0-1]] and [[prop:iii-f1-2-3]] (e), which the
definition does not ask: h = 10⁻⁶ ∉ 𝖹, and Z_exc is empty at h = 10⁻⁶ ([[thm:t49-point]])". If P-T49 is not merged,
in Part C replace"""))
I.append("")
I.append(Q("""gives ([[prop:iii-f1-2-3]] (g)); at the point every root of real part in [−101, 5] is simple ([[prop:is-mult]]), and
the point also avoids the countable exclusions of [[eq:iv4-0-1]] and [[prop:iii-f1-2-3]] (e), which the definition
does not ask: h = 10⁻⁶ ∉ 𝖹, and Z_exc is empty at h = 10⁻⁶ ([[thm:t49-point]]). So the computational point is a point"""))
I.append("")
I.append("by")
I.append("")
I.append(Q("""gives ([[prop:iii-f1-2-3]] (g)); at the point every root of real part in [−101, 5] is simple ([[prop:is-mult]]).
So the computational point is a point"""))
I.append("")
I.append(P("""P-T49's items 2–6 and 8 do not overlap this file. Its item 5 changes the last line of the proof of
[[prop:iii-f1-2-3]] (e) ("type and degree; so each coincidence happens at at most one z, ..."), which items 3–5 of
this file do not touch. Its results do not let the definition drop or replace a further condition, because the
definition already asks none of (C2), (C3), z ∉ Z_exc and h ∉ 𝖹: thm:t49-uniform (𝖹₂ empty, (C3) at every
h ≤ 10⁻⁶, Z_exc empty wherever (C2) holds) bears only on the former rows c2 and u5, and thm:t49-point gives, at the
point, (C1)–(C4) (so (P2) a second time) and the simplicity of every indicial root, which Part C cites;
cor:t49-right is not needed. Two of P-T49's chapter texts name rows that this file removes, and should change after
it. In the remark (d) of rem:t49-sets, replace"""))
I.append("")
I.append(Q("""(d) Z_exc ([[prop:iii-f1-2-3]] (e)), written 𝖹_exc in row u5 of [[sec:vi-c-1]], is defined at an h at which (C2) and"""))
I.append("")
I.append("by")
I.append("")
I.append(Q("""(d) Z_exc ([[prop:iii-f1-2-3]] (e)) is defined at an h at which (C2) and"""))
I.append("")
I.append(P("""(the line then continues as it stands, "(C3) hold. It is the set ..."). In rem:t49-scope, replace the
first four sentences, from "**Remark {#rem:t49-scope}** (What this decides.) At the damping point, the parts of rows
c2, c3 and u5" through "and the order of choices in [[thm:vi-c-2-1]] meets no exclusion in z.", by:"""))
I.append("")
I.append(Q("""**Remark {#rem:t49-scope}** (What this decides.) At the damping point the exclusions of [[eq:iv4-0-1]] and
[[prop:iii-f1-2-3]] (e) are met, although [[def:vi-c-admissible]] does not ask them: h = 10⁻⁶ ∉ 𝖹, (C1)–(C4) hold,
and Z_exc = ∅ at h = 10⁻⁶, so z = 4·10⁻⁶ ∉ Z_exc ([[thm:t49-point]]); every indicial root of L̂_b(0) at the
computational point is simple. The computational point is not in 𝖧, because h_* ≤ 10⁻⁶ and 𝖧 is open at h_*, and
whether it is admissible is decided by the conditions that [[rem:ec-point-outside]] lists as open. Away from the
point, 𝖹₂ and Z_exc are empty and (C3) holds at every h ∈ (0, 10⁻⁶] ([[thm:t49-uniform]]), so 𝖹 = 𝖹₁ ∪ 𝖹₃ and the
choice of [[prop:vi-c-adm-exist]] meets no exclusion in z."""))
I.append("")
I.append(P("""and keep the rest of the remark ("The set 𝖹 meets I ..."). P-T49's item 8 sentence "Row u5 of [[sec:vi-c-1]]
stays true as written" lapses, as row u5 is removed."""))
I.append(P("""*P-K (not merged; its file is still changing).* Its texts say that the computational point lies outside
the set on which [[thm:settling]] is proved; after this file each should say that it is not shown to lie in it. In
every text of P-K, old and new alike, make these four substitutions and refill the lines: "which lies outside the set
on which" becomes "which is not shown to lie in the set on which" (its opening paragraph); "point, outside that set"
becomes "point, which is not shown to lie in that set" (rem:uc-data-order-limits); "which lies outside that set"
becomes "which is not shown to lie in that set" (its text 3); and "which lies outside the set where the theorem is
proved" becomes "which is not shown to lie in the set where the theorem is proved" (its text 6). Its text 8 overlaps
item 43 of this file, which changes the second line of P-K's old text: after this file, P-K's text 8 has the old
text"""))
I.append("")
I.append(Q("""d is at most an integer below 1.57157 × 10⁵⁰ and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). The
computational point is a point at which the formulas of the proof can be evaluated, and it is not shown to lie in the"""))
I.append("")
I.append(P("""and as its new text its present new text with the last line replaced by "computational point is a point at
which the formulas of the proof can be evaluated, and it is not shown to lie in the". P-K's text 2 (the line "same
formulas bound λ1 by δ, ..." of [[ch:explicit-constants]]) is not touched: item 30 of this file ends before it. P-K's
other texts do not overlap this file."""))
I.append(P("""*Other proof files.* P-CIVP, P-CIVP2, P-F123, P-G1, P-B-morawetz, P-B2-band, P-D1-cone, P-D234-residuals,
P-E-background, P-E-margins, P-F-edge, P-H-l24 and the T-files change no place that this file changes; P-CIVP and
P-CIVP2 edit [[ch:introduction]] near its lines 189–191, [[ch:theorems]] near its lines 367–374 and [[ch:scope]] near
its line 200, away from items 41–44."""))
I.append(P("""*Chapter 33 (being edited in parallel; not changed here).* Three sentences there describe the parameter set of
the paper's theorems as h ∈ 𝖧 and go stale after this file. Suggested texts, to be checked against the
chapter as it then stands. In [[sec:iv4-0]], "Every result of this chapter that names (v_C, e_C, C_0, γ_C) uses these
values, and so do all later chapters." becomes "Every result of this chapter that names (v_C, e_C, C_0, γ_C) uses
these values, and so do all later chapters, which hold as well with γ_C = h⁻¹ at every admissible point
([[def:vi-c-admissible]], [[thm:vi-c-adm-holds]])." In the opening paragraph of [[sec:s14-pa]], "it does not lie in
the set 𝖧 of [[eq:iv4-0-1]] on which the theorems of this paper are stated" becomes "it does not lie in the set 𝖧 of
[[eq:iv4-0-1]] on which [[thm:iii-e-1-1]] is stated". In [[rem:s14-eps-ind-scope]], "The theorems of this paper take
h in 𝖧 = (0, h_*) ∖ 𝖹 ([[eq:iv4-0-1]]), and h_* = min(10⁻⁶, h_0, h_tf) ≤ 10⁻⁶; so h = 10⁻⁶ is not in 𝖧, and
[[prop:s14-damping-distance]] and [[cor:s14-eps-ind-point]] are used by none of them." becomes "[[thm:iii-e-1-1]]
takes h in 𝖧 = (0, h_*) ∖ 𝖹 ([[eq:iv4-0-1]]), and h_* = min(10⁻⁶, h_0, h_tf) ≤ 10⁻⁶; so h = 10⁻⁶ is not in 𝖧.
[[prop:s14-damping-distance]] and [[cor:s14-eps-ind-point]] are used in the proof of no theorem; the first shows that
(P2) of [[def:vi-c-admissible]] holds at h = 10⁻⁶ ([[rem:ec-point-outside]])." The sentence after it, "For h ∈ 𝖧
the theorems use only 0 < ε_ind(h) ≤ δ_50, ...", stays true."""))
open(os.path.join(SP, "interactions.txt"), "w", encoding="utf-8").write("\n\n".join(x for x in I if x != "") .replace("\n\nby\n\n", "\n\nby\n\n") + "\n")

S = []
S.append(P("""*1. "s_C large" credited to (C1) (41:123–124, 42:559).* True. [[sec:iii-i10-1]] says "The condition
ℓ_I < 3/2 + s_C of [[thm:iii-g2-4-2]] is no restriction, s_C being large by (C1) of [[ch:s15]]", and the setting of
[[ch:s23]] says "[[eq:iii-g3-1-2]] holds, s_C being large by (C1)". (C1) is a statement about the indicial roots of
□^C_b, and no proof in the chapters derives s_C > 100 from it; by [[lem:iii-f1-2-2]] it gives at vector type 1 only
−1 − 2γ_Cv_C < −C_0, that is γ_Cv_C > 49.5, so s_C = (1 − e_C)γ_Cv_C > 49.49 at v_C = ½. The inequality s_C > 100
is the explicit condition of [[sec:iii-f-1]] (row c4, now a consequence of (P0)). Items 15 and 17 cite it."""))
S.append(P("""*2. 𝖹₂ and 𝖹₃ in row c2.* True. Row c2 removes from 𝖧 the sets 𝖹₂ and 𝖹₃ of [[prop:np-10-52]] (ii)–(iii),
and [[sec:s14-simple]] defines them at z := 4e_Υγ_Υ² = 4·10⁻⁶, "(e_Υ, γ_Υ) = (1/100, 1/100) ... the constants of the
gauge modification"; but step (1) of [[thm:vi-c-2-1]] chose h ∈ 𝖧 before the gauge of step (2), which was any gauge
below the thresholds. For a gauge with z ≠ 4·10⁻⁶ the two sets were a countable excision that gave nothing: the
simplicity and the constant ε_ind at the chosen gauge came from [[prop:iii-f1-2-3]] (e) and (f). Under the definition
𝖧 enters only through [[prop:vi-c-adm-exist]], as one way to produce admissible points; and P-T49
(thm:t49-uniform) shows 𝖹₂ = ∅."""))
S.append(P("""*3. [[sec:iii-k-0]] (46:92) names [[prop:iii-d1-4-1]] and [[prop:iii-f1-3-3]] but not [[lem:iii-d-7-1]].* True,
and consistent with the audit: [[lem:iii-d-7-1]] (now its part (b)) enters only the proof of [[prop:iii-d1-4-1]].
Item 18 rewrites that paragraph."""))
S.append(P("""*4. A further point found while tracing the roots (not repaired; outside the lead).* [[lem:iii-i11-2-1]]
(41:575–590) builds E′ from "the indicial roots of L̂_b(0) ([[prop:iii-f1-2-3]]) with real part in (q − 2, q′ − 2)"
and says "Below the real part 3 the only such root is 2 (of type s0: the mass)", listing in its proof the roots 2, 3,
1 + λ^Υ, 4, 5 and l + 2. The list omits the roots ι^C_(·,+) − 1 that come from □^C, which have real part > 1 and
can lie below 3: [[lem:ec-lb-ind]] gives, for every h ≤ 10⁻⁶, the root ι₂(h) − 1 ∈ (1, 1 + 40h/13) of L̂_b(0) at
scalar type 2, and at h = 10⁻⁶ [[lem:s14-scalar-zero]] and [[prop:s14-damping-distance]] put further roots of C and
of P_l in (2, 3), that is entries ι − 1 in (1, 2). Unless their coefficients are shown to vanish, E′ contains them,
and the lemma's last sentence ("in u-exponents at level j these are Λ-valued") and its uses in [[ch:s22]] need to
account for them. This does not involve simplicity and is reported for the coordinator."""))
S.append(P("""*5. A small point in the setting of [[sec:iii-d2-1]].* "Fix γ_(Υ,H) ∈ (0, ϵ_0] and then ... e_Υ ∈ (0, ϵ_1] and
0 < |γ_Υ| < ϵ_1 as in [[prop:iii-d1-4-1]], so that z ∈ (0, ½]" needs 4ϵ_1³ ≤ ½, which [[prop:iii-d1-4-1]] does not
state. At an admissible point (P0) gives z ∈ (0, ¼), so nothing depends on it."""))
open(os.path.join(SP, "side.txt"), "w", encoding="utf-8").write("\n\n".join(S) + "\n")
print("ok")
