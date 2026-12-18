#!/usr/bin/env python3
"""Save a referee's FINDINGS.md from its hand-back, when the referee could not write the file itself.

usage: save_findings.py TASK_OUTPUT_JSONL UNIT_DIR

Reads the agent transcript, takes the input of its last SubagentHandback call (or, failing that, its last
assistant text), and writes the part after a line '=== FINDINGS.md ===' to UNIT_DIR/FINDINGS.md, headed by a note
that the coordinator saved it. If FINDINGS.md already exists it is not overwritten: the hand-back's copy goes to
FINDINGS.handback.md instead. The whole hand-back is also kept as HANDBACK.md. Prints only counts and md5s.
"""
import hashlib
import json
import os
import sys


def last_handback(path):
    text = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                o = json.loads(line)
            except ValueError:
                continue
            m = o.get("message") or {}
            c = m.get("content")
            if m.get("role") != "assistant" or not isinstance(c, list):
                continue
            for x in c:
                if x.get("type") == "tool_use" and x.get("name") == "SubagentHandback":
                    inp = x.get("input") or {}
                    t = next((v for v in inp.values() if isinstance(v, str) and len(v) > 40), None)
                    if t:
                        text = t
                elif x.get("type") == "text" and x.get("text", "").strip():
                    if text is None or "=== FINDINGS.md ===" not in text:
                        text = x["text"]
    return text


def main():
    src, unit = sys.argv[1], sys.argv[2]
    t = last_handback(src)
    if not t:
        sys.exit("no hand-back text found")
    os.makedirs(unit, exist_ok=True)
    with open(os.path.join(unit, "HANDBACK.md"), "w", encoding="utf-8") as f:
        f.write(t if t.endswith("\n") else t + "\n")
    import re
    m = (re.search(r"^[ \t]*(?:={3,}|-{3,})[ \t]*FINDINGS\.md[^\n]*$", t, flags=re.M)
         or re.search(r"^[ \t]*\**FINDINGS\.md(?: content)?\**:?[ \t]*\**[ \t]*$", t, flags=re.M))
    if not m:
        print("no FINDINGS section in the hand-back; HANDBACK.md written (%d lines)" % t.count("\n"))
        return
    body = t[m.end():].strip("\n") + "\n"
    note = "<!-- Saved by the coordinator from the referee's hand-back; the referee's own write of this file was refused. -->\n\n"
    dest = os.path.join(unit, "FINDINGS.md")
    if os.path.exists(dest):
        dest = os.path.join(unit, "FINDINGS.handback.md")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(note + body)
    data = open(dest, "rb").read()
    print("%s: %d lines, md5 %s" % (dest, data.count(b"\n"), hashlib.md5(data).hexdigest()))


if __name__ == "__main__":
    main()
