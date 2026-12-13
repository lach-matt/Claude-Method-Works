# R-WPF: apply the review's text corrections to S/rwpf/WPF.fixed.md (a copy of notes/reports/WPF.md, md5 8117a7a4).
# Every replacement must match the stated number of times, or nothing is written.
import sys
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
E = []
def rep(old, new, n=1):
    E.append((old, new, n))

# header: say what this file is
rep("# WPF: the first-order constants, the recovery and W at index ℵ, built on stub letters\n",
    "# WPF: the first-order constants, the recovery and W at index ℵ, built on stub letters\n\n"
    "*Fixed copy by R-WPF, 2026-12-11, of `notes/reports/WPF.md` (md5 8117a7a4). The corrections are those of the review\n"
    "`S/reader/reviews/R-WPF.md` (M1, m1, n1–n7); every changed passage is marked [R-WPF]. No figure of WPF's runs is\n"
    "altered; the (1, D*) rerun with the text's 𝔤₁ is added in §4.3a.*\n")

# n1: the two missing steps of the entry trace
rep("| lem:tl5-hfv-rec | 6415 | C_P^v := 2 max(2C_S, C₁, 𝔨_rec) |\n",
    "| lem:tl5-hfv-rec | 6415 | C_P^v := 2 max(2C_S, C₁, 𝔨_rec) |\n"
    "| lem:tl5-hfy-abs | 6581 | the factor 2 in front of the maxima defining C_P^v by 1/(1 − 𝔵) [R-WPF] |\n"
    "| lem:tl5-hfz-abs | 6702 | 𝔵^z in place of 𝔵 (𝔰 ≤ 𝔰₁^v), so (1 − 𝔵^z)⁻¹ in front [R-WPF] |\n")

# M1: g1 in the F9 table
rep("| C_P⁰ | 7968, 11356–11357 | max(𝔤₁C_S^(h,Ω), C_S^(f,Ω)) |\n",
    "| C_P⁰ | 7968, 11356–11357 | max(𝔤₁C_S^(h,Ω), C_S^(f,Ω)), 𝔤₁ := 1 + 2𝔰_♭ (5623), 𝔰_♭ the case's s_b [R-WPF] |\n")

# n7: l_gamma = 0
rep("face (the face tables, the supremum and C_(E,0) are PORT-B's, unchanged).\n",
    "face (the face tables, the supremum and C_(E,0) are PORT-B's, unchanged). The bracket is evaluated with ℓ_γ = 0\n"
    "(validate.py; PORT-B's `entry_pi2`, line 129), the text's value when the forms are constant along the curves (9165,\n"
    "9231). [R-WPF]\n")

# n3: the lower bound's last products
rep("  Each is evaluated with the exact φ (rounded down) and the lower end of the entry.\n",
    "  Each is evaluated with the exact φ (rounded down) and the lower end of the entry; the last two products are rounded to\n"
    "  nearest, not down, so L can exceed the attained value by about two ulps, far inside every slack reported. [R-WPF]\n")

# M1: what wpfrun passes for s_flat
rep("- the 𝔲₁ rule, 𝔥 = 2·10⁻⁴ (≥ every leaf's 𝔰₁, asserted), 𝔶₀^h, rule C, Z₀ = 6.7.\n",
    "- the 𝔲₁ rule, 𝔥 = 2·10⁻⁴ (≥ every leaf's 𝔰₁, asserted), 𝔶₀^h, rule C, Z₀ = 6.7.\n"
    "- [R-WPF] 𝔤₁: PORT-B's `EntryP0` forms (1 + 2·sflat)(1 + 2u) (`entry_p0.py` line 26), and `wpfrun.py` (line 274) and\n"
    "  `wpfnodes.py` (line 27) pass sflat = 3·10⁻⁴ in every case. That is the text's 𝔰_♭ at (1, D_A) only: at the seed-2\n"
    "  cases (𝔰_♭ = 10⁻⁴) the run's 𝔤₁ = 1.0006 is above the text's 1.0002 (valid, larger); at (1, D*) (𝔰_♭ = 10⁻³) it is\n"
    "  below the text's 1.002, so there the 𝔤₁C_S^h branch is 6.07·10⁻⁴ decades short of the text's. No W moves (§4.3a,\n"
    "  §4.5); `S/rwpf/code_fix/` passes the case's 𝔰_♭.\n")

