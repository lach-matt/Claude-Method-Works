"""R-PHI-C: build PHI-C.fixed.md from S/reader/reports/PHI-C.md by exact, once-only replacements.
usage: mkfixed.py SRC OUT IRHO_TEXT_FILE"""
import sys
src, out, irho_f = sys.argv[1:4]
t = open(src, encoding='utf-8').read()
IRHO = open(irho_f, encoding='utf-8').read().strip()
R = '[R-PHI-C]'
E = []

# E23 header note
E.append(('No job is still running.\n',
 'No job is still running.\n\n'
 '**' + R + ' Reader\'s fixed copy.** This is PHI-C\'s report with the corrections of the review R-PHI-C '
 '(`S/reader/reviews/R-PHI-C.md`) applied. Each changed passage is marked ' + R + '; nothing else is changed. '
 'The original is `S/reader/reports/PHI-C.md` (md5 65b4cf4368aecca180558ae263d5e061). R-PHI-C re-ran the selftest, '
 'three validation cells and `vdiag` on the final code and reproduced every figure to the last printed digit; it found no '
 'enclosure that is not a bound.\n'))
# E1
E.append(('  - At μ = 1, with cell half-width 2⁻⁵ in t, it is ×1.05–1.87 at k3.',
 '  - At μ = 1, with cell half-width 2⁻⁵ in t, it is ×1.14–1.87 at k3. ' + R + ' (was ×1.05–1.87; 1.05 is k1\'s minimum)'))
# E2
E.append(('Of that, ×5.8 comes from gres falling short of what the text defines (D2 below); the enclosure\'s own looseness is ×2.07.',
 'Of that, ×5.8 comes from gres falling short of what the text defines, because it takes p over the cell\'s three adjacent '
 'x-nodes (D2 below); the enclosure\'s own looseness is at most ×2.07 (its ratio to the text\'s value at one node of the cell). ' + R))
# E3
E.append(('  - **F2:** at μ = 1, gres reports up to ×5.8 less than the text\'s definition gives.',
 '  - **F2:** at μ = 1, gres with p over a few x-nodes reports less than the text\'s definition gives. ' + R + ' The ×5.8 '
 '(k3) is with the validation cell\'s three adjacent x-nodes. With P-RES2\'s nine x-nodes, at P-RES2\'s (1, D*) maximum '
 'node, it is ×1.17, and P-RES2\'s printed figure (v4, which splits the sum over U) is ×1.10 below the text there '
 '(+0.042 decades). At the case μ P-RES2\'s v4 figure is above the text at that node.'))
# E5
E.append(('  - **F4:** cells must be no wider than 2⁻⁴ in σ and x.',
 '  - **F4:** σ and x half-widths of 0.256 and 0.5 fail outright; 2⁻⁴ is the widest tested, and 2⁻³ was not run. ' + R))
# E6-E8: the D table
E.append(('| maximum over sample points: 13 t × 10 v lattice nodes, 9 x-nodes, 16 phases and 4 orbit images (lines 35–41) |',
 '| maximum over sample points: 13 t × 10 v lattice nodes and 9 x-nodes from the grid file (line 28), 16 phases (NPH line 23, phases line 35) and 4 orbit images (`_PERM` 36–37, `ORB` 41, applied 359–367) ' + R + ' |'))
E.append(('| supremum over gres\'s own x-nodes only (lines 218–227) | large; see F2 |',
 '| supremum over gres\'s own x-nodes only (`Pal`, lines 218–228) ' + R + ' | at μ = 1, ×5.8 at k3 with three adjacent x-nodes and ×1.17 with P-RES2\'s nine; ×1.11 and ×1.002 at the case μ; see F2 ' + R + ' |'))
E.append(('| v4/v4w split it with the triangle inequality, which overestimates; v5 groups it as the text does |',
 '| v4/v4w (lines 300–330) split it with the triangle inequality, which overestimates; v5/v5w (331–356) group it as the text does ' + R + ' |'))
E.append(('| the same terms, with the (1 ± x) cancelled against ρ⁻¹e^(−2P_i) |',
 '| the same terms, with the (1 ± x) cancelled against ρ⁻¹e^(−2P_i) (`GC4`: 273, 308, 323, 351) ' + R + ' |'))
E.append(('| the same split | same |', '| the same split (266–271, 313) ' + R + ' | same |'))
E.append(('| D6 | J = ∅ slots take ρ⁻¹; 15 symmetric components | the same |',
 '| D6 | J = ∅ slots take ρ⁻¹; 15 symmetric components | the same (324–325, 352–353; `CMUL` 74–75) ' + R + ' |'))
