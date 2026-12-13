import os, re, sys
D = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters"
files = sorted(f for f in os.listdir(D) if f.endswith(".md"))
args = sys.argv[1:]
after = 25
if args and args[0].startswith("-A"):
    after = int(args[0][2:]); args = args[1:]
for lab in args:
    pat = "{#" + lab + "}"
    found = False
    for f in files:
        L = open(os.path.join(D, f), encoding="utf-8").read().split("\n")
        for i, ln in enumerate(L):
            if pat in ln:
                found = True
                print("=== %s  %s:%d" % (lab, f, i + 1))
                for j in range(max(0, i - 1), min(len(L), i + after)):
                    print("%5d  %s" % (j + 1, L[j]))
    if not found:
        print("=== %s NOT FOUND" % lab)
