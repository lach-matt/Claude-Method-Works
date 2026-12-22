import sys, os
sys.dont_write_bytecode = True
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pubaudit/front"
sys.path.insert(0, P)
import assemble
orig_load = assemble.load
def load():
    ch = orig_load()
    out = []
    for fname, lines in ch:
        f = os.path.join(S, fname)
        if os.path.exists(f):
            with open(f, encoding="utf-8") as h:
                new = h.read().split("\n")
            # match the loader's line form
            if lines and not lines[-1].endswith("\n") and lines[0].endswith("\n") is False:
                pass
            ref = open(os.path.join(P, "chapters", fname), encoding="utf-8").read()
            # reproduce loader conversion on the original to learn the form
            if "\n".join(l.rstrip("\n") for l in lines) == ref.rstrip("\n") or True:
                newlines = [l for l in open(f, encoding="utf-8").read().split("\n")]
                if lines and lines[0].endswith("\n"):
                    newlines = open(f, encoding="utf-8").readlines()
                else:
                    t = open(f, encoding="utf-8").read()
                    ot = open(os.path.join(P, "chapters", fname), encoding="utf-8").read()
                    # same splitting as the loader on the original
                    newlines = t.split("\n") if len(lines) == len(ot.split("\n")) else t.rstrip("\n").split("\n")
            out.append((fname, newlines))
            print("override", fname, file=sys.stderr)
        else:
            out.append((fname, lines))
    return out
numbered, labels, p1 = assemble.number(load())
final, cnum, order, p2 = assemble.resolve(numbered, labels)
text = "\n".join(final).rstrip("\n") + "\n"
open(sys.argv[1], "w", encoding="utf-8").write(text)
print(len(labels), p1 + p2)
