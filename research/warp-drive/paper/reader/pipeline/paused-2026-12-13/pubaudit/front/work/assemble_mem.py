import sys, os
sys.dont_write_bytecode = True
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, P)
import assemble
numbered, labels, p1 = assemble.number(assemble.load())
final, cnum, order, p2 = assemble.resolve(numbered, labels)
text = "\n".join(final).rstrip("\n") + "\n"
out = sys.argv[1]
open(out, "w", encoding="utf-8").write(text)
import json
json.dump(labels, open(out + ".labels.json", "w"), ensure_ascii=False)
# map source file:line for each output line
src = []
for fname, lines in numbered:
    for i, ln in enumerate(lines, 1):
        src.append("%s:%d" % (fname, i))
open(out + ".srcmap", "w").write("\n".join(src) + "\n")
print(len(labels), p1 + p2)
