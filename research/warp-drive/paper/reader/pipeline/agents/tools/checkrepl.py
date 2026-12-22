import sys, re
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble
numbered, labels, p1 = assemble.number(assemble.load())
for ln in open(sys.argv[1], encoding="utf-8").read().split("\n"):
    if ln.startswith("==="):
        print(ln); continue
    r = assemble.REF_RX.sub(lambda mm: labels.get(mm.group(1)+":"+mm.group(2), "??"), ln)
    flag = ""
    if len(ln) > 121 or len(r) > 121: flag += " TOO-LONG"
    if re.match(r"(\+ |- |\* |> |#|=|\|)", ln): flag += " BAD-START"
    if "\\" in ln or "??" in r: flag += " BAD"
    print(len(ln), len(r), flag)
