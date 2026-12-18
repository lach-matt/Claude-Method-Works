"""R2-O check: mechanics of a patch list against the chapter sources.

Usage: python3 -I r2_patch_mechanics.py <chapters dir> <patches.json> [<copy root>]

For every patch: old occurs exactly once in its file; no two patches of a file overlap; every new line is at most
120 characters; the new text contains no file name, program name or code (a crude scan for '.md', '.py', '.json',
backticks, 'python', 'def ', 'import '); every [[label]] in the new text is defined somewhere in the chapters
({#label}). If a copy root is given, the patches are applied to <copy root>/chapters (which must be a copy), and the
patched files are written there.
Negative controls (--selftest): a patch whose old is absent, one whose old occurs twice, a 121-character line and an
unresolved label are each reported.
"""
import json, os, re, sys

REF = re.compile(r"\[\[([a-zA-Z]+:[^\]]+)\]\]")
DEF = re.compile(r"\{#([a-zA-Z]+:[a-z0-9_\-]+)\}")
BAD = [".md", ".py", ".json", "`", "python", "def ", "import "]


def labels(chdir):
    out = set()
    for f in os.listdir(chdir):
        if f.endswith(".md"):
            out |= set(DEF.findall(open(os.path.join(chdir, f), encoding="utf-8").read()))
    return out


def check(chdir, patches, labs):
    problems = []
    spans = {}
    for p in patches:
        text = open(os.path.join(chdir, p["file"]), encoding="utf-8").read()
        n = text.count(p["old"])
        if n != 1:
            problems.append("%s: old occurs %d times" % (p["id"], n))
            continue
        i = text.index(p["old"])
        spans.setdefault(p["file"], []).append((i, i + len(p["old"]), p["id"]))
        for ln in p["new"].split("\n"):
            if len(ln) > 120:
                problems.append("%s: line of %d characters: %s" % (p["id"], len(ln), ln[:60]))
        for b in BAD:
            if b in p["new"]:
                problems.append("%s: new text contains %r" % (p["id"], b))
        for r in REF.findall(p["new"]):
            if r not in labs:
                problems.append("%s: unresolved [[%s]]" % (p["id"], r))
    for f, sp in spans.items():
        sp.sort()
        for (a0, a1, i0), (b0, b1, i1) in zip(sp, sp[1:]):
            if b0 < a1:
                problems.append("%s and %s overlap in %s" % (i0, i1, f))
    return problems


def apply(chdir, patches):
    byfile = {}
    for p in patches:
        byfile.setdefault(p["file"], []).append(p)
    for f, ps in byfile.items():
        path = os.path.join(chdir, f)
        text = open(path, encoding="utf-8").read()
        for p in ps:
            assert text.count(p["old"]) == 1, p["id"]
            text = text.replace(p["old"], p["new"])
        open(path, "w", encoding="utf-8").write(text)


def selftest(chdir, labs):
    f = "45-s26-exterior.md"
    bad = [{"id": "neg-absent", "file": f, "old": "this text is not in the chapter", "new": "x"},
           {"id": "neg-twice", "file": f, "old": "[[prop:iv-3-1]]", "new": "x"},
           {"id": "neg-long", "file": f, "old": "Fix c ∈ (0, ½] so small that", "new": "y" * 121},
           {"id": "neg-label", "file": f, "old": "Fix c ∈ (0, ½] so small that", "new": "[[lem:no-such-label]]"}]
    probs = check(chdir, bad, labs)
    want = ["neg-absent", "neg-twice", "neg-long", "neg-label"]
    ok = all(any(w in p for p in probs) for w in want)
    print("selftest: each negative control reported:", ok)
    return ok


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    chdir, pfile = a[0], a[1]
    labs = labels(chdir)
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest(chdir, labs) else 1)
    patches = json.load(open(pfile, encoding="utf-8"))
    probs = check(chdir, patches, labs)
    for p in probs:
        print("PROBLEM:", p)
    print("patches %d, problems %d" % (len(patches), len(probs)))
    if len(a) > 2 and not probs:
        root = a[2]
        P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
        assert os.path.realpath(root) != os.path.realpath(P), "never patch P itself"
        apply(os.path.join(root, "chapters"), patches)
        print("applied to", os.path.join(root, "chapters"))
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
