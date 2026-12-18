#!/usr/bin/env python3
"""R2-J: build RR19's final patch set from the referee's patches.json, replacing RR19-m2 and RR19-m4c,
check every patch mechanically, and apply the set to a copy of the chapters.
Usage: python3 final_patches.py REFEREE_JSON CHAPTER_DIR OUTLINE OUT_JSON COPY_CHAPTER_DIR
Checks per patch: old occurs exactly once in the chapter as read; every new line <= 120 characters;
no new or resulting line starts with a lint wrap marker (+ , * , > , #, =, |) or a list marker (- , 1. );
no file names, backticks or backslashes; every [[kind:key]] in new resolves to a {#kind:key} in the chapters
or a key in OUTLINE.md. Exits 1 on any failure. A negative control injects the referee's m4c and must fail."""
import json, os, re, sys

ref_json, chdir, outline, out_json, copy_dir = sys.argv[1:6]
F = "33-s14-constraint-damping.md"
ref = json.load(open(ref_json, encoding="utf-8"))
byid = {p["id"]: p for p in ref}

M2_NEW = (
    "(2) Replace P_h* by 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) = −L_h* + J + iQ, and take a = ρ_K^(α_K)ψχ_K(𝔛ρ_K)χ_0(𝔛|ζ|).\n"
    "As 1 − iCρ_sf⁻²L_h stands on the right of P_h*, the argument is run for Zω, where Z, with Schwartz kernel in K × K,\n"
    "inverts 1 − iCρ_sf⁻²L_h microlocally near o, where it is elliptic. Then, each up to h^N‖χω‖_(ρ_K^(−α_K)H^(−N)_(3b,h)):\n"
    "B̃_0𝓛_h*Zω = iB̃_0P_h*ω; near o, B_0ω = B_0(1 − iCρ_sf⁻²L_h)Zω, whose norm [[prop:np-10-65-a]] (e) bounds by that\n"
    "of the quantisation of b_0 applied to Zω; and the quantisation of e applied to Zω is bounded by ‖Eω‖. Away from o,\n"
    "[[prop:iv5-1-2]] applies to ω. The same reduction is made wherever 𝓛_h* is paired below. As J and Q are\n"
    "self-adjoint and Im(−L_h*) = Im L_h = hS, the pairing is")
M4C_NEW = (
    "(vii) [[prop:iv5-2-1]] (2) at r_c, with its δ less than 1/(3t_2) for the t_2 of (iv) and of (vi); its E\n"
    "at |r − r_c| ∈ [55/50, 60/50]r_c e^(1/2)/v, ρ_K ≤ 3δ, is covered by (iv) and (vi).")

final = []
for p in ref:
    q = dict(p)
    if q["id"] == "RR19-m2":
        q["new"] = M2_NEW
    if q["id"] == "RR19-m4c":
        q["new"] = M4C_NEW
    final.append(q)

files = sorted(f for f in os.listdir(chdir) if f.endswith(".md"))
alltext = "".join(open(os.path.join(chdir, f), encoding="utf-8").read() for f in files)
defined = set(re.findall(r"\{#([a-z]+:[a-z0-9][a-z0-9\-]*)\}", alltext))
otext = open(outline, encoding="utf-8").read()
WRAP = re.compile(r"^(\+ |\* |> |#|=|\||- |\d+[.)] )")
BAD = [(re.compile(r"[A-Za-z0-9_\-]+\.(py|md|tsv|csv|json|out|txt|sh|mjs|html|pdf|tgz|zip)\b"), "file name"),
       (re.compile(r"`"), "backtick"), (re.compile(r"\\"), "backslash")]


def check(pset, text, label):
    ok = True
    cur = text
    for p in pset:
        n = text.count(p["old"])
        if n != 1:
            print(label, p["id"], "old occurs", n, "times"); ok = False
        if cur.count(p["old"]) != 1:
            print(label, p["id"], "old not unique after earlier patches"); ok = False
        cur = cur.replace(p["old"], p["new"], 1)
        for k, ln in enumerate(p["new"].split("\n")):
            if len(ln) > 120:
                print(label, p["id"], "new line", k, "length", len(ln)); ok = False
            if k > 0 and WRAP.match(ln):
                print(label, p["id"], "new line", k, "starts with a marker:", ln[:40]); ok = False
        for rx, why in BAD:
            if rx.search(p["new"]):
                print(label, p["id"], "contains", why); ok = False
        for r in re.findall(r"\[\[([a-z]+:[a-z0-9][a-z0-9_\-]*)\]\]", p["new"]):
            if r not in defined and r.split(":", 1)[1] not in otext:
                print(label, p["id"], "unresolved", r); ok = False
    old_lines = set(text.split("\n"))
    lines = cur.split("\n")
    for i, ln in enumerate(lines):
        if ln in old_lines:
            continue
        if len(ln) > 120:
            print(label, "patched line", i + 1, "length", len(ln)); ok = False
        if i > 0 and lines[i - 1].strip() and WRAP.match(ln):
            print(label, "patched line", i + 1, "starts with a marker:", ln[:40]); ok = False
    return ok, cur


text = open(os.path.join(chdir, F), encoding="utf-8").read()
ok, cur = check(final, text, "FINAL")
# negative control: the referee's own set must fail (its m4c wraps to a line starting with |)
ok_ref, _ = check(ref, text, "CONTROL")
print("control (referee set) fails as it must:", not ok_ref)
if ok and not ok_ref:
    json.dump(final, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(copy_dir, F), "w", encoding="utf-8").write(cur)
    print(len(final), "patches; ALL OK; written", out_json, "and applied to", copy_dir)
    sys.exit(0)
print("FAIL"); sys.exit(1)
