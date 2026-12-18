#!/usr/bin/env python3
"""Write the draft P-XITH.md from the pieces. Scratch use only."""
import hashlib, json, os, sys

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
from gen import wrap  # noqa: E402  (re-runs gen, which is idempotent)

p = json.load(open(os.path.join(S, "pieces.json"), encoding="utf-8"))
new87 = open(os.path.join(S, "new87.md"), encoding="utf-8").read()
md5_new = hashlib.md5(new87.encode("utf-8")).hexdigest()[:8]
n_new = new87.count("\n") + (0 if new87.endswith("\n") else 1)

out = []


def para(text):
    out.extend(wrap(text))
    out.append("")


def block(lines):
    out.extend(lines)
    out.append("")


block(p["lemma"])
out.append("### Placement")
out.append("")
para("This part, the check and the crosswalk rows below are instructions and notes for merging; they are not chapter "
     "text. Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 50f7165b, where sec:tl5-hftheta (Section "
     "57.37) and sec:tl5-hfxi (Section 57.38) are merged (the chapter 10,292 lines, md5 bd58f9c6). Line numbers serve "
     "only to find the place.")
para("*1. Where the lemma goes.* The lemma above (label lem:tl5-hfxi-theta) is inserted in sec:tl5-hfxi after the last "
     "line of [[lem:tl5-hfxi-choices]] (line 10273, ending \"in every interval that contains these. ∎\") and before "
     "the first line of [[rem:tl5-hfxi-what]] (line 10275), with one blank line on each side. Before the remark rather "
     "than after it: the remark says what the evaluation may use, item 3 gives it the sentence for "
     "[[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]], and that sentence cites the lemma. One new lemma rather than "
     "sentences appended to the four lemmas: [[lem:tl5-hfxi-thresholds]], [[lem:tl5-hfxi-rates]], "
     "[[lem:tl5-hfxi-data]] and [[lem:tl5-hfxi-choices]] keep their texts, and the only printed number that moves is "
     "that of the remark (item 5).")

op_old, op_new = p["op_old"], p["op_new"]
para("*2. The opening of [[sec:tl5-hfxi]] (lines 9898–9910).* It names [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] only. "
     "Old:")
block(op_old)
para("New (18 lines in place of 13: the first two old lines become three, which add \", and of [[thm:tl5-hftheta4]] "
     "and [[thm:tl5-hftheta]],\" to the first sentence; the ten old lines 9900–9909 are kept as they are; the last old "
     "line becomes five, which add one sentence and extend the last):")
op_at = len(out) + 1
block(op_new)

rm_old, rm_new = p["rm_old"], p["rm_new"]
para("*3. [[rem:tl5-hfxi-what]] (line 10283).* One sentence is added after \"and form every constant with that 𝔰₁^Ξ.\"; "
     "the old line's next sentence starts a line of its own, and lines 10284–10292 are unchanged. Old:")
block(rm_old)
para("New (six lines in place of one; at most 120 characters, 119 resolved):")
rm_at = len(out) + 1
block(rm_new)

para("*4. The pointer line at the end of [[rem:tl5-hftheta-what]] (line 9894).* It says that sec:tl5-hfxi concerns "
     "[[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]], directly after the remark on [[thm:tl5-hftheta4]] and "
     "[[thm:tl5-hftheta]]. Old:")
block(p["ptr_old"])
para("New (two lines in place of one, of 113 and 93 characters, 103 and 72 resolved):")
ptr_at = len(out) + 1
block(p["ptr_new"])
para("This item may be left out without changing anything else. The crosswalk row of [[rem:tl5-hftheta-what]] is left "
     "as it is, as the row of [[rem:tl5-hfpsi-what]] was when pointer lines were added to that remark.")

para("*5. Numbers.* Merged at HEAD 50f7165b, the lemma is Lemma 57.305, and [[rem:tl5-hfxi-what]] moves from Remark "
     "57.305 to Remark 57.306. That is the only printed number that changes: the assembler's map of labels to printed "
     "numbers, taken before and after the merge, differs in that one entry and the new label (5,439 labels before, "
     "5,440 after). The lemma has no labelled display, so no display number is taken or moved (the last display of the "
     "chapter stays (57.218)); no section number moves. The chapter grows from 10,292 to %s lines: sec:tl5-hfxi at "
     "87:9897–%s, the lemma at 87:10281–10442, the remark at 87:10444–%s." % (f"{n_new:,}", n_new, n_new))
