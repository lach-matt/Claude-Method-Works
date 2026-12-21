"""Replay tampering across the three commands that accept --verify-trace."""
import json, subprocess, sys, copy, tempfile
from pathlib import Path
ROOT = __import__("os").environ.get("AUDIT_ROOT", "/tmp/claude-0/s/274122499401/scratchpad/waud")
ENV = {"PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"}
def run(args):
    r = subprocess.run([sys.executable, "-m", *args], cwd=ROOT, capture_output=True, text=True, env=ENV)
    return r.returncode, r.stdout
CMDS = {
    "binding": (["computational.cypher_binding", "--periodic", "allowed", "--candidate", "1", "2", "0"], 3),
    "periodic-cell": (["computational.cypher", "--periodic-cell", "1", "3", "2"], 0),
    "preflight": (["computational.question_preflight", "--sample"], 3),
}
def mutations(doc):
    yield "unchanged", doc, True
    yield "keys reordered", dict(reversed(list(doc.items()))), True
    m = copy.deepcopy(doc); m["binary"] = True; yield "binary set true", m, False
    m = copy.deepcopy(doc); m["binary"] = False; yield "binary set false", m, False
    m = copy.deepcopy(doc); m["decision"] = "CONDITIONAL"; yield "decision changed", m, False
    m = copy.deepcopy(doc); m["extra"] = 1; yield "key added", m, False
    m = copy.deepcopy(doc); m.pop(sorted(m)[0]); yield "key removed", m, False
    m = copy.deepcopy(doc); m["reason"] = m.get("reason", "") + " "; yield "reason padded", m, False
    m = copy.deepcopy(doc)
    if "candidate" in m: m["candidate"] = [float(x) for x in m["candidate"]]; yield "candidate ints as floats", m, False
    m = copy.deepcopy(doc)
    if "question" in m and "candidate" in m["question"]:
        m["question"]["candidate"] = [float(x) for x in m["question"]["candidate"]]; yield "question candidate as floats", m, False
    if "question" in m and "facts" in m["question"]:
        m["question"]["facts"]["affine"] = 1; yield "fact true as 1", m, False
out = {}
for name, (args, ok_code) in CMDS.items():
    code, text = run(args)
    doc = json.loads(text)
    res = {"fresh_exit": code}
    with tempfile.TemporaryDirectory() as tmp:
        for label, m, should_match in mutations(doc):
            p = Path(tmp) / "t.json"
            p.write_text(json.dumps(m, indent=3), encoding="utf-8")
            c, t = run(args + ["--verify-trace", str(p)])
            accepted = c == ok_code
            res[label] = {"exit": c, "accepted": accepted, "expected_accept": should_match,
                          "ok": accepted == should_match}
        p = Path(tmp) / "dup.json"
        p.write_text(text.replace("{", '{"binary": true, ', 1), encoding="utf-8")
        c, t = run(args + ["--verify-trace", str(p)])
        res["duplicate binary key"] = {"exit": c, "accepted": c == ok_code, "expected_accept": False,
                                       "ok": c != ok_code}
    out[name] = res
print(json.dumps(out, indent=1))
