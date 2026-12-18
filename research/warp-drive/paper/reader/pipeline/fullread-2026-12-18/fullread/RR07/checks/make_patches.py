"""Writes ../patches.json and checks each old occurs exactly once and new lines are <= 120 characters."""
import json, os, sys
F = "23-s04-compactified.md"
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/" + F
patches = [
    {"id": "RR07-M1a", "file": F,
     "old": "smooth hypersurface in M. Then Ω has property (D) for every variable order 𝗌.",
     "new": "smooth hypersurface in M, Ω lying locally on one side of it. Then Ω has property (D) for every variable\norder 𝗌."},
    {"id": "RR07-M1b", "file": F,
     "old": "with a compact smooth boundary, [[lem:ii-a-7-d]])",
     "new": "on one side of a compact smooth boundary, [[lem:ii-a-7-d]])"},
    {"id": "RR07-n1", "file": F,
     "old": "in the coordinates (t_*, r), which equals (1 − ρ_K)t∂_t.",
     "new": "in the coordinates (t_*, r), which equals\n(1 − ρ_K)t∂_t near K⁺ and (1 + ρ_K)t∂_t near K⁻."},
    {"id": "RR07-n2", "file": F,
     "old": "(ρ_tf ∼ ς there, and ρ_zf/ρ_tf is the ztf weight)",
     "new": "(ρ_tf ρ_zf ∼ ς, and ρ_zf is the ztf weight)"},
]
text = open(P, encoding="utf-8").read()
bad = False
for p in patches:
    c = text.count(p["old"])
    # length of the resulting lines
    i = text.index(p["old"])
    ls = text.rfind("\n", 0, i) + 1
    le = text.find("\n", i + len(p["old"]))
    seg = text[ls:i] + p["new"] + text[i + len(p["old"]):le]
    mx = max(len(s) for s in seg.split("\n"))
    print(p["id"], "count", c, "max new line length", mx)
    bad |= (c != 1) or mx > 120
json.dump(patches, open(os.path.join(os.path.dirname(__file__), "..", "patches.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("FAIL" if bad else "ALL OK")
sys.exit(1 if bad else 0)
