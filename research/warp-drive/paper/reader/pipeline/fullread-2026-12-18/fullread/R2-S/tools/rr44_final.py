"""Second reader, RR44: build patches.final.json from the referee's patches.json.
Keeps 13 of the referee's 14 entries unchanged, drops the first RR44n4 entry (it removes the name U that
Step 6 still uses for the solution), and replaces the second RR44n4 entry by one that names the differences V.
Usage: python3 -I rr44_final.py REFEREE_PATCHES OUT_JSON
"""
import json, sys
ref = json.load(open(sys.argv[1], encoding="utf-8"))
out = []
for p in ref:
    if p["id"] == "RR44n4" and p["old"].startswith("For a solution U ="):
        continue                                   # dropped: U is used at Step 6, S_A(U) − S_A(ů)
    if p["id"] == "RR44n4" and p["old"].startswith("‖∂^i U − ∂^i ů‖"):
        p = dict(p)
        p["new"] = "‖∂^i V‖_(L^∞) ≤ C 𝒩_k for the first-order differences V := (w, ∂w, δp_A, δΘ_A, δq_A)"
    out.append(p)
assert len(out) == 13
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote %d entries" % len(out))