# n2: levelM_dz line of CSH
rep("C_(E,0) at 𝔶 = (1, 1) (levelM_dz 807)", "C_(E,0) at 𝔶 = (1, 1) (levelM_dz 806 [R-WPF])")

# m1: what the k1^p and k1^r rows are compared with (four tables)
rep("| k₁^(N−1,μ,p) (6865) |",
    "| k₁^(N−1,μ,p) (6865), α from K1M by validate's inversion: consistency, not independent [R-WPF] |", 4)
rep("| k₁^(N−1,μ,p) with the text's α^ℵ |",
    "| k₁^(N−1,μ,p) with the text's α^ℵ (independent of K1M's inversion) |", 4)
rep("| k₁^(N−1,μ,r) (8544) |",
    "| k₁^(N−1,μ,r) (8544), against K1M − KSK(1 + μ^(1/2)DZP) + KRR(1 + μ^(1/2)DZP), built here from K1M: consistency [R-WPF] |", 4)
rep("3. k₁^p without (1 − 𝔰₁)⁻¹;\n",
    "3. k₁^p without (1 − 𝔰₁)⁻¹ (measured on the row whose α is validate's inversion of K1M, so an error shared by\n"
    "   `wpf.k1_p` and that inversion would pass; the row with the text's α^ℵ is the independent one [R-WPF]);\n")
rep("10. 𝔞_o with 𝔣₁ for 𝔣₀.\n",
    "10. 𝔞_o with 𝔣₁ for 𝔣₀.\n\n"
    "[R-WPF] Not covered by any test: by T6, 𝔩^Π, 𝔩^(∂′), 𝔩^Ω, k₁^r against an independent evaluator array, k₁^s, k₁^z,\n"
    "k₁^(j,μ), ϖ₁, the plain α, the second family form (11916), 𝔞_i, 𝔣₂^o and 𝔣₂^i; the lower end of `bnbw.py` (T7 checks\n"
    "U, never that L is a value); and in `wpfrun.py` everything beyond the stub map check: the per-case inputs passed to\n"
    "PORT-B (𝔰_♭, 𝔥, the υ rule), the ℵ-family patch of `ells` and the node stage. The 𝔰_♭ slip passed every test for that\n"
    "reason.\n")

# M1: the four "text's g1" sentences
OLD = ("- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the\n"
       "  text's 𝔤₁ = 1.0006.\n")
assert t.count(OLD) == 4, t.count(OLD)
i1 = t.index(OLD); i2 = t.index(OLD, i1 + 1); i3 = t.index(OLD, i2 + 1); i4 = t.index(OLD, i3 + 1)
NEW = {
 1: "- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the\n"
    "  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.0006, which is the run's.\n",
 2: "- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the\n"
    "  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.0002; the run used 1.0006 (sflat 3·10⁻⁴), 1.7·10⁻⁴ decades above the text's on the 𝔤₁C_S^h\n"
    "  branch (valid, larger) [R-WPF].\n",
 3: "@@G1_S1@@",
 4: "- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the\n"
    "  text's 𝔤₁ = 1 + 2𝔰_♭ = 1.0002; the run used 1.0006 (sflat 3·10⁻⁴), 1.7·10⁻⁴ decades above the text's on the 𝔤₁C_S^h\n"
    "  branch (valid, larger) [R-WPF].\n",
}
G1S1 = open(sys.argv[2], encoding='utf-8').read() if len(sys.argv) > 2 else None
for k, i in sorted(zip((4, 3, 2, 1), (i4, i3, i2, i1)), key=lambda p: -p[1]):
    new = NEW[k]
    if new == "@@G1_S1@@":
        if G1S1 is None:
            continue
        new = G1S1
    t = t[:i] + new + t[i + len(OLD):]

