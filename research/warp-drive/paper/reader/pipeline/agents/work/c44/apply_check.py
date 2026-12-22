import re, sys
W = sys.argv[1]
r36 = open(f"{W}/R36.md", encoding="utf-8").read().split("\n")
# collect indented blocks (4 spaces) between "### minor"/"### nit" headers in Findings section
start = next(i for i,l in enumerate(r36) if l.startswith("## Findings"))
end = next(i for i,l in enumerate(r36) if l.startswith("## What I checked"))
blocks = []
cur = None
for l in r36[start:end]:
    if l.startswith("    "):
        if cur is None:
            cur = []
        cur.append(l[4:])
    else:
        if cur is not None and l.strip() == "":
            # blank line ends block unless next is indented; simple: end
            blocks.append(cur); cur = None
        elif cur is not None:
            blocks.append(cur); cur = None
if cur: blocks.append(cur)
print("blocks", len(blocks))
for b in blocks: print(len(b), b[0][:60])
blocks = [b for b in blocks if not b[0].startswith(" ")]
pairs = [(blocks[i], blocks[i+1]) for i in range(0, len(blocks), 2)]
names = ["minor1 (45)", "minor2 (45)", "nit1 (36)", "nit2 (45)"]
files = {"36": "36-s17-null-infinity", "45": "45-s26-exterior"}
texts = {k: open(f"{W}/{v}.parent.md", encoding="utf-8").read() for k,v in files.items()}
for name,(old,new) in zip(names,pairs):
    ch = "36" if "(36)" in name else "45"
    o = "\n".join(old)+"\n"; n = "\n".join(new)+"\n"
    c = texts[ch].count(o)
    print(name, "old occurs", c)
    texts[ch] = texts[ch].replace(o, n)
for k,v in files.items():
    head = open(f"{W}/{v}.head.md", encoding="utf-8").read()
    print(k, "applied == head:", texts[k] == head)
# chapter 40
r40 = open(f"{W}/R40.md", encoding="utf-8").read()
m = re.search(r"\*\*Replacement for 40:756–758\*\*.*?```\n(.*?)```", r40, re.S)
new40 = m.group(1)
p = open(f"{W}/40.parent.md", encoding="utf-8").read().split("\n")
h = open(f"{W}/40.head.md", encoding="utf-8").read()
# replace parent lines 756-758 (1-based)
print("parent 756-758:"); print("\n".join(p[755:758]))
q = p[:755] + new40.rstrip("\n").split("\n") + p[758:]
print("40 applied == head:", "\n".join(q) == h)
