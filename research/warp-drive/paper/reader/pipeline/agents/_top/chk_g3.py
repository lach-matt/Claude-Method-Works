import sys, re
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble
chs = assemble.load()
numbered, labels, p1 = assemble.number(chs)
# resolve per chapter, keep file/line
bad = []
for fname, lines in numbered:
    if not (fname.startswith("63-") or fname.startswith("95-")):
        continue
    src = dict(chs)[fname]
    in_par = False
    for i, ln in enumerate(lines, 1):
        res = assemble.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "??"), ln)
        if len(res) > 121: bad.append(("resolved>121", fname, i, len(res)))
        if len(src[i-1]) > 121: bad.append(("source>121", fname, i, len(src[i-1])))
        if "\\" in src[i-1]: bad.append(("backslash", fname, i))
        prev = lines[i-2] if i > 1 else ""
        if prev.strip() and not prev.startswith("    ") and not ln.startswith("    "):
            for st in ("+ ", "- ", "* ", "> ", "#", "=", "|"):
                if res.startswith(st) and not src[i-1].startswith("- ") :
                    bad.append(("wrapstart", fname, i, st, res[:40]))
print("p1", p1)
for b in bad: print(b)
print("lem:own-maximal ->", labels.get("lem:own-maximal"), "; thm:own-data ->", labels.get("thm:own-data"),
      "; thm:std-sbierski ->", labels.get("thm:std-sbierski"))
