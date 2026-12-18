"""Write RR21/patches.json and check every patch against the chapter without changing it.

Each old string must occur exactly once in the chapter; every line of each new string must be
at most 120 characters. Run: python3 make_patches.py
"""
import json, os, sys

CH = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/34-s15-linearised.md"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "patches.json")
REL = CH

patches = [
    {"id": "RR21-n1", "file": REL,
     "old": "mass times the centre of mass, in the normalisations used.",
     "new": "mass times the centre of mass, with L normalised as here; in the normalisation 2L of [Hin26] they are twice these."},
    {"id": "RR21-n2", "file": REL,
     "old": ("(at z = 0 the first and third pairs\n"
             "would meet, which is why z > 0 is assumed). "),
     "new": ("(at z = 0, 2 − ι^Υ_(sl,l+2)\n"
             "would meet −l and 1 + ι^Υ_(sl,l+1) would meet l + 2, which is why z > 0 is assumed).\n")},
    {"id": "RR21-n3", "file": REL,
     "old": ("2, the threshold s > 5/2 of [Hin26, footnote\n"
             "78], is its value without the damping (γ_C = 0). "),
     "new": ("2 is its value without the\n"
             "damping (γ_C = 0), which gives the s > 5/2 of [Hin26, footnote 78], stated there for γ_(Υ,H) = 0.\n")},
    {"id": "RR21-n3", "file": REL,
     "old": ("(b) The threshold s > 5/2 of [Hin26, footnote 78] is that of the operator without constraint damping;\n"
             "[[lem:iii-f2-1-1]] gives the threshold with it. "),
     "new": ("(b) [Hin26, footnote 78] takes s > 5/2, stated there for γ_(Υ,H) = 0; here this is the threshold\n"
             "without constraint damping, and [[lem:iii-f2-1-1]] gives the lower threshold with it.\n")},
]

text = open(CH, encoding="utf-8").read()
ok = True
for p in patches:
    n = text.count(p["old"])
    # length of each new line once spliced into the file (prefix of the first line, suffix of the last)
    i = text.find(p["old"])
    pre = text[text.rfind("\n", 0, i) + 1:i]
    j = i + len(p["old"])
    k = text.find("\n", j)
    post = text[j:k if k >= 0 else len(text)]
    spliced = (pre + p["new"] + post).split("\n")
    longest = max(len(s) for s in spliced)
    good = n == 1 and longest <= 120
    ok &= good
    print(f"{p['id']}: occurrences={n} longest spliced line={longest} {'PASS' if good else 'FAIL'}")
    for s in spliced:
        print(f"   [{len(s):3d}] {s}")
json.dump(patches, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", os.path.abspath(OUT))
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
