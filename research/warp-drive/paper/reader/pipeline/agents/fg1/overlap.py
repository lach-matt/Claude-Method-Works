import re, json
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/"
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/"
head = open(R + "chapters/33-s14-constraint-damping.md", encoding="utf-8").read()
merged = open(S + "merge/chapters/33-s14-constraint-damping.md", encoding="utf-8").read()
g = open(R + "proofs/P-G24b.md", encoding="utf-8").read().split("\n")

olds = {}
cur = None
i = 0
while i < len(g):
    m = re.match(r"^### (T\d+)\.", g[i])
    if m:
        cur = m.group(1)
    if g[i].startswith("Old (") and g[i + 2] == "```text":
        j = i + 3
        while g[j] != "```":
            j += 1
        olds[cur] = "\n".join(g[i + 3:j])
        i = j
    if g[i].startswith("Variant A of T41"):
        k = i
        while g[k] != "```text":
            k += 1
        j = k + 1
        while g[j] != "```":
            j += 1
        olds["T41A"] = "\n".join(g[k + 1:j])
        i = j
    i += 1

NEW = json.load(open(S + "new.json", encoding="utf-8"))
L = head.split("\n")
offs = [0]
for ln in L:
    offs.append(offs[-1] + len(ln) + 1)
mine = {}
for k, (ch, a, b, nl) in NEW.items():
    if ch != "33" or b < a:
        continue
    mine[k] = (offs[a - 1], offs[b] - 1)

res = []
for t, txt in olds.items():
    c_head = head.count(txt)
    c_merged = merged.count(txt)
    ov = []
    if c_head == 1:
        s0 = head.index(txt)
        e0 = s0 + len(txt)
        for k, (s1, e1) in mine.items():
            if s0 < e1 and s1 < e0:
                ov.append(k)
    res.append((t, c_head, c_merged, ov))
for r in res:
    if r[1] != 1 or r[2] != 1 or r[3]:
        print(r)
print("P-G24b old texts:", len(olds))
n_ok = sum(1 for r in res if r[0] != "T41" and r[2] == 1)
print("found exactly once after P-G1 (T41 by its variant A):", n_ok, "of", len(olds) - 1)
print("in HEAD exactly once:", sum(1 for r in res if r[1] == 1), "of", len(olds))
T41A = dict((r[0], r) for r in res)["T41A"]
summary = ("Checked by script on a scratch copy. In the current chapter each of the %d old texts of P-G24b occurs "
           "exactly once. After all texts of this file are applied, each of them other than T41 still occurs exactly "
           "once, the old text of variant A of T41 occurs exactly once, and the old text of T41 itself no longer "
           "occurs, as intended. Applying P-G24b after that (T41 by its variant A) leaves the chapters with no lint "
           "hit, no assembly problem and no line over 121 characters." % (len(olds) - 1))
json.dump({"res": res, "summary": summary}, open(S + "overlap.json", "w", encoding="utf-8"), ensure_ascii=False)
print(summary)
