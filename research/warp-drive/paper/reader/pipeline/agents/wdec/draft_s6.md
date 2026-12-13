## 6. (2, D_A): do the same choices explain its rise?

Yes. Measured the same way (μ = 3·10⁻⁵, θ 0.75, 𝔵 0.25, 𝔰₁ 4.87235·10⁻⁵; R-WPF's 𝔤₁ = 1 + 2𝔰_♭ = 1.0002):

- the evaluator rerun with the dump patch gives dumps byte-identical to WPF's (md5 a37626c7, 6eec1563, 7772afcc,
  37bd265a); CPU 134 s, 1,043 MB;
- the proved copy with 𝔤₁ = 1.0002 rebuilds PORT-B's cover (47,313 cells) and reproduces WPF's W to the last bit
  (10.711044631232388); 𝔤₁C_S^h at W is 0.0064007 against WPF's 0.006403 at 1.0006, and W does not move because
  𝔨_rec leads there (R-WPF's finding, confirmed);
- the node model passes the same validations (integrands to 1.2·10⁻¹³ and 4·10⁻¹⁶, brackets to 3·10⁻¹⁵, tables to
  3.7·10⁻¹³) and reproduces the evaluator's node values to 2.2·10⁻⁸ (the field z_f again; 𝔨_rec to 1.4·10⁻⁹).

| step | (1, D_A) | (2, D_A) |
|---|---|---|
| the record | 11.297089 | 9.846329 |
| its maximum node outside D^κ → inside nodes | −0.109176 | 0 (its maximum node is inside) |
| the text's φ | +0.090431 | +0.065246 |
| PORT-B's choices and letter-free parts, nodal faces | **+0.358164** | **+0.498977** |
| — first-order family (forms, ℓ_γ = 0 against the evaluator's forms with L) | +0.217010 | +0.324975 |
| — first-order letter-free parts (the coarse 𝔷′, 𝔯_♯ table) | +0.104688 | +0.080542 |
| — 𝔲₁: one s_u against the pointwise optimum | +0.033695 | +0.081901 |
| — z coefficients | +0.004630 | +0.012967 |
| — K (𝔥 = 2·10⁻⁴ against the evaluator's K(υ) at HMAX), u1n | −0.001990 | −0.001666 |
| — zeroth order, all switches | +0.000131 | +0.000259 |
| — 𝔤₁ | 0 | 0 |
| PORT-B's face tables | +0.046912 | +0.069357 |
| the cell part (WPF's query) | +0.245077 | +0.231135 |
| **total = WPF's proved W − the record** | **+0.631409** | **+0.864715** |

One at a time, from PORT-B's nodal base: first-order family −0.147 / −0.277 (its L alone −0.069 / −0.130, its forms
alone −0.104 / −0.065), letter-free parts −0.140 / −0.130 (𝔷′ and 𝔯_♯ alone), 𝔲₁ optimum −0.034 / −0.082, z
−0.005 / −0.012, K(υ) +0.006 / +0.009; every zeroth-order switch ≤ 2·10⁻⁴ on W, though t moves C_S^h by tenths of
a decade in both. The one difference in kind: at (2, D_A) the evaluator's own u1n is below PORT-B's rule (−0.039),
where at (1, D_A) it is above (+0.036). 𝔨_rec leads at the W node at every stage in both.

**The 𝔤₁ branch at (2, D_A).** The text's 1.0002 against the evaluator's G1X = 1.02 is 0.0086 decades on 𝔤₁C_S^h
(log₁₀(1.02/1.0002)); 0 on W at every node state and in the record, since 𝔨_rec leads; WPF's run used 1.0006 (0.0084),
which R-WPF's fix removes without moving W.

**The cell part at (2, D_A).** On PORT-B's choices: node floor 10.479910 (node (23, 24, 0)); WPF's query 10.711045;
a deeper query (32 cells a level, 15 levels) 10.629048 and (64, 19 levels, 6,720 cells) 10.613070, with the point floor
10.606428 beside it. So finer query cells take 0.098 of the 0.231, and the query then settles 0.127 above the node
floor, at the x ≈ −0.86 end (t ≈ −0.037, σ ≈ 0.94), with 𝔨_rec leading (94 % K_rec^r C₁^Γ). At (1, D_A) that residue
was mostly the coarse table and the zeroth-order rule, which O2 and ζ₀ removed; the same is expected here but not
measured: O2 at (2, D_A) needs the 22,893 cover cells with τ₁ within 0.02 of u* (refinement put half the cover there),
about 1,950 CPU-s, or 2,700 for all 32,209 within 0.15.

So the rise at (2, D_A), +0.80 over the stub's text W (WPF's figure; +0.86 over the record), has the same anatomy as (1, D_A)'s: all of the
node part is first order, led by the first-order family, then 𝔲₁'s rule and the coarse table, and the cell part is
about a quarter decade in both. (1, D*) and (2, D*) were not measured here.