E.append(('| the provisional background appC_R528 |', '| the provisional background appC_R528 (`APP`, line 27) ' + R + ' |'))
E.append(('| walks real words at phase samples |', '| walks real words at phase samples (`VA` 184–186, `Ars` 287) ' + R + ' |'))
E.append(('| D9 | a^U_α is the coefficient of ∂^α in Z_U | walks real words at phase samples (`VA` 184–186, `Ars` 287) ' + R + ' | same at points |\n',
 '| D9 | a^U_α is the coefficient of ∂^α in Z_U | walks real words at phase samples (`VA` 184–186, `Ars` 287) ' + R + ' | same at points |\n\n' +
 R + ' P-RES2\'s lattice run used `gres3.py`, of which gres5 is gres3 plus v5/v5w; its printed targets are v4/v4w.\n'))
# E9 F1
E.append(('SCOPE-R §3 says otherwise. Production\'s ĝ is loaded by pointing `CL.APP[seed]` at its file, which has the same format and chart.',
 'SCOPE-R §3 says otherwise. ' + R + ' SCOPE-R §3 (lines 357–358) places 𝒢^ϱ_ij at L1/L2 because it "needs the element '
 'domains U_ij … not the production\'s values"; it needs ĝ, so it belongs where ĝ is fixed, beside the certificates. '
 'Loading production\'s ĝ is not a change of path: `CL.Background` reads one global Chebyshev tensor per field, '
 '(41, 49, 16), in `Chart(−10, −1.1, 0.5, 3.5)`, while production\'s ĝ (PROD-PREP §1, §6 items 2–3) is per element, '
 'four layout-B elements at (N_t, N_s) = (104, 136) for (1, D_A) in a case chart of its own, 1.14 GB for segment 0\'s '
 'element file. It needs a reader that evaluates ĝ per element in its own chart and maps cells to elements, and the '
 'timings in §3–§4 are for the provisional background\'s degrees (40, 48, 15).'))
# E10 F2
E.append(('So any μ = 1 table built from gres with p over a few x-nodes understates the text\'s number.',
 'So any μ = 1 table built from gres with p over a few x-nodes understates the text\'s number. ' + R + ' The ×5.8 belongs '
 'to the cell\'s three x-nodes (x ∈ [−0.25, −0.1875], 0.031 apart, 1/32 of the range). On P-RES2\'s lattice (9 x-nodes '
 'to ±0.985), at its (1, D*) maximum node S1(2,1) (−1.1, 2.2605), k3 is 5,092.8 as the text takes p, 4,353.3 with p '
 'over the 9 nodes (×1.17), and 4,626.5 as P-RES2 printed it (gres3 v4, which splits U: ×1.10 below the text, +0.042 '
 'decades). At μ = 10⁻⁶ there, the 9 nodes are within ×1.002 of the text and P-RES2\'s v4 figure is above it (×1.024 on '
 '𝒢^Φ max, ×1.049 on 𝒢^Φ_(3)). R-PHI-C §5 has the table.'))
# E11 F3
E.append(('The likely cause is the order-3 Taylor-model remainders meeting the background\'s 264 Chebyshev modes in t; I have not verified this.',
 R + ' The background has 41 Chebyshev modes in t (degree 40; tensors (41, 49, 16)), not 264. The cause, measured by '
 'R-PHI-C (`S/rphic/fdiag.py`, `S/rphic/exp_irho.py`), is mainly ρ⁻¹: it is a TMK reciprocal of R⁴, and R⁴ formed by '
 'two products has relative width ρ/a 0.27 at t half-width 2⁻⁵ and 0.93 at 2⁻⁴ (A(1,0)) although R varies by only '
 '10–13 %, so ρ⁻¹\'s bound grows ×2.03 at A(1,0) and ×27.6 at A(0,0), which every 𝒲_q inherits; that is the k0 ×11. '
 'The residue is the background jets\' order-3 remainder, which at 2⁻⁴ is most of each jet (order 1 at A(1,0): 0.10 of '
 'the spread with t at 2⁻⁵, 0.83 at 2⁻⁴, the ×8 of K = 3). ' + IRHO))
# E22 jets path
E.append(('t11 confirmed the results equal those from the code\'s own order-3 jets to 9.5e-15 relative.',
 't11 confirmed the results equal those from the code\'s own order-3 jets to 9.5e-15 relative. ' + R + ' Only the jet '
 'order N is checked, not the jets\' Taylor-model order K; a mismatch raises at the first product (tested), and the '
 'fixed copy of `phic.py` asserts it.'))
# E12 D4xD4
E.append(('   - covers the phase domain [0, π/4]² with nb × nb boxes and reaches the whole torus through the D4 × D4 symmetry and the orbits of the words;',
 '   - covers the phase domain [0, π/4]² with nb × nb boxes and reaches the whole torus through the D4 × D4 symmetry and the orbits of the words; '
 + R + ' this is exact: θ_i ↦ −θ_i and θ_i ↦ θ_i + π/2 are isometries of S³ that fix (u, v, x); each sends every letter '
 'to ± a letter (`_PERM`); a word\'s image carries the product of its letters\' signs, the same for every split '
 'J = U ∪ (J∖U), so the sign leaves through the absolute value; a^U_α, n and p do not depend on the phases. So G_J at '
 'the image point is G_(π(J)) at the original, and the sum over the words of one length is invariant;'))
