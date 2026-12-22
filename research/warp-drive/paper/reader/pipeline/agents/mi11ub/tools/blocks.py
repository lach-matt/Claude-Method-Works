#!/usr/bin/env python3
"""Extract the old/new placement blocks of P-I11, P-UB1, P-UB2 and the J1-J3 texts of R-P-I11.

Each block: (source, name, target chapter file, start line of old fence, old lines, new lines, stated counts).
"""
import re, sys, json, os

READER = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"


def fenced(lines):
    """Yield (kind, start_index, body_lines, end_index) for ```old / ```new fences."""
    i = 0
    while i < len(lines):
        m = re.match(r"^```(old|new)\s*$", lines[i])
        if m:
            j = i + 1
            while lines[j] != "```":
                j += 1
            yield m.group(1), i, lines[i + 1:j], j
            i = j + 1
        else:
            i += 1


def parse(path, src, lo=0, hi=None, file_rx=None, name_rx=None):
    lines = open(path, encoding="utf-8").read().split("\n")
    hi = len(lines) if hi is None else hi
    sub = lines[lo:hi]
    blocks = []
    pending = None
    prev_end = 0
    for kind, s, body, e in fenced(sub):
        if kind == "old":
            header = "\n".join(sub[prev_end:s])
            fm = re.findall(file_rx, header)
            nm = re.findall(name_rx, header)
            if not fm or not nm:
                raise SystemExit("%s: no file/name before old fence at %d" % (path, lo + s + 1))
            pending = dict(src=src, name=nm[-1], file=fm[-1], old_line=lo + s + 2, old=body, header=header)
        else:
            if pending is None:
                raise SystemExit("%s: new without old at %d" % (path, lo + s + 1))
            pending["new"] = pending_new = body
            pending["new_line"] = lo + s + 2
            between = "\n".join(sub[prev_end:s])
            pending["between"] = between
            blocks.append(pending)
            pending = None
        prev_end = e + 1
    return blocks


def all_blocks():
    out = []
    # P-I11: items in section 3 (lines 146-551)
    p = os.path.join(READER, "proofs/P-I11.md")
    out += parse(p, "P-I11", 145, 551, r"chapters/([0-9a-z\-]+\.md)", r"\*Item (\d+a?)\.")
    # P-UB1: section 5 (lines 168-2793)
    p = os.path.join(READER, "proofs/P-UB1.md")
    out += parse(p, "P-UB1", 167, 2793, r"(\d\d-[0-9a-z\-]+\.md) lines", r"(?m)^### (T\d+)\.")
    # P-UB2: section 5 (lines 246-1666)
    p = os.path.join(READER, "proofs/P-UB2.md")
    out += parse(p, "P-UB2", 245, 1666, r"(\d\d-[0-9a-z\-]+\.md) lines", r"(?m)^### ([MOL]\d+[a-e]?)\.")
    # J1-J3: R-P-I11 Confirmation (lines 383-434)
    p = os.path.join(READER, "notes/reviews/R-P-I11.md")
    js = parse(p, "J", 382, 434, r"(\(71):", r"\*(J\d) \(")
    for b in js:
        b["file"] = "71-explicit-constants.md"
    out += js
    return out


if __name__ == "__main__":
    bl = all_blocks()
    for b in bl:
        print("%-6s %-5s %-28s old@%-5d %3d -> %3d" % (b["src"], b["name"], b["file"], b["old_line"], len(b["old"]),
                                                       len(b["new"])))
    print(len(bl))
    json.dump(bl, open(sys.argv[1], "w"), ensure_ascii=False, indent=0) if len(sys.argv) > 1 else None
