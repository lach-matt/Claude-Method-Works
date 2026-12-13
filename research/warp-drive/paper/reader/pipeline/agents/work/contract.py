import sys, re
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, P)
import assemble
chs = assemble.load()
merged = open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/71-merged.md", encoding="utf-8").read().split("\n")
chs2 = [(f, merged if f == "71-explicit-constants.md" else L) for f, L in chs]
numbered, labels, p1 = assemble.number(chs2)
prf = open(P + "/proofs/P-U71-small.md", encoding="utf-8").read().split("\n")
# label resolution for proof file text (labels defined in proof file -> use merged numbering)
def resolve(ln):
    ln = assemble.RES_RX.sub(lambda m: "**%s 49.x**" % m.group(1), ln)
    ln = assemble.EQ_RX.sub("    (49.5x)", ln)
    return assemble.REF_RX.sub(lambda mm: labels.get(mm.group(1)+":"+mm.group(2), "UNDEF:"+mm.group(2)), ln)
bad = 0
for i, ln in enumerate(prf, 1):
    r = resolve(ln)
    if len(ln) > 121 or len(r) > 121:
        print("LONG", i, len(ln), len(r)); bad += 1
    if "UNDEF:" in r: print("UNDEF", i, r[r.index("UNDEF:"):r.index("UNDEF:")+40]); bad += 1
    if "\\" in ln: print("BACKSLASH", i); bad += 1
mx = max(len(resolve(l)) for l in prf)
print("proof max source", max(len(l) for l in prf), "max resolved", mx)
# wrapped-line starts: a line that continues a paragraph (previous line nonblank and not a display) starting with forbidden marker
forb = ("+ ", "- ", "* ", "> ", "#", "=", "|")
def wrapped_flags(lines, tag):
    for i in range(1, len(lines)):
        ln, prev = lines[i], lines[i-1]
        if prev.strip() == "" or ln.startswith("    "):
            continue
        if ln.startswith(forb):
            print(tag, "WRAPPED-START", i+1, repr(ln[:50]))
wrapped_flags(prf, "proof")
# headings in proof
for i, ln in enumerate(prf, 1):
    if ln.startswith("#"): print("heading/line starting #:", i, ln[:60])
# label keys lowercase
for m in re.finditer(r"\{#([A-Za-z]+):([^}]*)\}|\[\[([A-Za-z]+):([^\]]*)\]\]", "\n".join(prf)):
    key = m.group(2) or m.group(4)
    if key != key.lower(): print("UPPER KEY", key)
print("bad", bad)
# merged chapter: wrapped-line flags only in changed regions
orig = open(P + "/chapters/71-explicit-constants.md", encoding="utf-8").read().split("\n")
import difflib
sm = difflib.SequenceMatcher(None, orig, merged, autojunk=False)
newidx = set()
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ("replace", "insert"):
        newidx.update(range(j1, j2))
for j in sorted(newidx):
    ln = merged[j]
    if j > 0 and merged[j-1].strip() and not ln.startswith("    ") and ln.startswith(forb):
        print("merged WRAPPED-START", j+1, repr(ln[:60]))
    if "\\" in ln: print("merged BACKSLASH", j+1)
print("changed/new lines in merged:", len(newidx))
