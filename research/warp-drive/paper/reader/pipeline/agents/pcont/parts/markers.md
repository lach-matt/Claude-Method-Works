## 4. The markers the statement depends on

The theorem is written to be true as stated once every marker below closes, the two prerequisite merges of section 0
are made, and the closing of `[[pending:computational-appc-targets]]` includes the rate test of item 2 in section 5.
It proposes no new marker, but item 2 of section 5 may need one.

Already carried by Appendix C (`proofs/P-APPC2.md`, a0e95774):

| marker | used in | for |
|---|---|---|
| `[[pending:computational-appc-parameters]]` | Step 1 | the parameters with which the rule defines each case's ĝ |
| `[[pending:computational-appc-1a]]`, `-2d`, `-1d` | Steps 1 and 3 | every element certified for each case: R > 0 on D (Step 1); the first two hypotheses of `lem:appc-closing` (Step 3) |
| `[[pending:computational-appc-spot]]` | Step 1 | r_s and q_R, which are the parameters of the certificates |
| `[[pending:computational-appc-targets]]` | Step 3 (twice) | the setting of `thm:tl5-hfaleph4` (rates, 𝔰₁, ϑ₁, ϑ₂, r_ℵ, s_ℵ, the split), and its hypothesis (b) |

Proposed by S-DATA in the form R-S-DATA asked for (`notes/reports/S-DATA.md` l.424–435), not yet in the tree:

| marker | used in | for |
|---|---|---|
| `[[pending:lem-appc-data]]` | Step 3 | the proof of `lem:appc-data` |
| `[[pending:computational-appc-data-1a]]`, `-2d`, `-1d` | Step 3 | enclosures of η₀ and δ_w for each case (η₀ ≤ η₀^♯, δ_w ≤ ε^♯) |
| `[[pending:computational-appc-gauge-1a]]`, `-2d`, `-1d` | Step 2 | enclosures of ε₀, ε₁ and K̄₁ for each case, and the condition of `thm:tl5-xt` (c) |

**Which markers each part needs.** Each case of parts (a) and (b) needs `parameters`, `targets`, `spot` and
`lem-appc-data`, together with that case's three suffixed markers (`-1a` for (1, D_A), `-2d` for (2, D*), `-1d` for
(1, D*)).

Part (c) uses only the D* cases. At the first seed it needs `-1d`, not `-1a`; at the second seed it needs `-2d`. So
D_A is covered at both seeds even if (1, D_A) never closes, and (1, D_A) is then a second, independent route at the
first seed.
