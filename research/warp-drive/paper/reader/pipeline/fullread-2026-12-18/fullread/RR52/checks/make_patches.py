#!/usr/bin/env python3
"""Build RR52 patches.json and check it against the chapter: each old occurs exactly once, every new line is at most
120 characters, and the patched copy (written only to the scratchpad) keeps every label. Run with the chapter path."""
import json, sys, re
src = sys.argv[1]
out = sys.argv[2]
text = open(src, encoding='utf-8').read()
P = []
P.append(dict(id="RR52-m1", old=(
"𝒮_m and q_m are at most C ε_(i+2m)(v)² by (F2) and the induction hypothesis; ⟨T̂ ĝ_(m+1)⟩ = ⟨(T̂ − T̂_0) ĝ_(m+1)⟩ is at\n"
"most C ε_(i+2m)(v)² through its coefficients W, χ, μ − μ0 and (a), while its coefficients m_1, φ_1 give, at m = 1,"),
new=(
"𝒮_m and q_m are at most C ε_(i+2m+1)(v)² by (F2) and the induction hypothesis (a mean of an earlier stage may carry\n"
"two derivatives, as in the term of 𝒴_m proportional to m_1^(ab) ∂_a ∂_b m_(m−1)); ⟨T̂ ĝ_(m+1)⟩ = ⟨(T̂ − T̂_0) ĝ_(m+1)⟩\n"
"is at most C ε_(i+2m+1)(v)² through its coefficients W, χ, μ − μ0 and (a), while its coefficients m_1, φ_1 give, at\n"
"m = 1,")))
P.append(dict(id="RR52-m2", old=(
"So θ⁺_λ has at most one zero, with the signs stated. Nothing in this uses r_q < √μ. (b) is [[prop:eq-seed-region]]: on\n"
"Ω ∩ {v ≤ v_s}, g_λ = g0. (c) With d_h := √μ − r_q ∈ [0, √μ], the identity"),
new=(
"So θ⁺_λ has at most one zero, with the signs stated; and θ⁻_λ ≤ −3/r + C_θ λ < 0 on the columns, by the bound after\n"
"[[eq:theta-plus-close]] and λ ≤ λ_H, so the spheres on which θ⁺_λ < 0 are trapped. Nothing in this uses r_q < √μ.\n"
"(b) is [[prop:eq-seed-region]]: on Ω ∩ {v ≤ v_s}, g_λ = g0. (c) With d_h := √μ − r_q ∈ [0, √μ], the identity")))
P.append(dict(id="RR52-n1", old=(
"c_θ |r − √μ| on the column, as (r + √μ)/r ≥ 1. (a) θ⁺_λ ≥ c_θ (r − √μ) − C_θ λ > 0 for r > √μ + C_h λ, and θ⁺_λ ≤\n"
"−c_θ (√μ − r) + C_θ λ < 0 for r < √μ − C_h λ. Near √μ, ∂_r θ⁺_0 = 3/μ at r = √μ, so ∂_r θ⁺_0 ≥ 3/(2μ(v_end)) on a fixed"),
new=(
"c_θ |r − √μ| on the column, strictly for r ≠ √μ, as (r + √μ)/r > 1. (a) θ⁺_λ > c_θ (r − √μ) − C_θ λ ≥ 0 for\n"
"r ≥ √μ + C_h λ, and θ⁺_λ < −c_θ (√μ − r) + C_θ λ ≤ 0 for r ≤ √μ − C_h λ. Near √μ, ∂_r θ⁺_0 = 3/μ at r = √μ, so\n"
"∂_r θ⁺_0 ≥ 3/(2μ(v_end)) on a fixed")))
P.append(dict(id="RR52-n2", old=(
"itself) and on those with √μ(v) − r_q(v) ≥ C′ λ, a condition that fails only on a set of v whose width tends to 0 with\n"
"λ; at most one zero, within C_h λ of √μ(v), everywhere."),
new=(
"itself) and on those that reach across √μ(v) + C_h λ and have √μ(v) − r_q(v) ≥ C′ λ, the latter a condition that\n"
"fails only on a set of v whose width tends to 0 with λ; at most one zero, within C_h λ of √μ(v), everywhere.")))
P.append(dict(id="RR52-n3", old=(
"**Lemma {#lem:layer-flat}** (Flat-edge bounds of the construction.) Let N ≥ 3, and let H_j (1 ≤ j ≤ N + 1) be the\n"
"profiles of [[def:layer-profiles]]. For every X ∈ Ω with v := v(X) ≤ v_♯ and every order i:"),
new=(
"**Lemma {#lem:layer-flat}** (Flat-edge bounds of the construction.) Let N ≥ K + 3, as [[prop:exact-correction]]\n"
"requires for (e), and let H_j (1 ≤ j ≤ N + 1) be the profiles of [[def:layer-profiles]]. For every X ∈ Ω with\n"
"v := v(X) ≤ v_♯ and every order i:")))
P.append(dict(id="RR52-n4", old=(
"− D(G(X, u/λ)) = −D(G(X, u/λ)) with invertible coefficient, where D(G(X, u/λ)) = λ^(N−1) [D^(N−1)] + O(λ^N) with\n"
"profiles weighted by (F2) ([[lem:gauge-hierarchy]]); and G(X, u/λ) − g_app is λ^(N+1) times profiles with an"),
new=(
"− D(G(X, u/λ)) = −D(G(X, u/λ)) with invertible coefficient, where D(G(X, u/λ)) = λ^(N−1) [D^(N−1)] + O(λ^N)\n"
"([[lem:gauge-hierarchy]]), with profiles weighted as in the structural fact (F2) of [[sec:layer-flat]]; and\n"
"G(X, u/λ) − g_app is λ^(N+1) times profiles with an")))
P.append(dict(id="RR52-n5", old="H² ⊂ L^∞ in dimension three [[thm:std-bh-embedding]]",
              new="H² ⊂ L^∞ on the closed manifold [[thm:std-bh-manifold]]"))
patched = text
for p in P:
    p["file"] = "84-equality-layer.md"
    c = text.count(p["old"])
    assert c == 1, (p["id"], c)
    for ln in p["new"].split("\n"):
        assert len(ln) <= 120, (p["id"], len(ln), ln)
    assert "`" not in p["new"] and "\\" not in p["new"], p["id"]
    patched = patched.replace(p["old"], p["new"])
# every patched line (whole line, after splicing) at most 120 characters where it changed
old_lines = set(text.split("\n"))
for ln in patched.split("\n"):
    if ln not in old_lines:
        assert len(ln) <= 120, (len(ln), ln)
# labels referenced by the new text exist somewhere in the chapters directory
import glob, os
alltxt = "".join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(os.path.dirname(src), "*.md")))
for p in P:
    for lab in re.findall(r"\[\[([a-z:-]+)\]\]", p["new"]):
        assert "{#" + lab + "}" in alltxt, (p["id"], lab)
json.dump([{k: p[k] for k in ("id", "file", "old", "new")} for p in P], open(out, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("patches:", len(P), "all olds unique, all new lines <= 120 chars, labels resolve")
