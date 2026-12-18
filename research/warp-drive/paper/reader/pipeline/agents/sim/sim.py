import sys, re
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, P)
import assemble
chs = assemble.load()
idx = [i for i,(f,_) in enumerate(chs) if f.startswith("71-")][0]
ch = chs[idx][1]
pf = open(P + "/proofs/P-U71-small.md", encoding="utf-8").read().split("\n")
def L(a, b): return "\n".join(ch[a-1:b])
def PL(a, b): return "\n".join(pf[a-1:b])
text = "\n".join(ch)
reps = [
 ("1", L(162,166), PL(298,304)),
 ("2", L(1431,1434), PL(309,313)),
 ("3", L(1460,1461), PL(318,320)),
 ("4", L(1465,1467), PL(325,328)),
 ("5", L(1493,1493), PL(333,334)),
 ("6", L(1938,1940), PL(341,344)),
 ("7a", L(1953,1953), PL(349,349)),
 ("7b", L(1960,1961), PL(355,357)),
 ("8t", "(The loss of Φ and the two other components of d_NM.)", "(The loss of Φ and the losses of the other two results.)"),
 ("8s", L(2231,2231), PL(363,363)),
 ("8p", L(2243,2245), PL(368,370)),
 ("9", "(ii) d_NM = max(d_R, d_FM, d_Ψ) with", "(ii) d_NM ≥ max(d_R, d_FM, d_Ψ) with"),
 ("10a", "If d_R > 62N_Λ + 10, then d_NM = d_R.", "If d_R > 62N_Λ + 10, then d_R = max(d_R, d_FM, d_Ψ)."),
 ("10b", "d_NM = max(d_R, d_FM, d_Ψ) with d_FM, d_Ψ ≤ 62N_Λ + 10.", "d_FM, d_Ψ ≤ 62N_Λ + 10."),
 ("11d", L(2466,2466), PL(381,381)),
 ("11s", L(2473,2473), PL(386,387)),
 ("11p", L(2489,2491), PL(392,394)),
 ("12", L(4317,4319), PL(399,401)),
 ("13", L(22,23), PL(407,409)),
]
for name, old, new in reps:
    c = text.count(old)
    print("rep", name, "count", c)
    text = text.replace(old, new)
# insertion
anchor = "### The first constants of the linear theory {#sec:ec-linear}"
assert text.count(anchor) == 1
sub = PL(1, 280)
text = text.replace(anchor, sub + "\n\n" + anchor)
newch = text.split("\n")
chs[idx] = (chs[idx][0], newch)
numbered, labels, problems = assemble.number(chs)
final, cnum, order, p2 = assemble.resolve(numbered, labels)
print("problems", problems[:5], len(problems), p2[:5], len(p2))
for k in ["lem:cs-sharp","lem:uc-small-orders","rem:uc-small-reading","prop:uc-d-small","sec:cs-small","eq:cs-sharp","eq:uc-small","eq:uc-small-diff","eq:uc-d-small","ch:explicit-constants"]:
    print(k, labels.get(k))
# line lengths in source and resolved for chapter 71
bad=0
for i, ln in enumerate(newch,1):
    if len(ln) > 121: print("SRC long", i, len(ln)); bad+=1
nl = dict(numbered)[chs[idx][0]]
for i, ln in enumerate(nl,1):
    r = assemble.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "XXXX"), ln)
    if len(r) > 121: print("RES long", i, len(r), r[:60]); bad+=1
print("long lines", bad)
# wrapped line starts
starts = ("+ ", "- ", "* ", "> ", "#", "=", "|")
prev=""
for i, ln in enumerate(newch,1):
    if prev.strip()!="" and not prev.startswith("    ") and ln.startswith(starts) and not ln.startswith("#"):
        print("WRAP?", i, ln[:50])
    prev=ln
# backslash, uppercase keys in proof file
pt = "\n".join(pf)
print("backslash", "\\" in pt)
print("upper keys", re.findall(r"\{#[a-z]+:[^}]*[A-Z][^}]*\}|\[\[[a-z]+:[^\]]*[A-Z][^\]]*\]\]", pt))
# proof-file lines
for i, ln in enumerate(pf,1):
    if len(ln)>121: print("PF long", i, len(ln))
open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/sim/ch71-new.md","w").write(text)