# E13 selftest coverage
E.append(('That pins the float side of every comparison.\n',
 'That pins the float side of every comparison.\n\n'
 '**' + R + ' What the selftest does not cover.** Stage 2 on chart B (only the Gram check runs there); μ < 1, k = 4 and the '
 'low columns; `p_tables` over the full x-range (the selftest passes gres\'s p through `ptab=`); wide cells and `n_sup` '
 'over a wide u-range; `element_grid` and `element_cells`; the jets path; the Klein reduction at k ≥ 3. These are covered '
 'by the validation table, t9, t11, t13 and an argument (the D4 × D4 note above), and containment against float samples '
 'shows only that the bound is not below them. `drop_q5` is caught by Gmax at every k; its Gw at k3 is still ×1.05 above '
 'the float.\n'))
# E15, E16
E.append(('- **S1(2,1), the u* element:** the element\'s bound is at least 8,374, against P-RES2\'s float of 4,626 there.',
 '- **S1(2,1), the u* element:** a cover through these cells (σ half-width 2⁻⁵) gives the element at least 8,374, against '
 'P-RES2\'s float of 4,626 there. ' + R + ' (The default `element_grid` takes σ at 2⁻⁴, which was not run.)'))
E.append(('Refining the cells at u* could therefore bring the loss down toward about 0.04 decades.',
 'Refining the cells at u* could therefore bring the loss down toward about 0.04 decades. ' + R + ' Measured: the text\'s '
 'k3 at P-RES2\'s node, over its 9 x-nodes with p as the text takes it, is 5,092.8 (at x = 0): +0.042 decades against '
 '4,626.5, and a float lower estimate of the element\'s supremum.'))
# E17
E.append(('1. **Production\'s ĝ (F1).** Point `CL.APP[seed]` at production\'s file and run there.',
 '1. **Production\'s ĝ (F1).** ' + R + ' Write a reader for production\'s per-element ĝ (layout B, its own chart), map '
 'cells to its elements, and run there.'))
# E18
E.append(('Stage 2\'s prep is 50 s at k = 4 and about 7 s at k ≤ 3, and can also be made faster.',
 'Stage 2\'s prep is 50 s at k = 4 and about 7 s at k ≤ 3, and can also be made faster. ' + R + ' Not building those '
 'words is a bound only if they are replaced by a rigorous cheap bound (an order-0 Ball evaluation, or a product bound '
 'on the letters\' norms), since they still enter 𝒴 with nonzero weight. The saving is capped near 2.7× (the words are '
 '280 of 440 s): 1,440 CPU-hours standalone to about 520, and the cover\'s 1,275–1,639 to about 460–600.'))
# E19
E.append(('5. **The t-width cliff (F3).** Try a higher Taylor-model order, using the letters\' order-4 or order-5 jets, and confirm the cause, which is still unverified.',
 '5. **The t-width cliff (F3).** ' + R + ' The letters\' order-4 or order-5 jets raise the jet order N, not the '
 'Taylor-model order K; a higher K needs jets built at K = 4 (RIG-LIE2\'s K4 route) and `gphi_cells(K=4)`. The cause is '
 'measured (F3). ' + IRHO))
# E20
E.append(('The enclosures replace those floats; they do not correct them.',
 'The enclosures replace those floats; they do not correct them. ' + R + ' How far: ×5.8 at k3 with three adjacent '
 'x-nodes, ×1.17 with P-RES2\'s nine; P-RES2\'s printed (1, D*) maximum is +0.042 decades below the text at its node, '
 'its (2, D*) maximum at most +0.015.'))
# E21
E.append(('but the full validation table was run before those additions.',
 'but the full validation table was run before those additions. ' + R + ' R-PHI-C re-ran three of its cells (one per '
 'seed, one on chart B, both μ) on the final code and every figure reproduces to the last digit; this item can be '
 'retired.'))

# E4 F3 summary line
E.append(('  - **F3:** cells must be no wider than 2⁻⁵ (half-width) in t.',
 '  - **F3:** cells must be no wider than 2⁻⁵ (half-width) in t. ' + R + ' That holds as the code forms ρ⁻¹, a TMK '
 'reciprocal of R⁴; with ρ⁻¹ = √72 (R⁻¹)⁴ most of the cliff goes (F3).'))
# E14 the level-0 halving in section 4
E.append(('so they must be halved in t (F3).',
 'so they must be halved in t (F3). ' + R + ' Not if ρ⁻¹ is formed as √72 (R⁻¹)⁴ and that holds at u* and on chart B '
 '(F3); element covers at t half-width 2⁻⁴ would then need about half the cells.'))

for old, new in E:
    n = t.count(old)
    assert n == 1, (n, old[:80])
    t = t.replace(old, new)
open(out, 'w', encoding='utf-8').write(t)
print('applied', len(E), 'edits; markers', t.count(R))
