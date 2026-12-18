RR47 (Ch 53, chapters/83-localised-data.md lines 1–1694, md5 68354adc351ffbe441295f0a5c702c6d): I read every line.

Counts: M 0, m 1, n 2. No M findings.

Paths written:
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR47/patches.json (3 patches; each old text occurs once, new lines ≤120 characters)
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR47/checks/ — dn_ricci.py, dn_bianchi.py, racz_round.py, setting_lens_numbers.py, each with its .out; all report ALL OK

**FINDINGS.md was not written.** The harness refused the write ("Subagents should return findings as text"), so its content is below. Please save it as RR47/FINDINGS.md. Nothing in the repository was touched.

--- FINDINGS.md content ---
Unit RR47; 83-localised-data.md 1–1694 (md5 above). Also read for cited statements: 83 at 6837–6960, 7173–7400, 7502–7660, 7720–7830; 95-standard-results 330–400 and 798–835 (md5 8060f7c5); 80-two-dusts 39–82 and 325–430 (e5151c0c); 81-class-system 241–300, 753–850, 1149–1185, 1779–1830, 2229–2530 (71e1dd94); STYLE.md (991a0b23).
Start Sun Dec 13 08:03:48 UTC 2026; end 08:22:18 UTC.

Checks:
- sympy 1.14.0:
  - the double-null metric's Ricci and frame formulas (eq:loc-cone, eq:loc-cone-in, lem:loc-cone-frame, lem:loc-cone-ricci (a));
  - the Bianchi identity eq:loc-cone-bianchi;
  - lem:racz-split-formulas (a)–(d).
- mpmath at 40 digits, worst end of every interval: the setting constants and the lens-lemma margins. For example, r_q(3.6059) = 1.0853843 and v̂(v=3) = 3.14533.
- By hand: the constants and derivative counts of the cone reduction, its energy estimate and its uniqueness argument.

RR47-m1 (m), lines 178–179, thm:loc-bent-slice (b).
- Text: "smooth with nonzero differential on a neighbourhood of the part of Σ′ ∪ Σ_τ0 with R ≤ 6".
- Problem: the proof of (c) (lines 299–301) needs (H1) of thm:class-stability (81:1152), dů_A ≠ 0 on all of Ω_L. Ω_L contains the lens, whose depth is up to 0.0011596 and fixed, so "once δ1 is small" does not cover the lens interior. A phase could have a caustic there.
- Repair: "on a neighbourhood of the set of points with R ≤ 6 between Σ′ and Σ_τ0, both included". This affects no use of the theorem.

RR47-n1 (n), lines 48–49.
- Problem: the text says μ = μ3 and ψ = ψ_III on all of region III. lem:bg-reduction (e) gives this only on {v < 3}; for 3 < v < 4.5, μ_v > 0. Every use is on Σ_τ0, where region III lies in {v < 3}.
- Repair: restrict the sentence to v < 3.

RR47-n2 (n), lines 150–151.
- Problem: "hyperbolic exactly where N_κ < 0" is unproved at N_κ = 0, which happens on two spheres of Σ_τ0.
- Repair: "hyperbolic where N_κ < 0 and, by [[sec:margins]], not hyperbolic where N_κ > 0".

Hardest steps found right:
- the double-null Ricci and Bianchi algebra;
- the Rácz round-slice formulas;
- prop:loc-band;
- the Kato reduction, conormal matrix and domain-of-influence cone;
- the lens time function and faces;
- the Borel and formal solution, the energy and Gronwall estimates, gauge and constraint propagation, and wave-map uniqueness.

Lines not reached: none.
