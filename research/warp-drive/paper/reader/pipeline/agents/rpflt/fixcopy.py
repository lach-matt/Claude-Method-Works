# R-PREFLIGHT: build PREFLIGHT.fixed.md from the committed report (md5 34f3da35) by exact, once-only replacements.
# Placeholders @@NAME@@ are filled from fixvals.json. Usage: python3 fixcopy.py
import json, hashlib, sys, os
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'PREFLIGHT.orig.md'), encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('34f3da35')
V = json.load(open(os.path.join(D, 'fixvals.json')))
R = 'S/reader/reviews/R-PREFLIGHT.md'
E = []
def ed(old, new): E.append((old, new))

ed('# PREFLIGHT: the targets the proved route can reach, measured in float (WP-A of SCOPE-R)\n',
   '# PREFLIGHT: the targets the proved route can reach, measured in float (WP-A of SCOPE-R)\n\n'
   '> **Fixed copy (R-PREFLIGHT, 2026-12-06).** The committed report (md5 34f3da35) with the review\'s fixes (' + R + ').\n'
   '> Every change is marked ⟦R: …⟧ or set in a paragraph that starts ⟦R⟧. Nothing else was changed. Figures marked\n'
   '> "computed (R)" come from the reader\'s runs in S/rpflt/, chiefly RC7cr, which is C7p with the text\'s faces.\n'
   '> Chapter 87 line numbers are 6a21e38a\'s, the text this report read. At 19:00 the chapter became 134adfed\n'
   '> (P-SLABTXT); text was added, so add 3 to lines after 3747 and 43–57 to lines after 6015.\n')

ed('under ulimit 2.5 GB,', 'under 2.5 GB ⟦R: an RSS watcher in run/runR.sh for the evaluator runs; `ulimit -v` for the K₃ scans⟧,')

# §0 table
ed('| (1, D_A) | −20.62 / −20.47 | **−21.13 / −21.09** (−21.13 / −20.37) |',
   '| (1, D_A) | −20.62 / −20.47 | **−21.13 / −21.09** (−21.13 / −20.37) ⟦R: with the text\'s faces (RC7cr, computed (R)): @@C_RULE@@ (@@C_SF@@)⟧ |')
ed('| (2, D_A) | −19.53 / −19.41 | **−19.98 / −19.98** (−19.98 / −18.88); C7 −19.98 / −19.41 |',
   '| (2, D_A) | −19.53 / −19.41 | C7 **−19.98 / −19.41**; ⟦R: if a cover proves K₃ = L, the best case:⟧ C7r −19.98 / −19.98 (−19.98 / −18.88) ⟦R: with the text\'s faces, f ≈ −20.03 (estimated)⟧ |')
ed('| (2, D*) | −24.70 / −24.66 | **−24.98 / −25.00**; C7 −25.13 / −25.01 |',
   '| (2, D*) | −24.70 / −24.66 | C7 **−25.13 / −25.01**; ⟦R: if a cover proves K₃ = L, the best case:⟧ C7r −24.98 / −25.00 |')
ed('conversion. ϱ_t at the rule row falls by up to 0.62. The same-floor rows recover it in the D_A cases, but not in D*.\n',
   'conversion. ϱ_t at the rule row falls by up to 0.62. The same-floor rows recover it in the D_A cases, but not in D*.\n'
   '  ⟦R: Two corrections this report did not carry move f further. (i) The faces with the text\'s weight φ(τ₁, τ₂) and\n'
   '  the inner face\'s corner: @@M1_DF@@ in (1, D_A) (computed (R): RC7cr; ϱ_t at the rule and same-floor\n'
   '  rows rises by 0.11–0.14 as the rule re-chooses x), about −0.05 in (2, D_A) (estimated from the\n'
   '  face integrals at XSC\'s row), nothing in D\\*. (ii) 𝒢^Φ as enclosures in place of P-RES2\'s node floats: up to −0.16\n'
   '  more on every f (R-PHI-C, read). The ϱ_t figures are not moved by (ii).⟧\n')
ed('| (d) faces on τ-slabs, with the strip (§5) | +0.005 / +0.005 | −0.018 / −0.018 | 0 / 0 | 0 / 0 |',
   '| (d) faces on τ-slabs, with the strip (§5) | +0.005 / +0.005 ⟦R: with the text\'s faces @@D1A@@ (computed (R))⟧ | −0.018 / −0.018 ⟦R: ≈ −0.07 (estimated)⟧ | 0 / 0 | 0 / 0 |')
ed('That is 0.06 if B-SOLV\'s chart factor ×3.8 applies in\n  full.',
   '⟦R: The "0.06 if B-SOLV\'s chart factor ×3.8 applies in\n  full" is withdrawn: the chart factor is already inside 2𝒢^ϱ_ij. With the text\'s faces the rule row\'s margin is\n  @@M1_MARGIN@@, and R-PHI-C\'s allowance on the factor, up to −0.27 with the present enclosures, is not measured in D_A.⟧')
