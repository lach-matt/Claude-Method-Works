import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items import wrap

HERE = os.path.dirname(os.path.abspath(__file__))
out = json.load(open(os.path.join(HERE, "items.json"), encoding="utf-8"))
tpl = open(os.path.join(HERE, "template.md"), encoding="utf-8").read()

CHKEY = {"chapters/41-s22-kerr-face.md": "[[ch:s22]]", "chapters/42-s23-augmentation.md": "[[ch:s23]]",
         "chapters/43-s24-tame.md": "[[ch:s24]]"}

pl = ["#### 3. Placement (chapter text)", "",
      "Each item names the place, then gives the old text and the new text as whole lines of the chapter source, in",
      "fenced blocks marked old and new (the fences are not part of the text). The old lines are those of HEAD; the",
      "new lines replace them in the same place. The items of one chapter are applied from the bottom up, or by",
      "matching the old text, which occurs exactly once.", ""]
for it in out:
    n = len(it["old"])
    m = len(it["new"])
    lines = "line %d" % it["first"] if it["first"] == it["last"] else "lines %d–%d" % (it["first"], it["last"])
    pl += wrap("*Item %s. %s, %s (%s:%s).* Old, the %s:" % (
        it["n"], CHKEY[it["ch"]], it["place"], it["ch"], lines.split(" ", 1)[1],
        "line" if n == 1 else "%d lines" % n))
    pl.append("")
    pl.append("```old")
    pl += it["old"]
    pl.append("```")
    pl.append("")
    extra = ""
    if it["n"] == 7:
        extra = " It defines the new label lem:s22-c-roots."
    pl += wrap("New, the %s.%s" % ("line" if m == 1 else "%d lines" % m, extra))
    pl.append("")
    pl.append("```new")
    pl += it["new"]
    pl.append("```")
    pl.append("")
placement = "\n".join(pl).rstrip("\n")

table = open(os.path.join(HERE, "table.md"), encoding="utf-8").read().rstrip("\n")
ch71 = open(os.path.join(HERE, "ch71.md"), encoding="utf-8").read().rstrip("\n")
scratch = open(os.path.join(HERE, "scratch.md"), encoding="utf-8").read().rstrip("\n")

text = tpl.replace("{{PLACEMENT}}", placement).replace("{{TABLE}}", table).replace("{{CH71}}", ch71)
text = text.replace("{{SCRATCH}}", scratch)
import subprocess
HEAD = subprocess.run(["git", "rev-parse", "--short=8", "HEAD"], cwd="/home/user/Claude-Method-Works/research/warp-drive/paper/reader", capture_output=True, text=True).stdout.strip()
text = text.replace("{{HEAD}}", HEAD)
lines = text.split("\n")
lab = [i + 1 for i, ln in enumerate(lines) if "{#lem:s22-c-roots}" in ln]
assert len(lab) == 1, lab
N = lab[0]
xrow = ("lem:s22-c-roots\tpaper/reader/proofs/P-I11.md@PENDING:%d\tP-I11, Lemma (Roots from box^C below 2)\tnew: "
        "four real roots of L_b(0) in (1, 2) from box^C at gamma_C >= 10^6 (types s0, s1 twice, s2); they lie in Z "
        "and in the window of the level-0 zero energy solve" % N)
text = text.replace("{{XROW}}", xrow)
open(os.path.join(HERE, "P-I11.md"), "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
bad = [(i + 1, len(ln)) for i, ln in enumerate(text.split("\n")) if len(ln) > 121 and "\t" not in ln]
print("label line", N, "lines", len(text.split("\n")), "too long:", bad[:20])
