import sys, json, re, hashlib
sys.path.insert(0, "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1")
from wrap import wrap

S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/"
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/"
part1 = open(S + "part1.md", encoding="utf-8").read().rstrip("\n").split("\n")
PL = json.load(open(S + "placement.json", encoding="utf-8"))
END = len(part1)

out = list(part1)
out += ["", "## Placement", ""]
out += wrap("This section and the two after it are instructions for the merge, not text of the edition. Each old text "
            "is copied from the chapter as it stands at HEAD (commit fb87f2fc; chapter 33 md5 "
            "9571426c902bea231329690543c17455, chapter 95 md5 66591dd9e2c8ea3b473734520ba92b4a, chapter 23 md5 "
            "58661f3220bae91f567080b61ae42d3d, chapter 98 md5 636613260a16fe478f9e06a7e27cacd4), as whole lines "
            "between the fences, and occurs exactly once in its chapter. Each new text replaces its old text as a "
            "whole, with the line breaks shown; no rewrapping is needed, and every line has at most 121 characters, "
            "also after the labels resolve. Line numbers are those of these files and serve only to find the place. "
            "P-G1 is merged before P-G24b; see the section on the merge order.", 121)
out += ["", "### Chapter 33", ""]
out += [l.replace("{PART1END}", str(END)) for l in PL["33"]]
out += ["### Chapter 23", ""]
out += PL["23"]
out += ["### Chapter 27", ""]
out += wrap("No change. [Hin23d, Lemma 2.25] (27:1256 and 27:1529) is the same lemma, \"Fourier transform of symbols: "
            "conormal case\", with the same statement, in arXiv version 1 (p. 41) and in the published version, arXiv "
            "version 2 (p. 43). Neither site cites a page.", 121)
out += ["", "### Appendix A (chapter 95)", ""]
out += PL["95"]
out += ["### Bibliography (chapter 98)", ""]
out += PL["98"]
out += wrap("[Hin26d] and [Hin26a] are unchanged; after these changes [Hin23d] is cited only in chapter 27, and "
            "[Hin26a] in chapter 33 only as an attribution of statements and display numbers.", 121)
out += [""]

# merge order (filled from overlap.json)
ov = json.load(open(S + "overlap.json", encoding="utf-8")) if __import__("os").path.exists(S + "overlap.json") else None
out += ["## Merge order with P-G24b", ""]
mo = [
    "P-G1 is merged first, then P-G24b. P-G24b copied its old texts from chapter 33 with md5 "
    "007858d84d3f7b2ba03c0c84d0338749, before the merge of P-T49; the current file differs from it by one line added "
    "near line 115 and by the new section at the end, so from line 116 on its line numbers are one less than those "
    "above. The old texts of the two files were compared in the current chapter:",
]
for p in mo:
    out += wrap(p, 121)
    out += [""]
bul = [
    "C33-11 contains the old text of T41. After C33-11, use variant A of T41: its old text is the last two lines of "
    "the new text of C33-11, which this revision keeps unchanged.",
    "C33-12 and T7 share the words \"[[lem:iv5-0-5]] (6) on supp ψ′.\" at the start of line 1534: the old text of T7 "
    "ends with them and that of C33-12 begins with them. The new text of C33-12 keeps them at the start of its first "
    "line, so after C33-12 the old text of T7 is found exactly once, and T7 replaces it without touching the rest of "
    "the line.",
    "C33-20 inserts a paragraph before the line that begins the old text of T34 and changes no character of it; after "
    "both, the paragraph of C33-20 stands before the new text of T34, as P-G24b asks.",
    "Adjacent lines, no shared character: T42 (line 1463) and C33-9 (line 1464); T5 (line 1505) and C33-10 "
    "(line 1506).",
    "No other old text of one file shares a character with an old text of the other.",
]
for b in bul:
    w = wrap(b, 119)
    out += ["- " + w[0]] + ["  " + x for x in w[1:]]
out += [""]
if ov:
    out += wrap(ov["summary"], 121)
    out += [""]

# crosswalk rows
lab = {}
for i, ln in enumerate(part1, 1):
    for m in re.finditer(r"\{#((?:sec|def|lem|prop|eq|thm|rem|cor):[a-z0-9\-]+)\}", ln):
        lab[m.group(1)] = i
order = sorted(lab, key=lambda k: lab[k])
starts = [lab[k] for k in order if not k.startswith("eq:")]


def rng(k):
    a = lab[k]
    if k.startswith("eq:"):
        return a, a
    if k.startswith("sec:"):
        return 1, END
    nxt = [s for s in starts if s > a]
    b = (nxt[0] - 1) if nxt else END
    # for lemmas/propositions stop at the end-of-proof line
    if k.split(":")[0] in ("lem", "prop"):
        for j in range(a, b + 1):
            if part1[j - 1].rstrip().endswith("∎"):
                b2 = j
        b = b2
    while part1[b - 1].strip() == "":
        b -= 1
    return a, b