ed('the per-row constants inside the rule; and everything in D\\*, which has no solve.',
   'the per-row constants inside the rule; and everything in D\\*, which has no solve. ⟦R: Also two the report did not\n'
   '  list: the faces with the text\'s weight and corner (§5), and 𝒢^Φ as enclosures (R-PHI-C) (§9 items 11 and 12).⟧')

# §4
ed('  ϱ. P-APPC2 moves them into the per-element targets ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (eq:appc-target), so they appear in §8, not\n  here (read).\n',
   '  ϱ. P-APPC2 moves them into the per-element targets ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (eq:appc-target), so they appear in §8, not\n  here (read).\n'
   '- ⟦R⟧ **These are P-RES2\'s values at its lattice nodes, in float (R-PHI-C, read).** They give a lower estimate of each\n'
   '  supremum, not an enclosure.\n'
   '  - On 𝒞_f: at P-RES2\'s (1, D\\*) maximum node the text is ×0.953 of P-RES2\'s v4w at k = 3; k = 4 was not measured.\n'
   '    With the present enclosures in place of the floats, log₁₀ 𝒞_f rises by up to 0.16, so every f falls by up to 0.16\n'
   '    more.\n'
   '  - On the factor of ϱ_t: (1, D\\*) 3.966 → ≥ 4.008 (+0.042); (2, D\\*) ≤ +0.015; D_A not measured. With the present\n'
   '    enclosures an element\'s allowance can fall by up to 0.27 decades.\n'
   '  - 𝒢^ϱ_ij needs the production\'s ĝ (R-PHI-C F1).\n'
   '  None of this is in the figures below, and the slack of §7 does not cover it: the slack leaves 𝒞_f unchanged.\n')

# §5
ed('| step | each cell of the nodes split into 4 slabs; on each slab the maximum of the piecewise-linear log values, times its width (an upper sum of the interpolant, not a trapezoid) | a bound on the interpolant, not on the function between nodes |',
   '| step | each cell of the nodes split into 4 slabs; on each slab the maximum of the piecewise-linear log values, times its width (an upper sum of the interpolant, not a trapezoid) | a bound on the interpolant, not on the function between nodes ⟦R: the code never reads this switch: the slabs are on whenever PF_TAU is non-empty⟧ |')
ed('| as the text\'s faces (sec:tl5-hfk, the τ-slabs of SCOPE-R §4(d)) |',
   '| ⟦R: the text\'s faces in position only. Σ₂ is sampled on the grid\'s u-rows and the strip row, so its corner u = u* − κ(v − ½) is missed; the weight is the evaluator\'s φ(u, v), not the text\'s φ = Φ_o(τ₁) + Φ_i(τ₂) (SCOPE-R §4(d); SLAB-G (iii))⟧ |')
ed('  XSC\'s row in both D\\* cases, and the figures are unchanged to 10⁻⁵. The slabs lower S_F by 0.79 and 0.39 decades and\n  widen the closing\'s slack to 1.06 and 1.23.',
   '  XSC\'s row in both D\\* cases, and the figures are unchanged to 10⁻⁵. The slabs lower S_F by 0.79 and 0.39 decades and\n  widen the closing\'s slack to 1.06 and 1.23 ⟦R: an artefact of the missed corner. With the text\'s faces S_F moves by\n  −0.02 and +0.004, and the slack stays within a few hundredths of 0.72 and 1.00 (computed (R) / estimated)⟧.')
ed('- **(b) costs nothing measurable.**',
   '- ⟦R⟧ **The faces with the text\'s weight and corner (computed (R)).** On SLAB-G\'s dumps of XSC\'s rows, the report\'s\n'
   '  `pf_sf` body reproduces the ΔS_F above to four decimals. Two switches added in S/rpflt/run/levelM_pf7c.py repair it:\n'
   '  - `corner` refines the inner face\'s rows to 5·10⁻⁴ through the corner;\n'
   '  - `tauw` puts φ(τ₁, τ₂) at each node.\n'
   '  ΔS_F against the record, 4 slabs:\n\n'
   '  | case | as above | + corner | + corner + φ(τ) | direct quadrature, φ(τ) |\n'
   '  |---|---|---|---|---|\n'
   '  | (1, D_A) | −0.0731 | −0.0015 | +0.0795 | +0.0664 |\n'
   '  | (2, D_A) | −0.0101 | +0.0127 | +0.0878 | +0.0670 |\n'
   '  | (1, D\\*) | −0.7933 | −0.7224 | −0.0244 | −0.0765 |\n'
   '  | (2, D\\*) | −0.3846 | −0.3468 | +0.0036 | −0.0267 |\n\n'
   '  So in D_A the text\'s S_F is above the record, as SLAB-G found, and (d)\'s +0.005 in (1, D_A) is an artefact.\n'
   '  The rule with both switches (RC7cr) is in §7.\n'
   '- **(b) costs nothing measurable.**')