para("*6. The concurrent draft on the residual.* No line of [[lem:tl5-hfxi-residual]] or [[def:tl5-hfxi-terms]] is "
     "touched, nor the remark's sentence on the residual (lines 10286–10288); the nearest changed line of the remark is "
     "10283. Of the opening, item 2 keeps lines 9900–9909, among them the sentence on the residual (9905–9906), byte "
     "for byte. If that sentence is changed first, item 2 applies with the changed lines in place of 9900–9909.")
para("*7. Names.* The lemma introduces no index letter; Ξ is that of sec:tl5-hfxi and Θ that of sec:tl5-hftheta. Its "
     "local names X^(Θ,Ξ), P^Ξ, R^Ξ, A_Θ^Ξ, Y_Θ^Ξ, 𝔰_*^(Θ,Ξ) and 𝔰_θ′ occur nowhere else in the chapter, and 𝔵′ is used "
     "as in the proof of [[lem:tl5-hfxi-thresholds]] (a). The lower bounds m₁ and m₂ of (b) are local to the lemma; "
     "the same names occur once in the chapter, at 87:4964, as counts of monomials local to that proof (checked by "
     "search after the heading of sec:tl5-hf).")
para("*8. Checked.* In a scratch copy of the reader tree at HEAD 50f7165b with items 1–4 merged (the chapter %s lines, "
     "md5 %s): the lint of the chapters reports 0 hits (5,440 labels); the assembler check reports 0 problems; the "
     "in-memory check of the assembled text prints [] 0. Every new or changed line has at most 120 characters, and at "
     "most 120 once its labels resolve; the one line of 121 characters in item 2's new text is the old line 9906, "
     "kept." % (f"{n_new:,}", md5_new))

out.append("### Check against the theorems with index Θ")
out.append("")
para("Not chapter text. Each of the four statements was held, step by step, against [[thm:tl5-hftheta4]], "
     "[[thm:tl5-hftheta]] and what they add to the theorems with index ψ: [[lem:tl5-hftheta-quasi]], "
     "[[lem:tl5-hftheta-small]], [[lem:tl5-hftheta-rec]], [[def:tl5-hftheta-constants]] and the four changes of the "
     "proof of [[thm:tl5-hftheta4]].")
para("*The suprema.* With 𝔰₁ free under [[eq:tl5-hftheta-s1]]: (1) [[eq:tl5-hftheta-s1]] contains sup k₃, in its "
     "second condition only, which is 𝔵^z < 1, and the two infima of 𝔰_(θ,Θ); 𝔰_♭ is chosen, c_* = f(−u*)/2 and κ_m "
     "are explicit, and the term 1/(2 sup k₃) of 𝔰₀ and the factor 1/2 of 𝔰₀/2 are gone. (2) 𝔵^z contains sup k₃, 𝔵^ψ "
     "sup k₃^ψ, and 𝔵^ψ_q (N = 4) sup k₃^ψ(ν). (3) X^Θ of [[eq:tl5-hftheta-rec]] has no supremum of its own: k₁^D = "
     "𝔨_♯ K_rec and k₁^(j,μ,p) are functions of the point and 𝒟_g, 𝒥_g are norms of the solution, so a supremum enters "
     "it only through 𝔵^ψ; its companion P = k₂^z ϱ/(1 − 𝔵^z) carries sup k₃ through 𝔵^z. Each may be replaced by an "
     "upper bound, the infima by lower bounds, with every conclusion of existence kept: (a) and (b). The last claims "
     "of the theorems compare the exact constants at 𝔰₁ = 𝔰₁^v and stand as stated; their form with bounds is (d).")
