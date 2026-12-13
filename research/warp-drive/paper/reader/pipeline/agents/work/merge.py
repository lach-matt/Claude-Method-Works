import re, sys, os
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, P)
prf = open(P + "/proofs/P-U71-small.md", encoding="utf-8").read().split("\n")
ch = open(P + "/chapters/71-explicit-constants.md", encoding="utf-8").read()

def L(a, b):  # proof lines a..b inclusive (1-based)
    return "\n".join(prf[a - 1:b])

def rx(s):
    parts = s.split()
    return r"[ \n]+".join(re.escape(p) for p in parts)

def find_unique(s, text):
    ms = list(re.finditer(rx(s), text))
    return ms

report = []
def span_lines(text, a, b):
    # extend to full lines
    st = text.rfind("\n", 0, a) + 1
    en = text.find("\n", b)
    if en < 0: en = len(text)
    return st, en

# (id, kind, start, end, new, expected_lines)
R = [
 ("1", "para", "[[thm:ii-g-2-1]] is applied in the proof of", "([[thm:loss-d]]).", L(319, 325), None),
 ("2", "lines", "[[def:ec-accounted-loss]], and d_NM the loss with which",
   "d = d_acc, [[thm:ii-g-2-1]] is applied at the regularity N_NM = 21d_NM + 6, d_NM ≥ d_acc, and:", L(330, 334), 4),
 ("3", "lines", "the index sets. At the computational point [[thm:uc-integer]] evaluates",
   "at most one below 3.30029 × 10⁵¹.", L(339, 341), 2),
 ("4", "lines", "([[eq:ii-g-2-5]]). *d_NM ≥ d_acc.* Hypothesis (iii)",
   "is one of the three whose largest is d_NM. By", L(346, 349), 3),
 ("5", "line", "d_NM with which [[thm:iii-k-3-2]] applies [[thm:ii-g-2-1]] (d ≥ d_acc, [[thm:loss-d]]), and let the Nash–Moser",
   None, L(354, 355), 1),
 ("6", "lines", "through the charge max(2, d_BG). For d_NM, and so for N_NM,",
   "so that d_NM equals it ([[thm:uc-integer]]). Given ε_K, the explicit part", L(362, 365), 3),
 ("7a", "line", "loss of the map Φ of [[thm:iii-j-2-4]], which governs the two other components of d_NM ([[lem:uc-phi-loss]]). Memberships",
   None, L(370, 370), 1),
 ("7b", "lines", "and d_NM are at most an integer D_acc < 1.57157·10⁵⁰, the largest single-step loss being below 6.4368·10³⁵",
   "against the lower bound 1.2497·10²⁴; [[rem:uc-missing]] states what the bound rests on. Throughout", L(376, 378), 2),
 ("8a", "inline", "(The loss of Φ and the two other components of d_NM.)", None,
   "(The loss of Φ and the losses of the other two results.)", None),
 ("8b", "line", "[[lem:ii-g-4-1]], are at most d_Φ + 8 = 62N_Λ + 10, and d_NM = max(d_R, d_FM, d_Ψ), with d_R ≥ d_acc the accounted loss",
   None, L(384, 384), 1),
 ("8c", "lines", "[[prop:iii-j3-5-4]] follows the proof of [[thm:iii-j-2-4]] step by step; so d_Ψ ≤ d_Φ + 8 as well. d_NM is the largest",
   "21d_NM + 6 is the regularity of", L(389, 391), 3),
 ("9", "inline", "(ii) d_NM = max(d_R, d_FM, d_Ψ) with", None, "(ii) d_NM ≥ max(d_R, d_FM, d_Ψ) with", None),
 ("10a", "inline", "If d_R > 62N_Λ + 10, then d_NM = d_R.", None, "If d_R > 62N_Λ + 10, then d_R = max(d_R, d_FM, d_Ψ).", None),
 ("10b", "inline", "d_NM = max(d_R, d_FM, d_Ψ) with d_FM, d_Ψ ≤ 62N_Λ + 10.", None, "d_FM, d_Ψ ≤ 62N_Λ + 10.", None),
 ("11a", "line", "{#eq:uc-integer}", None, L(402, 402), 1),
 ("11b", "line", "The two other components of d_NM satisfy d_FM, d_Ψ ≤ 1,038,326,399,999,948. At a level β ∈ (3, α],",
   None, L(407, 408), 1),
 ("11c", "lines", "c_* < C_*. As d_R ≥ d_acc ≥ 3R > 1.2497·10²⁴",
   "d_FM and d_Ψ are [[lem:uc-lambda]] (d). N_NM = 21d_NM + 6 by [[thm:loss-d]]. The statements at the levels above 3 are",
   L(413, 415), 3),
 ("12", "lines", "K < 1.22077·10¹⁴ ([[rem:ec-upper-point]]), instead of by M_c C_*,",
   "constructions produce are bounded in this paper only by k̄(λ).", L(420, 422), 3),
 ("13", "lines", "products ([[def:uc-choice]], [[def:cs-choices]]), d_acc and d_NM are at most",
   "most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter point lies outside the set on which [[thm:settling]]",
   L(428, 430), 2),
 ("14", "line", "the logarithmic orders that the level steps produce, which this paper bounds only by k̄(λ) ([[rem:cs-sharpness]]).",
   None, L(435, 438), 1),
]

text = ch
edits = []
for rid, kind, s, e, new, nl in R:
    ms = find_unique(s, ch)
    msg = "%-4s start-count=%d" % (rid, len(ms))
    if len(ms) != 1:
        report.append(msg + " PROBLEM"); continue
    a, b = ms[0].start(), ms[0].end()
    if e is not None:
        me = list(re.finditer(rx(e), ch))
        msg += " end-count=%d" % len(me)
        me = [m for m in me if m.start() >= a]
        b = me[0].end()
    if kind == "inline":
        st, en = a, b
    else:
        st, en = span_lines(ch, a, b)
        # alignment checks
        if kind in ("lines", "para"):
            if st != a: msg += " START-NOT-AT-LINE-START"
            if en != b: msg += " END-NOT-AT-LINE-END"
    old = ch[st:en]
    n = old.count("\n") + 1
    msg += " lines=%d" % n + ("" if nl is None or nl == n else " EXPECTED %d" % nl)
    report.append(msg)
    edits.append((st, en, new, rid, old))

edits.sort()
for i in range(len(edits) - 1):
    assert edits[i][1] <= edits[i + 1][0], ("overlap", edits[i][3], edits[i + 1][3])
out = []
pos = 0
for st, en, new, rid, old in edits:
    out.append(ch[pos:st]); out.append(new); pos = en
out.append(ch[pos:])
merged = "".join(out)

# insertion: proof lines 1..301 (subsection through paragraph after prop), before ### sec:ec-linear heading
sub_end = None
for i, ln in enumerate(prf):
    if ln.startswith("### Placement"):
        sub_end = i
        break
sub = "\n".join(prf[:sub_end]).rstrip("\n")
marker = "### The first constants of the linear theory {#sec:ec-linear}"
assert merged.count(marker) == 1
merged = merged.replace(marker, sub + "\n\n" + marker)
open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/71-merged.md", "w", encoding="utf-8").write(merged)
for r in report: print(r)
print("old texts:", len(R), "subsection lines:", sub_end)