# n4: ChartStub's block lookup and what the map check covers
rep("   (up, lo), so the proved letters replace it without any change to the machinery. A check at 200 node boxes, one node\n"
    "   each, returns the node values exactly (logged in every run).\n",
    "   (up, lo), so the proved letters replace it without any change to the machinery. A check at 200 node boxes, one node\n"
    "   each, returns the node values exactly (logged in every run).\n"
    "   [R-WPF] Before locating a cell's block, `_rng` shrinks the cell by 10⁻⁹(1 + max|grid|) at each end, so that a node\n"
    "   box maps to its own node; a cell whose edge lies within that distance inside a node gets the block starting (or\n"
    "   ending) at that node, and the node beyond is not read. For a FLOAT stub this is negligible. The map check tests the\n"
    "   chart mapping and the block lookup of one of the four cell providers (`alphaA`) at zero-width cells; it does not\n"
    "   test cells of positive width or the other three providers (they share the reader and the mapping).\n")

# M1: the (1, D*) rerun with the text's g1
rep("So at (1, D*) the rise over the stub is **+0.70 decades at six levels** (+0.77 at three); at least 0.08 decades of the\n"
    "three-level figure was query slack.\n",
    "So at (1, D*) the rise over the stub is **+0.70 decades at six levels** (+0.77 at three); at least 0.08 decades of the\n"
    "three-level figure was query slack.\n\n"
    "**[R-WPF] Rerun with the text's 𝔤₁ = 1.002** (`S/rwpf/code_fix`: the case's 𝔰_♭ in place of 3·10⁻⁴ and nothing else;\n"
    "six levels, 1,000 nodes; 120.8 s CPU, 672 s wall, peak RSS 591 MB). W is unchanged to every digit in all six readings,\n"
    "and the query levels and the cell of W are the same, because 𝔨_rec leads at W. C_P⁰ rises by log10(1.002/1.0006) =\n"
    "6.07·10⁻⁴ decades in every query cell, and the entry by 5.1·10⁻⁴ to 6.07·10⁻⁴ decades in the 1,813 of 4,365 cells\n"
    "where C_P⁰ leads it:\n"
    "- at W, 𝔤₁C_S^h = 0.004161 (was 0.004155) against 𝔨_rec 0.007782; lead fractions 𝔤₁C_S^h 0.4153, 𝔨_rec 0.5847 (were\n"
    "  0.4151, 0.5849);\n"
    "- cell ratios CP0_txt/x_CP0v 3.057 … 14.52, median 4.616 (were 3.053 … 14.50, 4.610); the entry's median 4.002 (was\n"
    "  4.000), its ends unchanged;\n"
    "- node stage: C_P⁰ +0.3018 / +0.4906 / +0.7882 (were +0.3012 / +0.4900 / +0.7876), the entry's median +0.4205 (was\n"
    "  +0.4201), its ends unchanged; C_S^f, C_S^h, C₁ and 𝔨_rec unchanged.\n\n"
    "The three-level figures above carry the same shortfall in their C_P⁰ rows.\n")

# n5: +0.86 -> +0.85
rep("     +0.86 decades over the stub's text W", "     +0.85 [R-WPF] decades over the stub's text W")
rep("by +0.58 to +0.86 decades over the stub.", "by +0.58 to +0.85 [R-WPF] decades over the stub.")
rep("W rises by +0.58 to +0.86 decades when PORT-B's proved", "W rises by +0.58 to +0.85 [R-WPF] decades when PORT-B's proved")
# n6: the (2, D*) steps
rep("at six levels the steps stay at 0.02–0.04 decades at (2, D*)",
    "at six levels the steps after the first stay at 0.016–0.036 decades at (2, D*) [R-WPF]")

for old, new, n in E:
    c = t.count(old)
    if c != n:
        sys.exit('count %d != %d for: %r' % (c, n, old[:80]))
    t = t.replace(old, new)
open(P, 'w', encoding='utf-8').write(t)
print('applied %d replacements' % len(E))
