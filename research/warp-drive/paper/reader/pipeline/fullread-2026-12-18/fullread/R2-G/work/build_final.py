import json, os, sys
S = "/tmp/claude-0/s/973586964190/scratchpad/fullread"
def load(u):
    return json.load(open(os.path.join(S, u, "patches.json"), encoding="utf-8"))
r16 = load("RR16")
for p in r16:
    p["file"] = os.path.basename(p["file"])
    if p["id"] == "RR16M1c":
        p["new"] = ("the curve reaches {r < r₀ − δ₀} in finite parameter. With C = 4m the regular root is ξ = 2z₀ for every r, since\n"
                    "4f − 4 + 4m r⁻² = 0, and it is invariant, since H_(G^(0)_(z₀))ξ = 8m r⁻³ − f′ξ² = 0; on it ṙ = 2u, and on\n"
                    "{r_h < r < r_ph} it is the inner branch fξ_s = z₀u of {φ_u = 0}. As ψ′ = 1 and T_m′ = 0 on {r < 2R₁}, ξ = ξ_* + 2z₀\n"
                    "there. A curve inside that tends to Γ backward crosses ℋ, hence on the regular root, and outside lies on that branch;\n"
                    "so Γ̄_u ∩ {r ≤ r_h} = {ξ_* = 0, C = 4m} ∩ {r ≤ r_h}. On the singular root, which near ℋ is the component")
r12 = load("RR12")
seen = {}
for p in r12:
    p["file"] = os.path.basename(p["file"])
    if p["id"] == "RR12-m3":
        seen[p["id"]] = seen.get(p["id"], 0) + 1
        p["id"] = "RR12-m3a" if seen["RR12-m3"] == 1 else "RR12-m3b"
out = {"RR16": r16, "RR12": r12}
for u, ps in out.items():
    ps = [{"id": p["id"], "file": p["file"], "old": p["old"], "new": p["new"]} for p in ps]
    with open(os.path.join(S, u, "patches.final.json"), "w", encoding="utf-8") as f:
        json.dump(ps, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(u, len(ps), [p["id"] for p in ps])
