# Brief X-OPEN: settle two items left open for the merge (Chapters 37–38, and the name S_A in Chapters 51–53)

You work on the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum
Spacetimes". The paper is at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (chapters in chapters/).
Printed chapter numbers: 45-s26-*.md is Chapter 37, 46-s27-nonlinear.md Chapter 38, 81-class-system.md Chapter 51,
82-vlasov.md Chapter 52, 83-localised-data.md Chapter 53. Scratch root: S=/tmp/claude-0/s/973586964190/scratchpad.
Your directory: $S/fullread/X-OPEN/. Write nothing in the repository.

Build the text as the merge will print it: `sh $S/merge/run_trial19.sh $S/fullread/X-OPEN/base` (it copies chapters/
there and applies every confirmed patch list and the pending repairs; it writes nothing else). Your patches apply
LAST, after everything in that script, so each "old" must occur exactly once in that base. Line numbers below are
approximate; find the text.

## Item 1: F-R2O-46 (ungraded, low confidence) — is a choice of constants in Chapter 38 circular?

Second reader R2-O ($S/fullread/R2-O/REVIEW.md, section "Own findings", the out-of-unit note) wrote:
- 46:287 (Chapter 38) decreases c, "which nothing chosen before it depends on";
- but 45:121–126 (Chapter 37) makes R₀ depend on the c of lem:iv2-2-1, through the "r₀ large" clauses
  (lem:iv2-2-3, where prop:iv-4-1 is used with δ = c/8 and ρ₁ = ρ₁(δ));
- if Chapter 38's smaller c is fed back into lem:iv2-2-1, R₀ may need re-fixing;
- R2-O's own estimate suggested the τ′-bound is uniform in c once r₀ ≥ 4|C″| + 4, but prop:iv-4-1 as stated needs
  ρ₁(δ); it did not settle this.

Decide: is there a circular choice (or a silent dependence that breaks a stated order of constants)? Trace which c is
lowered at 46:287, whether it is the c that R₀ was fixed with, and in what order Chapters 37–38 fix c, R₀ and the
rest. If it is circular, say whether the fix is a reordering or a uniformity statement of a few sentences (then write
the patch) or a new argument (then grade it and write "REPAIR NEEDED" with a sketch). If it is not circular, say why
in a few lines. Grade it M / m / n or "not a finding".

## Item 2: RR44-r2-n1 (n) — S_A names two different objects

Second reader R2-S ($S/fullread/R2-S/REVIEW.md, "RR44-r2-n1") found that S_A names both
- closed G-invariant sets S_A ⊂ Σ_τ0 (Chapter 51 about lines 269, 1153, 1157, 1176, 1265–1267, 1285; Chapter 52's
  compact sets about 990–1012; Chapter 53 about line 332, "supp q_A ∩ Σ′_L ⊂ S_A"), and
- the right side of the Raychaudhuri equation in (Aug3), S_A := −(Θ_A − κ_A1 − κ_A2)² − … (Chapter 51 about 278,
  281, 283, 292, 319, 1195–1201; Chapter 52 about 1023–1028; most of Chapter 53's uses, with S_A^ax and S_A^♮).
Another reader (R2-X) kept S_A for the sets in its own patches. The coordinator's decision: rename the SETS, to 𝒮_A
(script S), unless 𝒮_A or 𝒮 already means something else anywhere in the edition — check every chapter, the front
matter and the appendices first; if it is taken, choose another symbol that is free and say which.

Do it as patches on the base: every occurrence that means the sets, in every chapter (including T_(τ0,U)(S_A) and
any S_A inside patched text such as Step 10 of the proof of thm:class-stability), and nothing that means the function.
Leave Chapter 53 lines about 3300–4060 alone unless a set occurrence is there (another reader is working there); list
any you find. Check afterwards that no set use is left as S_A and no function use became 𝒮_A, by reading each
remaining occurrence in context.

## What to deliver

- $S/fullread/X-OPEN/REPORT.md: Item 1's verdict with its reasoning and grade; Item 2's symbol choice, the list of
  every site renamed (file, line in the base, a few words of context) and of every S_A left as the function.
- $S/fullread/X-OPEN/patches.json: all your patches, ids XOPEN-1, XOPEN-2, …, format {"id","file","old","new"},
  each "old" occurring exactly once in the base at its turn (apply them in list order).
- $S/fullread/X-OPEN/checks/: a script that applies your patches to a copy of the base and runs assemble.py --check
  and lint.py --chapters in a tree under $S/fullread/X-OPEN/ (copy assemble.py, lint.py, STYLE.md and OUTLINE.md from
  the paper's directory beside a chapters/ directory); both must report 0. Do not use $S/merge/check.sh: it
  rewrites a shared directory another reader may be using.

## House rules for chapter text

- New lines at most 120 characters. No wrapped line may begin with "|", "=", "-", "+", "*", ">" or "N." (a number
  and a full stop). Rewrap only the lines you touch.
- No file names, program names or code in chapter text.
- Keep labels and the paper's notation otherwise; do not renumber.
- Do not read or cite method/, drive/, extracted/ or recovered/.

Hand back with the files' md5s and a short report.
