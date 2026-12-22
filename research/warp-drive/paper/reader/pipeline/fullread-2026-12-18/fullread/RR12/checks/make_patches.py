"""RR12: build patches.json and verify it against the chapter (md5 b3c0e02799f923bc7b0e28991131d57c):
each old occurs exactly once, the olds do not overlap, every line of each new is at most 120 characters,
no backticks, and the file with all patches applied (in memory only) has every line at most 121 characters."""
import json, hashlib, sys, re
F = "27-s08-iota-normal.md"
PATH = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/" + F
OUT = "/tmp/claude-0/s/973586964190/scratchpad/fullread/RR12/patches.json"
src = open(PATH, encoding="utf-8").read()
md5 = hashlib.md5(src.encode("utf-8")).hexdigest()
print("chapter md5", md5)
assert md5 == "b3c0e02799f923bc7b0e28991131d57c", "chapter changed since the reading"
P = []
def add(pid, old, new):
    P.append({"id": pid, "file": F, "old": old, "new": new})

add("RR12-m1",
    "ρ_tfρ_sf^(2δ_♭−1) = ρ_tf^(2δ_♭)ρ_tf^(1−2δ_♭)ρ_sf^(2δ_♭−1) ≤ (ρ_tfρ_sf)^(2δ_♭) = h^(2δ_♭), and ρ_cf ≤ 1; the weight of\n"
    "this norm divided by that of 𝐨 is ρ_cfρ_tfρ_sf^(2δ_♭−1) ≤ h^(2δ_♭), and, as for m_h above, the contribution is bounded\n"
    "by Ch^(2δ_♭)‖u‖_𝐨. (3) χ_tf = 1 near cf, and the derivatives of χ_tf along 𝒱_ħ = ρ_sfC^∞_b𝒱_b are ρ_sf times bounded",
    "ρ_tfρ_sf^(2δ_♭−1) = ρ_tf^(2δ_♭)(ρ_tf/ρ_sf)^(1−2δ_♭) ≤ ρ_tf^(2δ_♭) ≤ (ρ_tfρ_sf)^(δ_♭) = h^(δ_♭), as ρ_tf² < ρ_tfρ_sf,\n"
    "and ρ_cf ≤ 1; the weight of this norm divided by that of 𝐨 is ρ_cfρ_tfρ_sf^(2δ_♭−1) ≤ h^(δ_♭), and, as for m_h above,\n"
    "the contribution is bounded by Ch^(δ_♭)‖u‖_𝐨. (3) χ_tf = 1 near cf, and the derivatives of χ_tf along\n"
    "𝒱_ħ = ρ_sfC^∞_b𝒱_b are ρ_sf times bounded")

add("RR12-m2",
    "positive factors, and V_1(h + R) = ρ_sfR; so in [[eq:ii-f-1-12]], R⁻¹(iz + hR∂_R) ∈ ρ_cf⁻¹Diff¹_(𝒱_ħ), hR∂_R + h(c +\n"
    "S_0) ∈ Diff¹_(𝒱_ħ) and h²R⁻²P⁽⁰⁾(0, ω, −R∂_R, ∂_ω) ∈ ρ_cf⁻²Diff²_(𝒱_ħ).",
    "positive factors, and V_1(h + R) = ρ_sfR; so in [[eq:ii-f-1-12]], hR∂_R + h(c + S_0) = (h + R)(V_1 + ρ_sf(c + S_0))\n"
    "and R⁻¹(iz + hR∂_R)(h + R) = ρ_cf⁻¹(iz + (h + R)V_1) + h ∈ ρ_cf⁻¹Diff¹_(𝒱_ħ), so the first term lies in\n"
    "ρ_cf⁻¹Diff²_(𝒱_ħ), and h²R⁻²P⁽⁰⁾(0, ω, −R∂_R, ∂_ω) ∈ ρ_cf⁻²Diff²_(𝒱_ħ).")

add("RR12-m3",
    "(then ℓ𝒜 ∈ Ψ^(𝐦−𝐞), as h ≤ 2ρ_sf, and is part of 𝒫_1), or (A) of\n"
    "[[prop:ii-f-2-4]] on U_0, or (B) of [[prop:ii-f-2-4]] on U_0. Then for every neighbourhood W of γ(−T) there are a",
    "(then ℓ𝒜 ∈ Ψ^(𝐦−𝐞) microlocally at finite\n"
    "frequencies, as h ≤ 2ρ_sf, also when 𝒜 ∈ Ψ^𝐦 is of second order, and is part of 𝒫_1 there, U_0 being taken at\n"
    "finite frequencies), or (A) of [[prop:ii-f-2-4]] on U_0, or (B) of [[prop:ii-f-2-4]] on U_0. Then for every\n"
    "neighbourhood W of γ(−T) there are a")

add("RR12-m3",
    "when ℓ < 0, |ℓ| ≤ hγ_+ and ℓ𝒜 is part of 𝒫_1, its symbol (ℓ/h)ϖ·½ξ² + … vanishing at Λ. In both",
    "when ℓ < 0, |ℓ| ≤ hγ_+ and ℓ𝒜 is part of 𝒫_1 near Λ (at finite frequencies, as in\n"
    "[[prop:ii-f-2-5]]), its symbol (ℓ/h)ϖ·½ξ² + … vanishing at Λ. In both")

add("RR12-n1", "so h ≤ 2ρ_sf ≤ 2h;", "so h ≤ 2ρ_sf ≤ 4h;")

add("RR12-n2", "−2ĥR(1 + ĥ)iV_1(…)", "−2ĥR(1 + ĥ)V_1(…)")

add("RR12-n3", "lie at ξ_cħ = ∓2z, where", "lie at ξ_cħ = −2z, where")

add("RR12-n4",
    "ξ, η) is\n\n    𝖧_I := H_(x_I⁻²G_(ι,1)) =",
    "ξ, η), divided by h, is\n\n    𝖧_I := h⁻¹H_(x_I⁻²G_(ι,1)) =")

ok = True
spans = []
for p in P:
    n = src.count(p["old"])
    i = src.find(p["old"])
    line = src[:i].count("\n") + 1
    if n != 1:
        ok = False
    for L in p["new"].split("\n"):
        if len(L) > 120 or "`" in L:
            ok = False
            print("  long or backtick line in", p["id"], len(L), L)
    bad = re.findall(r"\b(finding|repair|corrected|fixed|patch|referee)\b", p["new"], re.I)
    if bad:
        ok = False
        print("  process language in", p["id"], bad)
    spans.append((i, i + len(p["old"]), p["id"]))
    print(f"{p['id']}: occurs {n} time(s), starts at line {line}, new lines max "
          f"{max(len(L) for L in p['new'].split(chr(10)))} chars")
spans.sort()
for a, b in zip(spans, spans[1:]):
    if a[1] > b[0]:
        ok = False
        print("  overlap", a, b)
# apply in memory, from the end, and check the full file's line lengths at the patched places
out = src
for s, e, pid in sorted(spans, reverse=True):
    p = [q for q in P if src[s:e] == q["old"] and q["id"] == pid][0]
    out = out[:s] + p["new"] + out[e:]
newlong = [L for L in out.split("\n") if len(L) > 121 and L not in src.split("\n")]
print("new lines over 121 characters in the patched text:", len(newlong))
for L in newlong: print("  ", len(L), L)
ok &= not newlong
json.dump(P, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(P), "entries")
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
