### 4.3 The runs

Each case is run by `validate.py` with **equal-mass slabs** (§2.1, mix 0.2) at K = 50, 200 and 800 slabs in each of τ₁
and τ₂, refined (dmax 6, 400 refinements per slab and bracket, rtol 10⁻³, patience 12), in mode `tau` (the text). S_M is
run at K = 50 and 200 only: at K = 200 it already takes 14 to 20 minutes a case (§5), and K = 800 would take more than an
hour. Mode
`uv` (the evaluator's weight, unfactored) is run for S_F at K = 200 as a check of the weight factoring. Every number is
log10 of the leaf in the record's own normalisation (the json's SFoi and SMab, μ^(−3/2) included). The runs with
uniform slabs, made first with the first version of the code (whole-leaf reading, selection on base-cell bounds), are
kept in `*_val.json` and are used only in §5.

Each table is followed by these lines:
- the case's cost;
- (ii) split into its face part and its quadrature-and-strip part (§4.6);
- the quadrature's own error, and how far the first, uniform-t quadrature was off (§4.6);
- the refinement counts;
- the options the slabs took and the evaluator's row choices;
- the text-over-evaluator factor ratios per row (min, median, max), which column (i) comes from;
- the factor check `SMu_check` (§4.6) and the grid.

The T columns use the refined quadrature of §4.6.

<<TABLES>>

### 4.4 The grid's end and the strip

In D_A the evaluator's last u row is −2.0228, so its trapezoid stops 0.0228 short of u* = −2. The base cells get an extra
column [−2.0228, −2] (`ext` u_hi = 0.0228 in the case lines), where the stub is the interpolant clamped to its last row.
The strip is where the weight is largest, so it matters: it is most of the +0.029 in column (ii) of S_M at (1, D_A). A
proved provider covers it by its own enclosure (§6, item 4(c)). In D* the evaluator's last row is the float −1.1, which
lies 8.9·10⁻¹⁷ below u* = −11/10: the extension column is two ulps wide, cannot be halved, and is excluded from
refinement by `Cells.splittable`; it changes nothing measurable.

### 4.5 The options

In every slab of every run the least bound was an option of **form 2**, never ∘, and the evaluator's rows agree: none
takes ∘ (`circ_rows` 0), and its new-option flag is set in every row. The weights chosen vary along τ₁. In the top slabs
of (1, D_A), where most of S_M sits, the r = 2 inner option is (𝔲 = 0.0750, form 2), and a fine sampling of every option
over the slab confirms it as the best single option there (`diag_y2.py`).
