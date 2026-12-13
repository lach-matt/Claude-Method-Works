# R-P-SLABTXT notes
- started 2026-12-06. base md5 6a21e38a ok; patched d880d6ab ok; patch ac0e6680 ok; report c5cdf9ab ok; appc2 443c510e ok.
- Patch applies to base, reproduces d880d6ab (cmp identical). Offsets: base L>6015 -> +23; >9913 -> +24; >10259 -> +26; >10279 -> +34.
- Upper integral defn, (i)-(iii) proofs: checked correct (least majorant = inf of minimising seq; H^(1/2) >= F; Minkowski via measurable majorant).
- Route (r) split: checked correct (c>0 by def:tl5-hf-frame; f=0 on e_o=e_i=0; Borel weights; Tonelli on measurable f w_k).
- CONCERN: Lambda (def:tl5-hf-levels 4417, 4808), Lambda_k, Lambda^R_k, lambda_k (def:tl5-hfg-graded 5212) are free 'bounds at the point' with no measurability; enter g_N (bulk coeff, eps arg), [Lambda]_t, [c4]_t in S_M (4990) -- before 6016. prop:tl5-hf-linear requires s measurable. So 'From here on' does not reach them; bulk coefficients non-measurable -> splits not given.
- (resumed after compaction) Checked: omega-mixed o option (11255-11330), lambda-mixed (11555-11600), aleph closing (11938-12056):
  u_M enters only via Y^l, Y'^l at each t; no continuity used. P-APPC2 1205-1253/1398-1406: no u_M; Borel options unchanged.
  Other chapters: no hits for u_M/hft-face/hfxi-choices/upper integral. P-GRD21/25/26 (proofs/): only pointwise u>=u_M, "unchanged".
  No constants changed by the patch.
- Findings decided: M1 Lambda-bounds (bulk over Q non-measurable; [Lambda]_t before 6016; route split covers only s-term)
  -> general split fix (min(f-m,g) with measurable majorants of face-sup coefficients). m1 "in no other way" literal.
  m2 intervals must cover values of tau1 on Dbar (boundedness claim). n1 G values in [0,inf] + homogeneity reason.
- Fixed copy written: 87-ten-l5.fixed.md md5 a8686037e09c845c7c0ffd1c97fd0410; PATCH.fixed.diff (vs base, a/ b/ headers) md5
  6b64cd4a0111caa0e6de99c0ccefb508; applies to base with patch -p1 -> identical. New lines <=120, no bad starts.
- Lint (--chapters, temp tree, deleted): base, patched, fixed all "62 file(s), 5511 label(s) defined, 0 hit(s)", identical.
- Next: write review S/reader/reviews/R-P-SLABTXT.md, handback.
- Review written: S/reader/reviews/R-P-SLABTXT.md md5 06d0a54be1acc155788ddffaf4800c24
