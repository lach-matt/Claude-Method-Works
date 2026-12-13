import re, os, sys, json
sys.dont_write_bytecode = True
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refcheck_core.py")).read())
out = []
d = P + "/chapters"
for f in sorted(os.listdir(d)):
    if not f.endswith(".md"): continue
    lines = open(os.path.join(d, f), encoding="utf-8").read().split("\n")
    # paragraphs
    paras, cur, cmap = [], [], []
    for i, ln in enumerate(lines, 1):
        if ln.strip() == "" or ln.startswith("#"):
            if cur: paras.append(("".join(cur), cmap)); cur, cmap = [], []
            if ln.startswith("#"): paras.append((ln, [i] * len(ln)))
            continue
        t = ln + " "; cur.append(t); cmap.extend([i] * len(t))
    if cur: paras.append(("".join(cur), cmap))
    for text, cm in paras:
        # mask [[...]] references so they are not seen as literals
        masked = re.sub(r"\[\[[^\]]*\]\]", lambda m: "§" * len(m.group(0)), text)
        for m in REF.finditer(masked):
            why = external(masked, m.start(), m.end())
            out.append(dict(file=f, line=cm[m.start()], text=m.group(0), why=why,
                            ctx=masked[max(0, m.start() - 80):m.end() + 40].replace("§", "")))
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=0)
import collections
print(len(out), collections.Counter(o["why"] for o in out))
