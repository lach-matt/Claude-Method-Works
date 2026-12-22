import sys, re
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble
numbered, labels, p1 = assemble.number(assemble.load())
def res(line):
    return assemble.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "[[?]]"), line)
fname = sys.argv[1] if len(sys.argv) > 1 else "46-s27-nonlinear.md"
src = open("/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/"+fname, encoding="utf-8").read().split("\n")
# resolved version of this chapter from numbered
nl = dict(numbered)[fname]
bad = 0
for i, (s, n) in enumerate(zip(src, nl), 1):
    r = res(n)
    if len(s) > 121: print("SRC", i, len(s)); bad += 1
    if len(r) > 121: print("RES", i, len(r)); bad += 1
    if "\\" in s: print("BACKSLASH", i); bad += 1
print("lines", len(src), "problems", bad)
# forbidden starts on wrapped prose lines (non-indented lines following a non-blank prose line)
for i in range(1, len(src)):
    prev, cur = src[i-1], src[i]
    if prev.strip() and not prev.startswith("    ") and cur and not cur.startswith(" "):
        for p in ("+ ", "- ", "* ", "> ", "#", "=", "|"):
            if cur.startswith(p):
                print("FORBIDDEN-START", i+1, repr(cur[:30]))
