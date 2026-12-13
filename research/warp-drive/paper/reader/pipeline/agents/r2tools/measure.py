import sys
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble
numbered, labels, p1 = assemble.number(assemble.load())
def res(line):
    return assemble.REF_RX.sub(lambda m: labels.get(m.group(1)+":"+m.group(2), "[[UNDEFINED %s]]" % m.group(0)), line)
text = open(sys.argv[1], encoding="utf-8").read().split("\n")
inblock = False
for i, l in enumerate(text, 1):
    if l.startswith("```"):
        inblock = not inblock; continue
    if not inblock: continue
    r = res(l)
    flag = ""
    if len(l) > 121 or len(r) > 121: flag += " TOO-LONG"
    if "UNDEFINED" in r: flag += " UNDEF"
    if "\\" in l: flag += " BACKSLASH"
    for p in ("+ ", "- ", "* ", "> ", "#", "=", "|"):
        if l.startswith(p): flag += " FORBIDDEN-START"
    if flag: print(i, len(l), len(r), flag, l[:60])
print("checked")
