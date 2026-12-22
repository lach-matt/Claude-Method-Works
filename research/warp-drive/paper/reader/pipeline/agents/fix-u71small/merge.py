import sys, re, os
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, R)
import importlib.util
spec = importlib.util.spec_from_file_location("asm", os.path.join(R, "assemble.py")); asm = importlib.util.module_from_spec(spec); spec.loader.exec_module(asm)
pf = open(os.path.join(R, "proofs/P-U71-small.md"), encoding="utf-8").read().split("\n")
ch = open(os.path.join(R, "chapters/71-explicit-constants.md"), encoding="utf-8").read()
L = ch.split("\n")
# new blocks: paragraphs following each "by:" / "by the two lines:" line
blocks = []
for i, ln in enumerate(pf):
    if ln.endswith("by:") or ln.endswith("by the two lines:"):
        j = i + 2; b = []
        while j < len(pf) and pf[j] != "":
            b.append(pf[j]); j += 1
        blocks.append("\n".join(b))
print("blocks", len(blocks))
def lines(a, b): return "\n".join(L[a-1:b])
old = [
 lines(162,166), lines(1431,1434), lines(1460,1461), lines(1465,1467), lines(1493,1493), lines(1938,1940),
 lines(1953,1953), lines(1960,1961), lines(2231,2231), lines(2243,2245), lines(2466,2466), lines(2473,2473),
 lines(2489,2491), lines(4317,4319), lines(22,23), lines(2519,2519)]
names = ["1","2","3","4","5","6","7a","7b","8b","8c","11a","11b","11c","12","13","14"]
assert len(blocks) == len(old), (len(blocks), len(old))
# check the quoted anchors of each header occur exactly once (begin/end strings quoted in the instructions)
pairs = list(zip(names, old, blocks))
inline = [("8a", "(The loss of Φ and the two other components of d_NM.)", "(The loss of Φ and the losses of the other two results.)"),
          ("9", "(ii) d_NM = max(d_R, d_FM, d_Ψ) with", "(ii) d_NM ≥ max(d_R, d_FM, d_Ψ) with"),
          ("10a", "If d_R > 62N_Λ + 10, then d_NM = d_R.", "If d_R > 62N_Λ + 10, then d_R = max(d_R, d_FM, d_Ψ)."),
          ("10b", "d_NM = max(d_R, d_FM, d_Ψ) with d_FM, d_Ψ ≤ 62N_Λ + 10.", "d_FM, d_Ψ ≤ 62N_Λ + 10.")]
new = ch
for nm, o, n in pairs:
    c = ch.count(o)
    print("old", nm, "occurs", c, "times; lines", o.count("\n")+1, "->", n.count("\n")+1)
    assert c == 1
    # first/last words of block consistent with the old span ends
    new = new.replace(o, n)
for nm, o, n in inline:
    c = ch.count(o); print("inline", nm, "occurs", c); assert c == 1
    new = new.replace(o, n)
# also check the quoted begin/end anchors in the instruction text
anchors = ['"[[thm:ii-g-2-1]] is applied in the proof of"', '"([[thm:loss-d]])."']
# insert the subsection before the heading of sec:ec-linear
start = pf.index("#### The smallness orders and the loss of the Nash–Moser step {#sec:cs-small}")
end = pf.index("### Placement, and the texts that change")
sub = "\n".join(pf[start:end]).rstrip("\n") + "\n\n"
h = "### The first constants of the linear theory"
k = new.index(h); assert new.count(h) == 1
new = new[:k] + sub + new[k:]
# number and resolve with the edition's own routines
chs = asm.load()
chs = [(f, (new.split("\n") if f == "71-explicit-constants.md" else ls)) for f, ls in chs]
numbered, labels, p1 = asm.number(chs)
final, cnum, order, p2 = asm.resolve(numbered, labels)
print("problems", p1 + p2)
for key in ["lem:cs-sharp","lem:uc-small-orders","rem:uc-small-reading","prop:uc-d-small","sec:cs-small","eq:cs-sharp","eq:uc-small","eq:uc-small-diff","eq:uc-d-small"]:
    print(key, labels.get(key))
# line checks on chapter 71 (source and resolved)
nl = dict(numbered)["71-explicit-constants.md"]
res = [asm.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "??"), x) for x in nl]
src = new.split("\n")
bad = [(i+1, len(x)) for i, x in enumerate(src) if len(x) > 121]
badr = [(i+1, len(x)) for i, x in enumerate(res) if len(x) > 121]
print("source >121:", bad); print("resolved >121:", badr)
# changed/new lines: forbidden starts
oldset = set(L)
forb = ("+ ", "- ", "* ", "> ", "#", "=", "|")
for i, x in enumerate(src):
    if x not in oldset and x.startswith(forb) and not x.startswith("####"):
        print("forbidden start at", i+1, x[:60])
# proof file itself: source and resolved lengths, forbidden starts
pres = [asm.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "??"), x) for x in pf]
print("proof src >121:", [(i+1, len(x)) for i, x in enumerate(pf) if len(x) > 121])
print("proof resolved >121:", [(i+1, len(x)) for i, x in enumerate(pres) if len(x) > 121])
print("proof unresolved:", [i+1 for i, x in enumerate(pres) if "??" in x])
print("proof forbidden starts:", [(i+1, x[:40]) for i, x in enumerate(pf) if x.startswith(forb) and not x.startswith("####") and not x.startswith("### ")])
print("max proof src", max(len(x) for x in pf), "max proof res", max(len(x) for x in pres))
open("merged71.md", "w", encoding="utf-8").write(new)
open("resolved71.md", "w", encoding="utf-8").write("\n".join(res))
# line of 10a after replacement
for i, x in enumerate(src):
    if "then d_R = max(d_R, d_FM, d_Ψ)." in x: print("10a line", i+1, len(x), len(res[i]))
