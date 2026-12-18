import re, json, shutil, subprocess, sys, os, importlib.util
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/"
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/"
g = open(R + "proofs/P-G24b.md", encoding="utf-8").read().split("\n")
pairs = {}; cur=None; i=0
def fence_at(k):
    while g[k] != "```text": k += 1
    j = k + 1
    while g[j] != "```": j += 1
    return "\n".join(g[k+1:j]), j
while i < len(g):
    m = re.match(r"^### (T\d+)\.", g[i])
    if m: cur = m.group(1)
    if g[i].startswith("Old (") and g[i+2] == "```text":
        o, j = fence_at(i+2); k = j+1
        while not (g[k].startswith("New") or g[k].startswith("###")): k += 1
        if g[k].startswith("New"):
            n, j2 = fence_at(k); pairs[cur] = (o, n); i = j2
        else: i = j
    if g[i].startswith("Variant A of T41"):
        o, j = fence_at(i); k = j+1
        while not g[k].startswith("New"): k += 1
        n, j2 = fence_at(k); pairs["T41A"] = (o, n); i = j2
    i += 1
M2 = S + "merge2/"
if os.path.exists(M2): shutil.rmtree(M2)
shutil.copytree(S + "merge", M2)
p = M2 + "chapters/33-s14-constraint-damping.md"
t = open(p, encoding="utf-8").read()
bad = []
for k, (o, n) in pairs.items():
    if k == "T41": continue
    c = t.count(o)
    if c != 1: bad.append((k, c)); continue
    t = t.replace(o, n)
open(p, "w", encoding="utf-8").write(t)
print("pairs", len(pairs), "not applied", bad)
for a in (["lint.py", "--chapters"], ["assemble.py", "--check"]):
    r = subprocess.run([sys.executable, "-I"] + a, cwd=M2, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip().split("\n")[-1])
spec = importlib.util.spec_from_file_location("asm", M2 + "assemble.py")
asm = importlib.util.module_from_spec(spec); spec.loader.exec_module(asm)
numbered, labels, p1 = asm.number(asm.load())
final, cnum, order, p2 = asm.resolve(numbered, labels)
idx=0; long_=[]
for fname, lines in numbered:
    for ln in lines:
        r = final[idx]; idx += 1
        if len(ln) > 121 or len(r) > 121: long_.append((fname, len(ln), len(r)))
print("lines over 121 in any chapter (raw or resolved):", long_[:5], len(long_))
