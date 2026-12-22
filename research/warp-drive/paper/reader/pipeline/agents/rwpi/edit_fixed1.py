import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
R = []
R.append(("""    sup_𝔅 |∂_t^α₁ ∂_σ^α₂ ∂_x^α₃ f̃_ab| ≤ (Σ|c^(ab,α)| + E_α)/(t_h^α₁ σ_h^α₂)   for all ab, |α| ≤ 4.
""", """    sup_𝔅 |∂_t^α₁ ∂_σ^α₂ ∂_x^α₃ f̃_ab| ≤ (Σ|c^(ab,α)| + E_α)/(t_h^α₁ σ_h^α₂)   for all ab, |α| ≤ 4.

⟦R-WP-I: the program does not form the coefficients c^(ab,α) of the derivative. It uses
Σ|c^(ab,α)| ≤ Σ_k |c_k^(ab)| T_k1^(α₁)(1) T_k2^(α₂)(1) T_k3^(α₃)(1) (s5own.reduce_own l.428 and l.445, as cert3 does),
which is larger and valid, since |T_k^(m)| ≤ T_k^(m)(1) on [−1, 1]. The bound is therefore the right-hand side above
with this majorant in place of Σ|c^(ab,α)|.⟧
"""))
R.append(("""- Everything runs as `python3 -I -B` (3.13, python-flint 0.9.0).
""", """- Everything runs as `python3 -I -B` (3.13, python-flint 0.9.0).
- ⟦R-WP-I: the reader's S/rwpi/code_fix/ changes two files and nothing the computation uses: s5sum.py
  (3d0df08e10feed422060345abb492049) binds each p1A record by its meta (kind, element, μ, kmax, background = this
  case) and refuses an own or overlap file whose K or α list is not |α| ≤ 4; s5selftest.py
  (bec518783dcb97f5cf99309cb6a17471) adds P4c and N5c–N5f, N7a–N7b. Its code.md5 is 3c365a8b1446fb97d671e99822e905f0.
  s5own's and s5ovl's code_md5s do not include s5sum.py, so no part already computed is invalidated.⟧
"""))
R.append(("""- **Region 4** (the v-strip of (2,1) and (2,2)): 289.6 CPU-s (about 58 per field), VmHWM 359 MB, output 29 KB, bound to
  the run.""", """- **Region 4** (the v-strip of (2,1) and (2,2)): 289.6 CPU-s (about 58 per field), VmHWM 359 MB, output 29 KB, bound to
  the run. ⟦R-WP-I: region_4.json was written at 05:22 by s5ovl.py md5 e0199044, which the final a7f01a73 changes
  only in a docstring (05:23); the file therefore records e0199044 and would be refused by a run step bound to
  code.md5. It is a test record and does not enter the run.⟧"""))
R.append(("""**Test CPU in all:** about 2,000 CPU-s, within the three CPU-hours allowed. S/wpi now holds 3.7 MB; the test chunk
files were deleted.""", """**Test CPU in all:** about 2,000 CPU-s, within the three CPU-hours allowed. S/wpi now holds 3.7 MB; the test chunk
files were deleted. ⟦R-WP-I: 3.7 MB was measured before the last selftest; S/wpi held 7,852,054 bytes (7.9 MB) when
the reader measured it.⟧"""))
R.append(("""4. **ρ₁ ≥ 3 fails check (ii)** at an H cover of side 0.08. A finer cover might pass, but would save at most about 13 %
   of the nodes, since t is not the costly direction. Not pursued.""", """4. ⟦R-WP-I: **ρ₁ ≥ 2.8 fails check (ii) for (2,1)**, and a finer cover does not change that. Check (ii)
   (lem:appc-analytic C:1088–1102, as cert.analytic_checks implements it) takes one rectangle containing the range of H
   over E_ρ₁ × E_ρ₂ and needs a unique root with Re R > 3/2 (lem:appc-newton C:1057–1063) on all of it. At
   ρ = (ρ₁, 1.65, 1.38) the least Re R over that rectangle (FLOAT, at its corner Re H least, |Im H| greatest) is 1.528
   at ρ₁ = 2.6, 1.424 at 2.8 and 1.325 at 3.0, and falls below 3/2 at ρ₁ = 2.653; analytic_checks passes at 2.6 and
   fails at 2.8 and 3.0 with H squares of side 0.08 and 0.02 alike (S/rwpi/test_rho1.log). Over the range of H itself
   the least Re R stays near 1.8 (1.815 at ρ₁ = 3.0), so a larger ρ₁ would need (ii) stated over a union of
   rectangles covering that range rather than one rectangle containing it: a change of the text, not of the cover.
   The gain would be at most about 13 % of the nodes (N₁ ≈ 124·ln 2.6/ln 3.0 ≈ 108). plan.tsv's ρ₁ = 2.8 candidates
   will fail (ii) for (2,1); a failing candidate is skipped, so this costs only their scan time.⟧"""))
R.append(("""5. **The margin at (2,1) is unknown until the run.** The reference's B₃ = 1.13·10⁻²³ (SCOPE-R row I, read) against
   ϱ_21 = 10^−22.77 = 1.70·10⁻²³ would leave only 0.18 decade. The production's own number is what decides the
   re-pin row.""", """5. **The margin at (2,1) is unknown until the run.** ⟦R-WP-I: the reference's B₃ = 1.13·10⁻²³ is element (2,2)'s, not
   (2,1)'s (B-SOLV l.509 and l.547; SCOPE-R row I does not name the element), and 98 % of it is the reference's
   x-truncation at M = 124 (PREFLIGHT l.522), which the production at M = 184 does not have. Against
   ϱ_21 = 10^−22.7724 = 1.689·10⁻²³ it would leave 0.174 decade, but it is not an estimate for (2,1). What is known
   for (2,1): the production's v-strip Λ₃ = 6.30·10⁻²⁷ (§4.3, measured), the reference's quantum ξ-strip
   Λ₃ = 2.41·10⁻²⁶ and corner 9.16·10⁻²⁸ (B-SOLV via PREFLIGHT l.518–519, fixed by p), so the overlaps use at most
   about 3·10⁻²⁶ and leave 2.8 decades for the own part. PREFLIGHT's expected B₃ ≈ 1.2·10⁻²⁴ (estimated) gives a
   margin of about 1.15 decades. The own part is the unknown, and the production's own number decides the re-pin
   row.⟧"""))
for a, b in R:
    n = t.count(a)
    if n != 1:
        sys.exit('count %d for %r' % (n, a[:60]))
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8').write(t)
print('ok')
