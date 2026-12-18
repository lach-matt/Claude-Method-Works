## SCOPE-D: scope the direction-resolved first-order step (the next lever on C₁ after the thresholds)
You are SCOPE-D for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 28489450. Use absolute paths.

**Context.** Chapter 87 (9,468 lines) holds the continuation theorem's sharpenings, the latest merged being sec:tl5-hfpsi (Section 57.36, 87:9166–9468). A writer is now drafting round 23, on the thresholds 𝔰₀ and 𝔰_θ; do not work on those. After the thresholds, the leading entry of 𝔰_*'s supremum is again the first-order constant C₁^(υ,·)(ΓB), with C_P⁰ next (notes/reports/G0w.md §2 and §4: the entry and C_P⁰ halved together price +0.26–0.29 at level 6).

P-GRD19's and P-GRD21's writers recorded a candidate that has never been attempted or priced (notes/reports/P-GRD21.md §1 (d); P-GRD19.md §(d)): **the direction-resolved first-order step.**
- (i) Keep |D̂_(∂_γ)B| in place of |∂_γ||D̂B| in the transport (87:8597, 87:7321).
- (ii) Recover D̂²Ψ(∂_γ, ·) at the face points. Its columns 0 and j are |T|⁻¹D̂_(∂_γ)ℒ_TΨ and Σc^ab_j D̂_(∂_γ)ℒ_(K_ab)Ψ up to the 𝔷 terms (87:8295–8296). These would be bounded with 𝔨₁ (87:8654–8656, 87:4176–4177) in place of |∂_γ|²𝔨₂′ (87:6650). Only column 1 (D̂²Ψ(1, 0), D̂²Ψ(1, 1) and the trace) keeps 𝔨₂′.
- (iii) lem:tl5-hfp-words, the 𝔄 couplings and the nonlinear part in that form.
- Candidate (c), the separation of the diagonal entries of the recovery, reduces to (d).

**Your task: scope only, do not draft chapter text.**
1. Decide, as mathematics, whether (i)–(iii) hold, with the exact steps and line references, and what each new constant is.
2. Price it. Patch a copy of the evaluator, scratchpad/g0w/levelG.py with its records in g0w/, in your own directory scratchpad/scoped/. Leave g0w/ untouched. Compute the hypothetical gain at G0w's optimum, at both levels and in all four cases, with what binds afterwards. Use nice 19, one job at a time: all four cores run a reference solver (scratchpad/bsolv/s1C_r, nice 5) that must not be touched.
3. Report what would be needed to draft it, the expected gain (as an upper figure where deduced), and any obstruction, in the form of notes/reports/P-GRD21.md's §1.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Kill only by exact PID. No background command past about 100 minutes.
- Keep notes in scratchpad/scoped/NOTES.md. Refer to the author as they/them.

**Hand back** with the report, also written to scratchpad/reader/reports/SCOPE-D.md (or in the hand-back if the write is refused).
