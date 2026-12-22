## 7. Selftest

`cd S/wpax && python3 run/vm.py code/axself.py` (md5 5aef7edab1401cbad799a3c553ca8492; log `logs/axself.log`). It needs
the s1xf copy after `axtest.sh s1xf` and `cmp/cmpax.jsonl`; `quick` skips the store test. Result: **6 of 6 pass, every
control caught**, 2.0 CPU-s, VmHWM 40 MB (computed; rerun 2026-12-12 15:29 UTC on the final code, as at 12:11). A test passes only if its claim holds and its
negative control fails; the selftest exits 1 otherwise.

| test | claim (kind) | result | negative control | control result |
|---|---|---|---|---|
| rec | `axmod.recursion` equals the hand expansion of eq:tl5-hfxi-recursion for N = 4 and lies above its exact value (containment), 500 random inputs | largest relative difference 3.1·10⁻¹⁵; above exact everywhere | the recursion without the ℋ′𝒜 term | disagrees |
| outward | `axmod.outputs` ≥ the exact (rational) √7ℳ, (ℱ^D² + ℱ^Y²)^(1/2) and recursion, 3,000 random inputs over 10⁻¹⁰⁰…10¹⁰⁰ (containment) | holds everywhere | the same in plain float, no upward step | falls below exact |
| scalar | ‖v_Z ↦ 𝔭²·ℛ^V v‖ = \|w_Z\| and the one-word norm = \|w\|, against the explicit 15 × 525 matrix of ℛ^V built slot by slot from the recovery lemma, 20 random (P, c, \|T\|) (P-AX1) | largest relative difference 3.3·10⁻¹⁶ | the explicit matrix without the exchange D̂²Ψ(A, 1) = D̂²Ψ(1, A) | differs from the weights |
| ineq | at the 16 nodes of §3.2 every true prime ≤ its Route A bound, ℳ^ℵ ≤ ℳ_0, 𝒜^Ξ (true) ≤ 𝒜^Ξ (Route A) (containment, FLOAT) | holds | Route A × 0.9 | fails at some node |
| memory | a child importing `axmem` and holding 300 MB exits 86 under `WPAX_MEMCAP_MB=100` (refusal) | rc 86 | the same child under 2,400 MB | rc 0 |
| store | on a copy of s1xf with `ax` written: `axcheck` passes (binding, outward, meet, isotony) | 0 problems | five tampered copies, each must fail and the checker must name the fault: a child's 𝒜^Ξ_30 raised far above its parent's (isotony), an `A_2_1_raw` lowered below the exact recursion (outward), an `Hp_0_raw` below `H_0` (inputs), a Q not min(raw, parent) (meet), a sidecar's chunk sha256 changed (binding); and `A` on a child whose parent sidecar names another module md5 (parent binding, refusal) | all five rc 1 with the fault named; the parent case refused, child not written |

The eleven refusals of §5 are the selftest's refusal claims on the real store interface; each left the store's files
byte-identical (md5 of every file before and after).
