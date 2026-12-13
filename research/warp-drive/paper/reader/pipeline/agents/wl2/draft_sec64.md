### 6.4 RC7cr's evaluator and V0

RC7cr's evaluator (R-PREFLIGHT's levelM_pf7c with W-L2's rates hook, wl2_rates) asserts that a rates file sits on its own
node grid, and forms φ by trapezoids on those nodes, with its strip and τ forms built on the node arrays. V0's 47 × 70
knots are not that grid. Resampling V0 onto it would change φ by up to 0.135 (the first control of the own-knot check in
§3), so it would no longer be V0; running V0 through pf7c needs a port of its φ to arbitrary knots, which was not done.
V0 and V0x therefore went through WPE's evaluator, as WPE-K ran them. That evaluator's case line fixes θ = 0.6875 at
(1, D_A), so its rule row under V0 and V0x is the present pin's leaf (𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴). RC7cr's settings sweep θ
over {0.625, 0.6875, 0.75} and the split over {0.99, 0.9, 0.8}; on the evaluator's rates and on WPE's depth-2 rates
their rule picks θ 0.75 (at 𝔵 0.17 and 0.2). Which row they pick under V0 is not known, and RC7cr's rule row under V0 and
V0x is left (What is left, item 2).
