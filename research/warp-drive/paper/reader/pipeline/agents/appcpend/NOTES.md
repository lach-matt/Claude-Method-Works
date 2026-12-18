# APPC-PEND notes

- Base: HEAD 28489450; P-APPC2 b9a9c802 (1,455 lines); chapter 87 md5 77b847b8 (9,468 lines).
- Draft P-APPC.md (retired at ebdddecc) read for the old notes on the three lem-tl5 markers: cip-axis = "axis lemma
  (smoothness of a metric of the class with smooth fields)"; f3-residual = "the statement of the level-N estimate that
  names the residual norm"; l7-rates = "the certified rates lemma".
- Marker 1: lem:tl5-cip-axis exists (87:1221) but (b) covers only the leaf metric, one parameter v, finite k; no shift,
  no two parameters, no Lorentz/double-null/invariance claim. New lemma lem:tl5-cip-fields written.
- Marker 2: no statement in 87 relates |L^J Ric(g^)| to f_ab. Found that a regular representation needs the quotients
  Delta_1/(1+x), Delta_2/(1-x) (Delta_1 = e^{2P} f_11 - e^{-2S} f_xx); bounds at top order use the weight |K12^b|^2 ~ (1+x)
  so K derivatives of the f~ suffice, but via suprema over x-segments, not pointwise. New lemma lem:tl5-hf-residual.
- Marker 3: weight phi = Phi_o(tau1) + Phi_i(tau2) of prop:tl5-hf-linear, rates admissible (def:tl5-hf-rates),
  def:tl5-hf-norm, def:tl5-hf4-constants, thm:tl5-hfpsi4 (b); explicit rates lem:tl5-hf-allocation. Closed by citation.
- Marker 4: private exact check (chk/rhscheck.py, Fractions, regform): the printed sequence (c) solves the five
  equations at 15 random exact points, divisibility at x = -1, 1 holds at 20 points. A written proof would have to
  identify the 236-definition sequence with explicit remainders: a large computation, not written -> alternative taken.
- Markers 5, 6: CSRC page (FIPS 180-4: Aug 2015, doi 10.6028/NIST.FIPS.180-4, NIST author, U.S. Dept of Commerce);
  IEEE SA page (754-2019 active, board approval 2019-06-13, published 2019-07-22, supersedes 754-2008); Crossref
  (doi 10.1109/IEEESTD.2019.8766229, Piscataway NJ, standards body Microprocessor Standards Committee of the IEEE
  Computer Society); IEEE Xplore (date of publication 22 July 2019, ISBN 978-1-5044-5924-2).
- (b) of lem:tl5-hf-residual checked numerically (chk/decomp.py), error 1e-15.
- Scratch tree: tree/ (chapters + blocks + appendix 97 + refs). lint 7 hits (computational), assemble --check 0
  problems, in-memory [] 14 (7 markers x 2).
