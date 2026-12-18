#!/usr/bin/env python3
"""Check patches.json of unit RR30 against the chapter as read (read-only): each old occurs exactly once,
the patched lines are at most 120 characters, and the new text carries no backticks or process words."""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters"
patches = json.load(open(os.path.join(here, "..", "patches.json"), encoding="utf-8"))
bad = re.compile(r"`|\b(repair|finding|corrected|correction|now|fixed|erratum)\b", re.I)
ok = True
for p in patches:
    text = open(os.path.join(P, p["file"]), encoding="utf-8").read()
    n = text.count(p["old"])
    new_text = text.replace(p["old"], p["new"], 1)
    start = new_text.find(p["new"])
    # the full lines that contain the new text after the replacement
    a = new_text.rfind("\n", 0, start) + 1
    b = new_text.find("\n", start + len(p["new"]))
    lines = new_text[a:b if b >= 0 else None].split("\n")
    longest = max(len(l) for l in lines)
    style = bad.search(p["new"])
    print(f'{p["id"]}: occurrences {n}, longest patched line {longest}, style {"BAD" if style else "ok"}')
    ok &= n == 1 and longest <= 120 and not style
print("OK" if ok else "FAIL")
sys.exit(0 if ok else 1)
