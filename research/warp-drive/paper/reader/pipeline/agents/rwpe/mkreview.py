import sys
S = sys.argv[1]
t = open(S + '/rwpe/R-WPE.draft.md', encoding='utf-8').read()
R = [
 ("**CONFIRMED WITH THE FIXED COPY.** Every figure I re-derived reproduces: the 108 md5s",
  "**CONFIRMED WITH THE FIXED COPY.** Every figure I re-derived reproduces, apart from two estimates carried from rounded\ninputs (m6): the 108 md5s"),
 ("their φ costs, and [[C8VERDICT]].",
  "their φ costs, and the evaluator's output for (1, D_A) with the R1c depth-2 rates, re-run and identical to WPE's."),
 ("(`code_fix/selftest_fix.py`, [[SELFTESTFIX]])",
  "(`code_fix/selftest_fix.py`, 21 PASS, 0 failures)"),
 ("(`code_fix/chk_ratemin_fix.py`, [[CHKFIX]])",
  "(`code_fix/chk_ratemin_fix.py`: 0 cells in either rate; α_ℓ differs from WPE's in 1,479 cells and β_ℓ in 1,449)"),
 ("R2 on the same 3,233 cells gives [[R2CMP]] (`code_fix/r2cmp.py`).",
  "R2 on the same 3,233 cells gives max λ 0.9970788149732 and 0 failures with either routine, λ moving in 1,842 cells by\nat most 7.8 × 10⁻¹⁴; on the 5,738 cells of (1, D*) depth 1, 0.9999990003437 and 0 failures with either, λ moving in\n3,875 cells by at most 9.2 × 10⁻¹³ (`code_fix/r2cmp.py`, logs `r2cmp_1A_1.log` and `r2cmp_1S_1.log`; 9.8 and 16.0\nCPU-s, under 150 MB)."),
 ("**m4. κ = κ′ = 1/100 is transcribed as the text's.** Line 117.",
  "**m4. κ = κ′ = 1/100 is transcribed as the text's.** Line 114."),
 ("**n2.** Line 576: \"(1, D*) at depth 1",
  "**n2.** Lines 575–576: \"(1, D*) at depth 1"),
 ("**n3.** Line 672 (\"every pair offered to the evaluator must carry the same admissible hat rates\") is stronger than\nneeded.",
  "**n3.** Lines 664–665 (\"Every pair offered to the evaluator must carry the same admissible hat rates\") are stronger\nthan needed."),
 ("ensure it, as line 611 says correctly.",
  "ensure it, as lines 610–611 say correctly."),
 ("**n5.** Lines 96 and 726–729: \"about 2.2 kB per row\" is the mean",
  "**n5.** Lines 96–97 and 726–733: \"about 2.2 kB per row\" (lines 96 and 727) is the mean"),
 ("so \"under one core-hour per case\" (line 734) rests on no LP timing",
  "so \"under one core-hour per case\" (lines 97 and 732) rests on no LP timing"),
 ("**n6.** §3.1, line 211: \"two environment-gated patches",
  "**n6.** §3.1, line 204: \"two environment-gated patches"),
 ("the depth-4 entry at (1, D*) does not (m6). [[R2CMPSHORT]] The invalid mixed run: [[MIXED]].",
  "the depth-4 entry at (1, D*) does not (m6). With the repaired rate minima (M1), R2 on the depth-1 covers of (1, D_A)\nand (1, D*) gives the same max λ and 0 failures (λ moves by at most 7.8 × 10⁻¹⁴ and 9.2 × 10⁻¹³). The mixed run is as\n§5.6 says: its record (`ev/levelV_s1_4_-2.0_vq_dDK_R1c2.json`) chose (ϑ₁, ϑ₂) = (0.03, 0.03) with log₁₀ f −19.61634,\nand pair 1 of `r1/phi_1A_c2.npz` is R1's rates exactly; in every `_c2p` file the hat rates are the same for every pair."),
 ("**8. Through the evaluator.** [[C8]]",
  "**8. Through the evaluator.** I re-ran the evaluator for (1, D_A) with the R1c depth-2 rates, in a copy\n(`S/rwpe/w/ev2/`, `levelM_wpe.py` byte-identical to WPE's, mode `tau`, `WPE_PHI` set to `r1/phi_1A_c2p.npz`; five\nminutes, peak 1,055 MB): the levelV JSON is identical to WPE's. From WPE's other saved levelV records (read,\n`ev2/rd.py`): against B0, log₁₀ f moves by −0.195, −0.165, +0.122 and −0.159 and ϱ by −0.320, −0.274, +0.122 and\n−0.159; in D_A x rises 0.2 → 0.25 and 0.25 → 0.3, 𝔰₁ from 1.16 to 1.45 × 10⁻⁴ and from 4.87 to 5.85 × 10⁻⁵, and ϱ − f\nfalls from 0.150 to 0.025 and from 0.121 to 0.012; in D* x and 𝔰₁ stay and ϱ follows f. The rates × 1.01 cost −0.0394,\n−0.0312, −0.0858 and −0.0588 against R1c depth 2 (−0.234, −0.197, +0.036 and −0.217 against B0), and change neither x\nnor the pair chosen. Every `_c2p` and `_c2px` run chose the same (ϑ₁, ϑ₂) as B0 in its case ((0.005613, 0.03),\n(0.001871, 0.01), (0.004297, 0.1), (0.001289, 0.03)). R1t at (1, D_A) gives +0.04232. The D_A figures all include the\nstrip (m3); none of them is a proved figure, and WPE labels them FLOAT."),
 ("- `S/rwpe/WPE.fixed.md` — WPE.md with M1, m1–m6 and n1–n7 applied (md5 below).",
  "- `S/rwpe/WPE.fixed.md` — WPE.md with M1, m1–m6 and n1–n7 applied (md5 0b33330ea279213b89fb265f87cf6968, 935 lines),\n  built by `S/rwpe/mkfixed.py` (22 exact replacements, each asserted unique)."),
]
for a, b in R:
    n = t.count(a)
    assert n == 1, (n, a[:60])
    t = t.replace(a, b)
import re; assert not re.search(r'\[\[[A-Z]', t)
open(S + '/reader/reviews/R-WPE.md', 'w', encoding='utf-8').write(t)
print('ok', len(t.splitlines()))
