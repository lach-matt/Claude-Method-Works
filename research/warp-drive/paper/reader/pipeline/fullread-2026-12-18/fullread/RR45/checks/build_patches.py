"""RR45: build patches.json from exact text of the chapter and check it.
Each old must occur exactly once; new lines at most 120 characters; patches must not overlap.
Run: python3 build_patches.py  (reads the chapter, writes ../patches.json, edits nothing else)"""
import json, os, re, sys
SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/81-class-system.md"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "patches.json")
text = open(SRC, encoding="utf-8").read()
lines = text.split("\n")
def L(a, b):  # 1-based inclusive line range, joined
    return "\n".join(lines[a-1:b])

patches = []

# RR45-M1: Step 10 of thm:class-stability, lines 2478-2485 (up to "𝒰_δ needs.")
old_m1 = L(2478, 2485)
assert old_m1.endswith("With zero")
import textwrap
new_m1 = textwrap.fill('Here σ_A[□_g u_A] is computed from U′ := U with Θ_A replaced by □_g u_A = div_g P_A. 𝒩_k(U) controls div_g P_A at the order k − 1 only, so U′ lies in the ball 𝔅′ of [[lem:class-leaf-differences]], whose states have bounds (M, c), and the factor σ_A[Θ_A] + σ_A[□_g u_A] of the middle term is bounded on 𝒰_δ by (b) there. By the first paragraph of Step 10 of the proof of [[thm:class-stability-off-axes]], which holds here unchanged, p_A = du_A with u_A an eikonal, so P_A(u_A) = 0, and near the axis the arcs of U′ lie on the level sets of u_A ([[lem:class-leaf-differences]]). The equation above holds where ζ_A = 1, and ζ_A vanishes near some points of the axes (Step 6). Near an axis the energy of Δ_A is therefore taken on 𝒯′_A, the tube for P_A of T_(τ0,U)(S_A) ∪ L_A, where L_A is the union of the leaves of u_A in Σ_τ0 ∩ Ω_U over the disc {|y| ≤ δ1} that come within δ1 of T_(τ0,U)(S_A), and δ1 > 0 is so small that 𝒯′_A, which lies within C (δ1 + ε) of 𝒯̊_A, lies in {ζ_A = 1}. The axis {ρ2 = 0}, the zero set of K2, is invariant under the flow of P_A, since [P_A, K2] = 0; that flow being Lipschitz on the compact domain, ρ2 changes along it at most by a factor e^(L |τ − τ0|), and it carries level sets of u_A into level sets of u_A. So for 2δ e^(L (τ1 − τ0)) ≤ δ1 the arc of U′ through every point of D := 𝒯′_A ∩ Σ_τ in 𝒰_δ lies in D, and [[lem:class-leaf-states]] (c), with U′ in place of U, bounds the middle term on D ∩ 𝒰_δ by C ‖Δ_A‖_(L²(D∩𝒰_(2δ))). The lateral boundary of 𝒯′_A is ruled by integral curves of P_A, so the transport has no flux through it. With zero', width=119, break_long_words=False, break_on_hyphens=False)
patches.append({"id": "RR45-M1", "file": "81-class-system.md", "old": old_m1, "new": new_m1})

# RR45-m1: lem:class-leaf-reference (o) Step 1, line 2070
old_a = "such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold uniformly. Its proof provides C_1, C_2"
new_a = ("such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold uniformly; of the metric they need\n"
         "only the C² norms, G being written as in Step 2 of the proof of [[lem:class-leaf-states]] through the components of\n"
         "γ3 and their first derivatives, C3 among them. Its proof provides C_1, C_2")
patches.append({"id": "RR45-m1", "file": "81-class-system.md", "old": old_a, "new": new_a})

# RR45-m2: lem:class-leaf-tame (ii), line 2202
patches.append({"id": "RR45-m2", "file": "81-class-system.md",
                "old": "order at most six of g_X ∘ Λ_X are bounded on I × Q̂ by C",
                "new": "order at most five of g_X ∘ Λ_X are bounded on I × Q̂ by C"})

# RR45-n1: lem:class-leaf-reference (o) Step 1, line 2065
patches.append({"id": "RR45-n1", "file": "81-class-system.md",
                "old": "spatial part of p_V is p_V(∂_z) dz ([[lem:class-phase-axis]]), of γ3-length at least c",
                "new": "spatial part of p_V is p_V(∂_z) dz, p_V being invariant (the argument of\n[[lem:class-phase-axis]]), of γ3-length at least c"})

# RR45-n2: lem:class-leaf-states Step 3, line 1681
patches.append({"id": "RR45-n2", "file": "81-class-system.md",
                "old": L(1681, 1681),
                "new": L(1681, 1681).replace("on R. As there,", "on R ∩ {r ≤ 1}. As there,").replace(" and 𝒯 has Lipschitz", " and 𝒯 has\nLipschitz")})

bad = False
spans = []
for p in patches:
    n = text.count(p["old"])
    if n != 1:
        print("BAD", p["id"], "old occurs", n, "times"); bad = True
    else:
        i = text.index(p["old"]); spans.append((i, i + len(p["old"]), p["id"]))
    for ln in p["new"].split("\n"):
        if len(ln) > 120:
            print("BAD", p["id"], "line of", len(ln), "chars:", ln); bad = True
    for w in ("finding", "repair", "was corrected", "pass ", " now ", "`", "\\(", ".py"):
        if w in p["new"]:
            print("BAD", p["id"], "contains", repr(w)); bad = True
    for lab in re.findall(r"\[\[([^\]]+)\]\]", p["new"]):
        if "{#" + lab + "}" not in text:
            print("NOTE", p["id"], "label not in this chapter:", lab)
spans.sort()
for a, b in zip(spans, spans[1:]):
    if a[1] > b[0]:
        print("BAD overlap", a[2], b[2]); bad = True
# apply all to a copy in memory and report the resulting line lengths of touched lines
new = text
for p in patches:
    new = new.replace(p["old"], p["new"], 1)
for p in patches:
    for ln in p["new"].split("\n"):
        assert ln in new
json.dump(patches, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("patches:", len(patches), "written to", os.path.abspath(OUT))
print("ALL OK" if not bad else "SOME CHECK FAILED")
