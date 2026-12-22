import sys, json, os, shutil, subprocess, re, importlib.util
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/"
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/"
M = S + "merge/"
if os.path.exists(M):
    shutil.rmtree(M)
os.makedirs(M)
for d in ("chapters", "crosswalk"):
    shutil.copytree(R + d, M + d)
for f in ("assemble.py", "lint.py", "OUTLINE.md"):
    shutil.copy(R + f, M + f)


def run(*a):
    p = subprocess.run([sys.executable, "-I"] + list(a), cwd=M, capture_output=True, text=True)
    return (p.stdout + p.stderr).strip()


print("BEFORE lint:", run("lint.py", "--chapters").split("\n")[-1])
print("BEFORE assemble:", run("assemble.py", "--check").split("\n")[-1])

NEW = json.load(open(S + "new.json", encoding="utf-8"))
part1 = open(S + "part1.md", encoding="utf-8").read().rstrip("\n").split("\n")
NEW["C33-4"] = ["33", 1396, 1395, part1 + [""]]
files = {"33": "33-s14-constraint-damping.md", "95": "95-standard-results.md", "23": "23-s04-compactified.md",
         "98": "98-references.md"}
apply23 = "--with-c23" in sys.argv
for ch, fn in files.items():
    p = M + "chapters/" + fn
    L = open(p, encoding="utf-8").read().split("\n")
    eds = sorted([v for k, v in NEW.items() if v[0] == ch], key=lambda v: -v[1])
    for (c, a, b, nl) in eds:
        L[a - 1:b] = nl
    open(p, "w", encoding="utf-8").write("\n".join(L))

# crosswalk
cw = M + "crosswalk/33-s14-constraint-damping.tsv"
rows = open(cw, encoding="utf-8").read().split("\n")
txt = open(S + "P-G1.new.md", encoding="utf-8").read()
block = txt.split("## Crosswalk rows (chapter 33)")[1]
fences = re.findall(r"```text\n(.*?)\n```", block, re.S)
newrows = fences[0].split("\n")
notes = [l.split("\t", 1) for l in fences[1].split("\n")]
rows = [r for r in rows if not r.startswith("prop:np-10-65-a\t")]
i = [k for k, r in enumerate(rows) if r.startswith("lem:iv5-0-5\t")][0]
rows[i + 1:i + 1] = [r.replace("@PIN", "@0000000") for r in newrows]
for lab, note in notes:
    j = [k for k, r in enumerate(rows) if r.startswith(lab + "\t")]
    assert len(j) == 1, lab
    parts = rows[j[0]].split("\t")
    while len(parts) < 4:
        parts.append("")
    parts[3] = (parts[3] + "; " + note) if parts[3] else note
    rows[j[0]] = "\t".join(parts)
open(cw, "w", encoding="utf-8").write("\n".join(rows))

print("AFTER lint:", run("lint.py", "--chapters"))
print("AFTER assemble:", run("assemble.py", "--check").split("\n")[-1])

# resolved line lengths
spec = importlib.util.spec_from_file_location("asm", M + "assemble.py")
asm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(asm)
chs = asm.load()
numbered, labels, p1 = asm.number(chs)
final, cnum, order, p2 = asm.resolve(numbered, labels)
# map final lines back to files
idx = 0
long_ = []
for fname, lines in numbered:
    for ln in lines:
        res = final[idx]
        idx += 1
        if fname in files.values() and (len(res) > 121):
            long_.append((fname, len(res), res[:80]))
raw_long = []
starts = []
for ch, fn in files.items():
    for n, ln in enumerate(open(M + "chapters/" + fn, encoding="utf-8").read().split("\n"), 1):
        if len(ln) > 121:
            raw_long.append((fn, n, len(ln)))
print("resolved >121 in the four chapters:", long_)
print("raw >121 in the four chapters:", raw_long)
# label check in crosswalk order
labs33 = re.findall(r"\{#((?:sec|def|lem|prop|eq|thm|rem|cor|ch):[a-z0-9\-]+)\}",
                    open(M + "chapters/" + files["33"], encoding="utf-8").read())
cwl = [r.split("\t")[0] for r in open(cw, encoding="utf-8").read().split("\n")[1:] if r.strip()]
print("crosswalk rows", len(cwl), "labels", len(labs33), "same order:", cwl == labs33)
if cwl != labs33:
    for k, (a, b) in enumerate(zip(cwl, labs33)):
        if a != b:
            print("first difference at", k, a, b)
            break
