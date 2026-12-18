import sys, re, subprocess
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble
chs = assemble.load()
numbered, labels, p1 = assemble.number(chs)
REF = assemble.REF_RX
targets = {"40-s21-parameters.md", "41-s22-kerr-face.md", "44-s25-base-points.md"}
# changed line numbers from git diff
changed = {}
diff = subprocess.run(["git", "-C", "/home/user/Claude-Method-Works", "diff", "-U0", "14817ece~1", "HEAD", "--",
                       "research/warp-drive/paper/reader/chapters/"], capture_output=True, text=True).stdout
cur = None
for ln in diff.split("\n"):
    m = re.match(r"\+\+\+ b/.*/chapters/(.*)", ln)
    if m: cur = m.group(1); changed.setdefault(cur, set()); continue
    m = re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", ln)
    if m and cur:
        s = int(m.group(1)); n = int(m.group(2) or 1)
        changed[cur].update(range(s, s + n))
bad = 0
for (fname, src), (_, num) in zip(chs, numbered):
    if fname not in targets: continue
    for i, (s, n) in enumerate(zip(src, num), 1):
        r = REF.sub(lambda mm: labels.get(mm.group(1)+":"+mm.group(2), "??"), n)
        flags = []
        if len(s) > 121: flags.append("src %d" % len(s))
        if len(r) > 121: flags.append("res %d" % len(r))
        if "\\" in s: flags.append("backslash")
        if i in changed.get(fname, ()):
            if i > 1 and src[i-2].strip() and not s.startswith("    ") and re.match(r"(\+ |- |\* |> |#|=|\|)", s) and not src[i-2].startswith("    "):
                flags.append("wrapped-start")
        if flags and (i in changed.get(fname, ()) or "res" in " ".join(flags)):
            bad += 1
            print(fname, i, flags, ("CHANGED" if i in changed.get(fname, ()) else ""))
print("changed lines:", {k: len(v) for k, v in changed.items()}, "flagged:", bad)