# §6
ed('**No finer x grid saves the (1, D\\*) f pin** (deduced from 𝔰₁ = min(𝔰_max, x/(0.625K₃ + x))).',
   '**No finer x grid saves the (1, D\\*) f pin** (deduced from 𝔰₁ = min(𝔰_max, x/(0.625K₃ + x))) ⟦R: true of x alone.\n'
   '  The text\'s per-row constants (§3: +0.0145 at XSC\'s row) would put this row near −27.686 (estimated). No printed\n'
   '  figure rests on the present pin, since 𝒢^Φ moves it to −28.31 anyway⟧.')

# §7
ed('as COMB27\n  pinned (2, D*);',
   'as COMB27\n  pinned (2, D*) ⟦R: the same criterion, not the same search. P-APPC2 1361–1364 took the pins\' θ, whose pair was the\n  looser as printed⟧;')
ed('(2, D_A) −19.98 → −19.98 to −20.01; (1, D*) −28.31 → −28.32 to −28.35; (2, D*) −24.98 → −25.03 to −25.05.\n',
   '(2, D_A) −19.98 → −19.98 to −20.01; (1, D*) −28.31 → −28.32 to −28.35; (2, D*) −24.98 → −25.03 to −25.05.\n\n'
   '⟦R⟧ **The slack is not an envelope of the text\'s forms.** It leaves 𝒞_f unchanged, which R-PHI-C shows can move\n'
   'f by up to 0.16. And its far end, ×1.08 on the face integrals (0.033 decades), is below the 0.08 by which the text\'s\n'
   'S_F stands above the record in D_A (§5).\n')
ed('and 0.473 (§4).', 'and 0.473 (§4) ⟦R: the last is Δ log₁₀ 𝒞_f; f itself moved by 0.457, the rule re-choosing x⟧.')
ed('  - In D_A that rest is §5\'s (d) almost exactly: +0.005 and −0.018, plus §2\'s −0.002 in (1, D_A).',
   '  - In D_A that rest is §5\'s (d) almost exactly: +0.005 and −0.018, plus §2\'s −0.002 in (1, D_A) ⟦R: with the text\'s\n    faces (1, D_A)\'s (d) is @@D1A_F@@ (computed (R)), and (2, D_A)\'s about −0.07 (estimated)⟧.')
ed('\n## 8. The production\'s margin (item 8)\n',
   '\n⟦R⟧ **C7 with the text\'s faces, (1, D_A) (computed (R): RC7cr).**\n'
   '- The evaluator is levelM_pf7c.py: the report\'s levelM_pf7.py with the switches `corner` and `tauw`, every other\n'
   '  setting C7p\'s.\n'
   '- The lists are restricted to θ 0.625, 0.6875, 0.75, ϑ₂ 0.03, s_b 3·10⁻⁴ and split 0.99, 0.9, 0.8, which hold C7p\'s\n'
   '  rule, same-floor and front rows. The four list maxima are set to C7p\'s values, the device of §3 that reproduces a\n'
   '  full-rule row exactly (re-run: RR5).\n'
   '- A full-rule run did not finish in 90 minutes under the present load.\n'
   '- The full rule\'s max-min is at least the restricted one\'s, so its f target is −21.20 or higher.\n\n'
   'Each run\'s rows at its own floor:\n\n@@RC7C_TABLE@@\n\n'
   'So f falls by 0.071 at the rule row and 0.070 at the same-floor row, which matches the face integrals at XSC\'s row\n'
   '(−0.0707). ϱ_t rises by 0.11–0.14 there, as the rule re-chooses x, and the (2,1) margin at the rule row becomes 0.78.\n'
   'The f pin −21.13 is out of reach with the text\'s faces. (2, D_A) was not re-run; from its face integrals its f falls\n'
   'by about 0.05 (estimated).\n\n## 8. The production\'s margin (item 8)\n')

# §8
ed('Its cell criterion failed at\n  3 cells by less than one decade;', 'Its cell criterion failed at\n  3 cells, by up to 1.09 decades ⟦R⟧;')
ed('"× 3.8" subtracts B-SOLV\'s chart factor\nat order 3 (log₁₀ 3.8 = 0.58), in case the certificate\'s derivatives need it.',
   '"× 3.8" subtracts B-SOLV\'s chart factor\nat order 3 (log₁₀ 3.8 = 0.58), in case the certificate\'s derivatives need it. ⟦R: They do not: 𝒢^ϱ_ij is formed with\n'
   'the element\'s chart t, σ (P-APPC2 1219–1221), and lem:tl5-hfphi-residual\'s n_α carries |t_(α₁b)| |h′|^(−α₂). So the\n'
   'chart factor is already in 10^2.187, and the "× 3.8" columns count it twice. Read the margins without them. With the\n'
   'text\'s faces, the rule row of RC7cr gives @@M1_MARGIN@@ at (2,1).⟧')