names = {
    "sec:iv5-calc": ("proof G1, the calculi", "new section; replaces preprint citations"),
    "def:iv5-calc-cells": ("proof G1, cells", "4 + 1 cells; classes via P' x M"),
    "lem:iv5-calc-structure": ("proof G1, structures", "structures, weights, symbols"),
    "def:iv5-calc-micro": ("proof G1, microsupport", "two-sided microsupport, Ell, WF'"),
    "lem:iv5-calc-disjoint": ("proof G1, disjoint supports", "[Hin26d] Prop. 3.55, Def. 3.34"),
    "lem:iv5-calc-d": ("proof G1, property (D)", "at X_0 and Sigma^#"),
    "lem:iv5-calc-dual": ("proof G1, duality", "supported/extendible spaces"),
    "lem:iv5-calc-reg": ("proof G1, regulariser", "J_eps = Op(<eps zeta>^(-K))"),
    "prop:np-10-65-a": ("proof G1, the calculi", "replaces NP 10.65 (a); (a)-(j) proved"),
    "eq:iv5-calc-ell": ("proof G1, elliptic estimate", "new display"),
    "lem:iv5-calc-garding": ("proof G1, margin bound", "replaces the sharp Gårding step"),
    "eq:iv5-calc-garding": ("proof G1, margin bound", "new display"),
    "lem:iv5-calc-q0": ("proof G1, bound for Q_0", "replaces Q_0 = Theta*Theta + R"),
    "eq:iv5-calc-q0": ("proof G1, bound for Q_0", "new display"),
}
out += ["## Crosswalk rows (chapter 33)", ""]
out += wrap("Delete the row of prop:np-10-65-a (after the row of def:iv5-0-1), and insert the fourteen rows below, in "
            "this order, after the row of lem:iv5-0-5 and before the row of sec:iv5-1, with the four tab-separated "
            "columns of the chapter's rows. PIN stands for the commit that holds this version of this file; the merge "
            "pins it, as for the other proof files. The line ranges are those of this file.", 121)
out += ["", "```text"]
for k in order:
    a, b = rng(k)
    nm, note = names[k]
    src = "paper/reader/proofs/P-G1.md@PIN:%d" % a if a == b else "paper/reader/proofs/P-G1.md@PIN:%d-%d" % (a, b)
    out.append("%s\t%s\t%s\t%s" % (k, src, nm, note))
out += ["```", ""]
out += wrap("Notes to append to existing rows, each after \"; \" (or as the note, where the note is empty):", 121)
out += [""]
notes = [
    ("def:iv5-0-1", "G1: the calculus is that of sec:iv5-calc; the spaces on Omega defined in lem:iv5-calc-dual (C33-1, C33-2)"),
    ("prop:iv5-1-2", "G1: proof by prop:np-10-65-a (e) with the cut-offs (C33-5)"),
    ("prop:iv5-1-3", "G1: regulariser lem:iv5-calc-reg; commutant, (5.26), absorption by prop:np-10-65-a (C33-6 to C33-9)"),
    ("prop:iv5-2-1", "G1: (5.44) by lem:iv5-calc-q0, (5.45) by lem:iv5-calc-garding, 9C_2 + 2 for 2C (C33-10 to C33-12)"),
    ("prop:iv5-3-1", "G1: Q-terms with the weight rho_sf (C33-13)"),
    ("prop:iv5-4-1", "G1: weighted Q-terms of prop:iv5-3-1 (C33-14)"),
    ("prop:iv5-5-2", "G1: Q-terms by lem:iv5-calc-q0 and lem:iv5-calc-garding (C33-15)"),
    ("prop:iv5-7-1", "G1: strong sense at fibre infinity by the regularisation in prop:iv5-1-3 (C33-16)"),
    ("thm:iv5-7-3", "G1: duality of the supported and extendible spaces, uniform in h, by lem:iv5-calc-dual (C33-17)"),
    ("lem:iv5-8-1", "G1: uniformity in b by prop:np-10-65-a (j) (C33-18)"),
    ("sec:iv6-2", "G1: eb-structure of def:iv5-calc-cells, calculus by prop:np-10-65-a (i) (C33-19)"),
    ("thm:iv6-2-1", "G1: Q-terms at the cone face by lem:iv5-calc-q0 and lem:iv5-calc-garding (C33-20)"),
]
out += ["```text"]
for k, t in notes:
    out.append("%s\t%s" % (k, t))
out += ["```", ""]
txt = "\n".join(out).rstrip("\n") + "\n"
open(S + "P-G1.new.md", "w", encoding="utf-8").write(txt)
json.dump({"rows": [(k,) + rng(k) for k in order], "notes": notes, "end": END}, open(S + "rows.json", "w"))
print("lines", txt.count("\n"), "END", END)