para("*The two comparisons that [[lem:tl5-hftheta-small]] excepts.* These are 𝔵^z ≤ 2𝔵/3 ≤ 1/6 of "
     "[[lem:tl5-hfz-abs]] and C₁^z ≤ C₁^x, C_(1,ϱ)^z ≤ C_(1,ϱ) of [[lem:tl5-hfz-c1]]. The bounds version does not meet "
     "them in general: 𝔵^(z,Ξ) is any number of [𝔵^z, 1); the exact 𝔵^z formed with a free 𝔰₁ ≤ 1/8 is (5/8) "
     "(1 − 𝔰₁)⁻¹ 𝔰₁ sup k₃ ≤ (5/7) 𝔰₁ sup k₃, while 𝔵^z ≤ (2/3) 𝔰₁ sup k₃ needs 𝔰₁ ≤ 1/16; and (k + 2𝔵)/(1 − 𝔵) ≤ 2(k + 1) fails for 𝔵 > 1/2. It does not need "
     "them: the proof of [[lem:tl5-hftheta-small]] shows that they enter only comparisons of constants, and the proof "
     "of [[thm:tl5-hftheta4]] uses 𝔵^z ≤ 1/6 only in its last claims, to show that 𝔰₁^v satisfies "
     "[[eq:tl5-hftheta-s1]], which concerns the exact 𝔵^z formed with 𝔰₁^v. Part (d), the comparison an evaluation "
     "wants, sets the constants with index Θ against those with index ψ formed with the same numbers, and needs only "
     "𝔵^(ψ,Ξ) ≤ 𝔵^(z,Ξ) and the monotonicity of the last claims. When 𝔰₁ is a number 𝔰₁^Ξ of "
     "[[lem:tl5-hfxi-thresholds]] (b), 𝔵^(z,Ξ) ≤ 1/6 does hold, by that part.")
para("*[[lem:tl5-hfxi-thresholds]].* Carries over, as (a)–(d). What changes: 𝔰₁ is free, so no threshold has to be "
     "formed from bounds, only the conditions on 𝔰₁ verified; the cap is 𝔰_♭, not 𝔰_♭/2; 𝔰₁ ≤ 1/(4k₃^Ξ) becomes "
     "𝔰₁ < 8/(8 + 5k₃^Ξ), that is 𝔵^(z,Ξ) < 1 in place of 𝔵^(z,Ξ) ≤ 1/6, larger by the factor 32k₃^Ξ/(8 + 5k₃^Ξ), "
     "which tends to 6.4 for large k₃^Ξ; the cap 𝔰_θ^Ξ may be as large as 𝔰_(θ,Θ) ≥ (2√2 + 1) 𝔰_(θ,v), a lower bound "
     "of which (2√2 + 1) times any 𝔰_θ^Ξ of [[lem:tl5-hfxi-thresholds]] (b) gives; X^Θ takes 𝔵^(ψ,Ξ), its induction "
     "closing with any upper bounds 𝔵^(ψ,Ξ), 𝔵^(z,Ξ) < 1; the recovery numbers are formed with 𝔥 = 𝔰₁ ≤ 1/8, for "
     "which the monotonicity of [[lem:tl5-hfxi-thresholds]] (c) holds as its proof is on [0, 1).")
para("*[[lem:tl5-hfxi-rates]] (c).* Carries over as it stands, (e): hypothesis (b) of the theorems with index Θ is "
     "that of those with index ψ, and 𝔅_N, E_o^N, E_i^N are formed from the background and the couplings at H = 0 "
     "([[def:tl5-hf-blocks]], [[def:tl5-hf-coupling]]); θ̂₁, θ̂₂ and the cap enter Steps 2 and 3 through "
     "[[lem:tl5-hfv-close]] in the form of [[lem:tl5-hftheta-quasi]] (c), not hypothesis (b).")
para("*[[lem:tl5-hfxi-data]].* Carries over with index Θ and the threshold 𝔰₁, (f); δ_w enters only A_Θ, as it "
     "entered only A_ψ. Part (b), on δ_w and the data on N, holds as it stands.")
para("*[[lem:tl5-hfxi-choices]].* Carries over, (g). The one point to check was the range υ ∈ [1/7, 7] of "
     "[[lem:tl5-hfr-low]] when 𝔥 = 𝔰₁ may be as large as 1/8 rather than 𝔰₁^v ≤ 1/16: its proof uses of 𝔥 only "
     "𝔨_♯² > 4𝔨_tr², which holds for every 𝔥 < 1. The three lemmas with index Θ use none of υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫, "
     "and [[def:tl5-hftheta-constants]] joins the constants the proof names.")
para("*What does not carry over.* Nothing of the four statements fails. Not stated, because not true in general: "
     "𝔵^(z,Ξ) ≤ 1/6 and the two comparisons above for the numbers of (a); a comparison of constants with index Θ formed "
     "with some bounds against constants with index ψ formed with other bounds (only the same numbers, (d)). An "
     "evaluation whose 𝔵^(ψ,Ξ) exceeds its 𝔵^(z,Ξ) may use min(𝔵^(ψ,Ξ), 𝔵^(z,Ξ)) instead, which still satisfies "
     "[[eq:tl5-hfxi-x]] as k₃^ψ ≤ k₃ at every point; this is a note here, not a statement of the lemma.")

