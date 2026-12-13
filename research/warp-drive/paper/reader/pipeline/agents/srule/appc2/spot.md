### Certified outcomes {#sec:appc-outcomes}

The targets of a case are one tenth of the bounds its closing needs: for the residual f̃_ab and its derivatives of
order at most 3, unweighted, the target ϱ_t; for the weighted derivatives of order at most 4 of [[sec:appc-norm]], the
target f. The allocated targets f_ij are [[eq:appc-target]], and B_ij is the largest of the weighted certificates
[[eq:appc-certificate]] of element (i, j); B^ϱ_ij is the largest of its unweighted certificates of order at most 3.

    case        ϱ_t          f            elements   B^ϱ_ij against ϱ_t; B_ij against f_ij
    (1, D_A)    10^(−32.3)   10^(−32.2)   2 × 2      ⟨to be entered⟩ [[pending:computational-appc-1a]]
    (2, D*)     10^(−36.9)   10^(−36.4)   2 × 2      ⟨to be entered⟩ [[pending:computational-appc-2d]]
    (1, D*)     10^(−39.6)   10^(−39.5)   3 × 2      ⟨to be entered⟩ [[pending:computational-appc-1d]]

The targets are those of the closing conditions of [[thm:tl5-hfv]] at level four with the constants evaluated for the
three cases [[pending:computational-appc-targets]]. For each element [[sec:appc-spot]] also gives the parameters of its
certificate: the box 𝔅, ρ, N, the coverings of [[lem:appc-analytic]] (i) and (ii), the numbers r_s, q_R and M, and the
numbers B^(ab)_(ij,α).

### Digests and spot values {#sec:appc-spot}

This section gives, for each case, the digests of the rule's output and values at which an execution of the rule can be
checked step by step. Numbers of 𝔽 are given as the integers 2^B x, in decimal.

**The constants of [[def:appc-functions]] and a seed value.** These do not depend on the case:

    π̂              6710401180212168915155840974220003240804194089427148950727106424351713218671805380099500388914024
    L̂₂             1480553391661173448385607439722553250922680800745876974795605978609098082859138712941075737848892
    ξ̂₀             −19448118961787249758697770489485831636681758074956717866260933794473903397724388444760307232329194
    â               4271974071841820164790043412339104229205409044713305539894083215644439451561281100045924173873
    λ̂, 2nd seed    675458408610196755069319590639326181096577024839629319426598901845226755435630329500406877694759
    R_s(ξ̂₀, 1/2)   21888656143208885654860655435538253598689032092399723165933380653658105854163583805362726430717098
    exp 1           5806214745567907793827207199747154474831678955875791827999719186332486788515497861603488166640596
    log 3           2346621606098482852055627154088321384887989782142662884852067216869972863699088419254417012201366
    sin 1           1797371114653268017783996239609576730065324537593303590338720915492505199919304178104972334650448

The last three are values of the functions of [[def:appc-functions]] at 1 and at 3; R_s(ξ̂₀, 1/2) is the radius R_s of
[[def:appc-rule-seed]] at (ξ̂₀, 1/2), the areal radius r_s = 10.2475603901… of the seed at u = −10, v = 1/2 in
[[eq:cone-v]].

**Per case.** For each of the cases (1, D_A), (2, D*) and (1, D*):
- the digest of the case ⟨to be entered⟩;
- for each segment, the digest of its hand-off state ([[def:appc-handoff]]) ⟨to be entered⟩;
- for each block (i, j, F): its digest, the number of nonzero z, the sums S₁, S₂, S₀ of [[eq:appc-sums]], and z₀₀₀,
  z₁₀₀, z₀₁₀, z₀₀₁ ⟨to be entered⟩;
- values in the first cells, as integers 2^B x: R_s at the first node (ξ₀, v₀) of cell (0, 0); G_m and G_R of
  [[def:appc-rule-data]] at the nodes (v_0, x_0) and (v_(p_v), x_0) of row 0, the latter after the N_Ray sweeps; the
  maximum of |r| in each outer step of [[def:appc-iteration]] in cell (0, 0); G^m_(p_ξ p_v 0) of cell (0, 0) and of
  cell (0, 1); and the value Γ^m_000 of the first element ⟨to be entered⟩ [[pending:computational-appc-spot]];
- the parameters of each element's certificate (see [[sec:appc-outcomes]]) ⟨to be entered⟩.