ed('That leaves 0.6 decades, and nothing if the chart factor applies in full.',
   'That leaves 0.6 decades ⟦R: the chart factor is already in the factor. What can still lower ϱ_21 is R-PHI-C\'s\n'
   '  allowance (up to 0.27, not measured in D_A), PHI-G\'s layout-B factor on the production\'s ĝ, and the text\'s faces\n'
   '  (§7, RC7cr)⟧.')
ed('(read, B-SOLV §12.L)', '(read, B-SOLV §12 item 5 ⟦R⟧)')
ed('10^−29.10 for (1, D\\*), compared with the certificate directly.',
   '10^−29.10 for (1, D\\*), compared with the certificate directly ⟦R: these are G0v\'s targets, from B-SOLV\'s "state at\n'
   '  02:00". §12 item 5 sized p against G0t\'s 10^−26.10 and 10^−29.17, so the shortfall is 2.05 and 2.33 decades and the\n'
   '  p ranges do not change⟧.')
ed('In (2, D\\*) the margin is 4.5 decades or more.',
   'In (2, D\\*) the margin is 4.48 decades or more ⟦R⟧. ⟦R: With R-PHI-C\'s +0.042 on the (1, D\\*) factor, the worst\n'
   '  ϱ_ij at C7\'s rule row is −32.06, and the floor\'s 1.0 becomes 0.96 (deduced). Under the quantum part\'s own rule\n'
   '  Λ₃ ≤ ϱ_ij/10 the floor leaves nothing.⟧')
ed('and whichever element holds the maximising node attains it in any layout (deduced).',
   'and whichever element holds the maximising node attains it in any layout (deduced). ⟦R: The factor is taken over the\n'
   '  element\'s use set U_ij (P-APPC2 1219–1221; P-RES2 took the maximum over its nodes). Layout B moves box ends only, so\n'
   '  the use sets are the same. What can move the factor is node against supremum (+0.042 at (1, D\\*)\'s maximum node)\n'
   '  and the background ĝ.⟧')

# §9
ed('   P-RES2 measured them at nodes (deduced).',
   '   P-RES2 measured them at nodes (deduced). ⟦R: The argument is from the wrong set. The factors are maxima over the\n'
   '   nodes of the use set U_ij, not the box, and layout B leaves the use sets unchanged. What is open is node against\n'
   '   supremum and the production\'s ĝ in place of P-RES2\'s provisional background (R-PHI-C F1), which PHI-G measures.⟧')
ed('§8\'s margins are given without it and with ×3.8.',
   '§8\'s margins are given without it and with ×3.8. ⟦R: Withdrawn. The chart factor is inside 2𝒢^ϱ_ij\n'
   '   (lem:tl5-hfphi-residual (a), n_α), so the ×3.8 margins count it twice.⟧')
ed('      qd pilots B-SOLV proposed (Λ₃/q at the rule\'s degrees and the converged inter-element floor) would settle this.\n',
   '      qd pilots B-SOLV proposed (Λ₃/q at the rule\'s degrees and the converged inter-element floor) would settle this.\n'
   '11. ⟦R⟧ **The faces with the text\'s weight and corner.** The tau switch keeps φ(u, v) and misses the inner face\'s\n'
   '    corner. With both repaired (RC7cr), (1, D_A)\'s f moves by @@M1_DF@@ (computed (R)). (2, D_A) is estimated at\n'
   '    −0.05, and D\\* does not move. The strip (item 3) is still inside.\n'
   '12. ⟦R⟧ **𝒢^Φ as enclosures.** Every 𝒢^Φ here is a P-RES2 node float. R-PHI-C measured the text ×0.953 at k = 3 at\n'
   '    one node, and up to +0.16 on log₁₀ 𝒞_f with the present enclosures. So every f can fall by up to 0.16 more. The\n'
   '    factor of ϱ_t can rise by +0.042 at (1, D\\*)\'s node, and an element\'s allowance can fall by up to 0.27 decades.\n')

out = src
for o, n in E:
    c = out.count(o)
    if c != 1:
        sys.exit('edit not unique (%d): %r' % (c, o[:80]))
    out = out.replace(o, n)
for k, v in V.items():
    out = out.replace('@@%s@@' % k, v)
assert '@@' not in out, [l for l in out.splitlines() if '@@' in l][:3]
open(os.path.join(D, 'PREFLIGHT.fixed.md'), 'w', encoding='utf-8').write(out)
print('edits', len(E), 'md5', hashlib.md5(out.encode()).hexdigest())
