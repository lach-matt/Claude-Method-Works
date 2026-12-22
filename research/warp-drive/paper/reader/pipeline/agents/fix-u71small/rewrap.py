import sys
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-U71-small.md"
s = open(P, encoding="utf-8").read()
FORB = ("+ ", "- ", "* ", "> ", "#", "=", "|")
def wrap(text, width=120):
    words = text.split(" ")
    out, cur = [], ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            out.append(cur); cur = w
    out.append(cur)
    for x in out[1:]:
        assert not x.startswith(FORB), x
    return "\n".join(out)
def rewrap_para(first_line_start, last_line_end):
    global s
    i = s.index(first_line_start); j = s.index(last_line_end, i) + len(last_line_end)
    para = s[i:j]
    assert s.count(first_line_start) == 1
    new = wrap(" ".join(para.split("\n")))
    s = s[:i] + new + s[j:]
# fix e_rows wording first
old = "and with ‖q‖ added in the\nbound by which"
assert s.count(old) == 1
s = s.replace(old, "and with ‖q‖ and |b − b₀| added\nin the bound by which")
# revert the (c)-proof pointer change
old = "(c) is (b) with D′_* ([[rem:uc-small-reading]]): D_♭ + D′_* ="
assert s.count(old) == 1
s = s.replace(old, "(c) is (b) with D′_*: D_♭ + D′_* =")
# rewrap from "‖w − w′‖_j ≤ C_j‖β − β′‖_(j+5), with" to end of (F1)
rewrap_para("‖w − w′‖_j ≤ C_j‖β − β′‖_(j+5), with C_j", "are treated as in the proof of [[prop:uc-dbg]].")
rewrap_para("most 2R_base + 2. The bounds of (i) of [[prop:iii-i8-4-1]] and of (2)", "since 20,183 and k̄_0 + 5 are less than R_base.")
open(P, "w", encoding="utf-8").write(s)
print("ok")