out.append("### Crosswalk rows")
out.append("")
para("Rows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs, in chapter order; the line "
     "numbers are those of this file. The row of lem:tl5-hfxi-theta is new and goes after that of "
     "lem:tl5-hfxi-choices; the rows of sec:tl5-hfxi and rem:tl5-hfxi-what replace the present ones, adding this file "
     "as a second source:")
T = "\t"
rows = [
    ["sec:tl5-hfxi",
     "paper/reader/proofs/P-RIG0.md@2a368a83:1; paper/reader/proofs/P-XITH.md@PENDING:%d" % op_at,
     "P-RIG0, section; P-XITH, Placement 2",
     "new; at the end of ch:ten-l5, after rem:tl5-hfpsi-what (after P-GRD23's section if that is merged); what an "
     "evaluation of the constants of thm:tl5-hfpsi4 and thm:tl5-hfpsi by upper bounds on cells needs; changes no "
     "constant; opening extended to thm:tl5-hftheta4 and thm:tl5-hftheta, for which lem:tl5-hfxi-theta states the "
     "thresholds, rates (c), data and choices (P-XITH)"],
    ["lem:tl5-hfxi-theta", "paper/reader/proofs/P-XITH.md@PENDING:1", "P-XITH, Lemma",
     "new; in sec:tl5-hfxi before rem:tl5-hfxi-what; (a) thm:tl5-hftheta4/thm:tl5-hftheta hold with any s_1 <= "
     "min(s_flat, c_* k_m/2, s_(theta,Theta)) and any x^(z,Xi), x^(psi,Xi), x^(psi,Xi)_q in [0,1) above the right "
     "sides of eq:tl5-hfxi-x formed with s_1, used wherever x^z, x^psi, x^psi_q enter (X^Theta with x^(psi,Xi), the "
     "parts with rho with x^(z,Xi)); s_1 then satisfies eq:tl5-hftheta-s1; no comparison of constants used "
     "(x^(z,Xi) <= 1/6, x^z <= 2x/3 of lem:tl5-hfz-abs, C_1^z <= C_1^x of lem:tl5-hfz-c1 neither assumed nor "
     "needed); (b) from k_3^Xi >= sup k_3 and s_theta^Xi <= s_(theta,Theta): s_1 <= min(s_flat, c_* k_m/2, "
     "s_theta^Xi) with s_1 < 8/(8 + 5 k_3^Xi); s_theta^Xi = min(vartheta_1 m_1, vartheta_2 m_2) or (2 sqrt2 + 1) "
     "s_theta' with s_theta' <= s_(theta,v); the x's of lem:tl5-hfxi-thresholds (b) formed with s_1; every s_1^Xi of "
     "lem:tl5-hfxi-thresholds (b) qualifies; (c) monotone in s_1; (d) with s_1 = s_1^Xi and x^(psi,Xi) <= x^(z,Xi) "
     "each constant with index Theta is at most its index-psi counterpart formed with the same numbers, so the "
     "hypotheses of lem:tl5-hfxi-thresholds (a) imply those of (a); (e) lem:tl5-hfxi-rates (c), (f) "
     "lem:tl5-hfxi-data (index Theta, threshold s_1) and (g) lem:tl5-hfxi-choices (recovery lemmas with h = s_1) "
     "hold for thm:tl5-hftheta4 and thm:tl5-hftheta"],
    ["rem:tl5-hfxi-what",
     "paper/reader/proofs/P-RIG0.md@2a368a83:380; paper/reader/proofs/P-XITH.md@PENDING:%d" % rm_at,
     "P-RIG0, Remark; P-XITH, Placement 3",
     "what the evaluation may use; s_1^Xi enters in the other direction only through eta_0 < s_1^Xi and s_*^psi < "
     "s_1^Xi; for thm:tl5-hftheta4 and thm:tl5-hftheta the same with s_1 and s_*^Theta, x^(psi,Xi) entering X^Theta "
     "increasingly; the conditions of lem:tl5-hfxi-theta (b) put s_flat for s_flat/2, s_1 < 8/(8 + 5 k_3^Xi) for "
     "s_1 <= 1/(4 k_3^Xi), a cap up to s_(theta,Theta); x^(z,Xi) <= 1/6 not needed (P-XITH)"],
]
for r in rows:
    out.append("    " + T.join(r))
out.append("")

text = "\n".join(out)
open(os.path.join(S, "P-XITH.md"), "w", encoding="utf-8").write(text)
print("lines", text.count("\n"), "op_at", op_at, "rm_at", rm_at, "ptr_at", ptr_at)
