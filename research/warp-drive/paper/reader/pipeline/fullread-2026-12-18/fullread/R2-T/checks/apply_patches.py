"""Apply patch files ({id, file, old, new} lists) to a copy of the paper sources.
Usage: python3 apply_patches.py <copy-root> <patches.json> [<patches.json> ...]
Each old must occur exactly once in the file as it stands when the patch is applied; new lines <= 120 characters."""
import json, os, sys

root = sys.argv[1]
for pf in sys.argv[2:]:
    for p in json.load(open(pf, encoding="utf-8")):
        name = p["file"]
        if not name.startswith("chapters/"):
            name = os.path.join("chapters", name)
        path = os.path.join(root, name)
        t = open(path, encoding="utf-8").read()
        c = t.count(p["old"])
        assert c == 1, (p["id"], c)
        t = t.replace(p["old"], p["new"])
        i = t.find(p["new"])
        a = t.rfind("\n", 0, i) + 1
        b = t.find("\n", i + len(p["new"]))
        for line in t[a:b].split("\n"):
            assert len(line) <= 120, (p["id"], len(line), line)
        open(path, "w", encoding="utf-8").write(t)
        print("applied", p["id"], "to", name, "max line", max(len(x) for x in t[a:b].split("\n")))
