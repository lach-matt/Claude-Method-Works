import sys, os, re
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble as A
chs = A.load()
numbered, labels, probs = A.number(chs)
targets = sys.argv[1:]
FORB = ("+ ", "- ", "* ", "> ", "#", "=", "|")
for (fname, src), (_, num) in zip(chs, numbered):
    if not any(fname.startswith(t) for t in targets):
        continue
    bad = 0
    for i, (s, n) in enumerate(zip(src, num), 1):
        r = A.REF_RX.sub(lambda mm: labels.get(mm.group(1)+":"+mm.group(2), "??"), n)
        if len(s) > 121 or len(r) > 121:
            print(fname, i, "LEN", len(s), len(r)); bad += 1
        if "\\" in s:
            print(fname, i, "BACKSLASH"); bad += 1
    print(fname, "lines", len(src), "problems", bad, "max src", max(len(x) for x in src))
