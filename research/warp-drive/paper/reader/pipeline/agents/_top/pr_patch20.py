p='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pr141_body_new.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a)); t=t.replace(a,b)
rep("- **PREFLIGHT** (`notes/reports/PREFLIGHT.md`; its reader is running):","- **PREFLIGHT** (`notes/reports/PREFLIGHT.md`, the reader's fixed copy; review `notes/reviews/R-PREFLIGHT.md`):")
rep("Which row to pin is left open until the reader reports.",
 "The reader (three major findings, all on (1, D_A)): the text's faces on τ-slabs lower f by 0.071 decades more than PREFLIGHT's (rule row −21.20 / −20.95); its 𝒢^Φ were node floats, so f can fall by up to 0.16 more; and the chart factor is already counted, so the 0.06 case is withdrawn. Against an estimated B₃ ≈ 1.2·10⁻²⁴ the production's element (2,1) keeps 0.78 decades at the rule row (0.51 at the worst allowance) and 1.2 or more under every other option. Coordinator's decision (the author may overrule it): the (1, D_A) re-pin waits for the proved figures and takes the rule row; the production keeps a positive margin under every option, so nothing needs choosing now.")
rep("- **R-PREFLIGHT:** the independent reader of PREFLIGHT (below).\n",
 "- **WPF, WPP, WPE, WPH:** the rest of the proved evaluation that can be built before the jets pass, with stub letters and couplings through one provider interface, each validated against the evaluator in all four cases: the first-order constants, recovery and W (WPF); the counts and level-four products (WPP); the rates, first measuring in float whether the evaluator's rates pass the text's admissibility test (WPE, the one package graded high risk); the closing, the targets and the re-pin by the appendix's rule (WPH).\n")
rep("is in progress (13 of 30 columns)","is in progress (14 of 30 columns)")
open(p,'w').write(t)
