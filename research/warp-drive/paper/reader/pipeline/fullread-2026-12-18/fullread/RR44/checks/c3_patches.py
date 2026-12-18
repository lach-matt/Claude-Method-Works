"""RR44: build patches.json and check it against the chapter (read only).

Each old must occur exactly once; after all patches apply (to a copy in memory) no touched line may exceed 120
characters.  Run: python3 c3_patches.py CHAPTER_PATH OUT_JSON
"""
import json
import sys

F = "research/warp-drive/paper/reader/chapters/81-class-system.md"
P = [
    ("RR44m1",
     "with ∂_t w ∈ C(J_+; L²). It lies in",
     "with ∂_t w ∈ C(J_+; L²)\nand w(t) ∈ H¹ for every t. It lies in"),
    ("RR44m2",
     "and 0 ≤ a ≤ s − 1. At every t ∈ J, ∂_t^a",
     "and 0 ≤ a ≤ s. At every t ∈ J (at almost\nevery t if a = s), ∂_t^a"),
    ("RR44m2",
     "s > d/2 and s − a ≥ 1, with the bound C 𝔐^l.",
     "s > d/2 and s − a ≥ 0, with the bound C 𝔐^l."),
    ("RR44m3",
     "f_z + R = A^μ(u) ∂_μ z on [τ1 − m,\nτ1], so, as in (a), ‖∂_t^i f_z(τ1)‖_(H^(s−1−i)) ≤ C (X(τ1) + ‖R‖_(H^s([−m,T0]))) "
     "for i ≤ s − 1, by [[eq:class-trace]]\nfor R. Then",
     "f_z = A^μ(u) ∂_μ z on [τ1 − m,\nτ1], so, as in (a), ‖∂_t^i f_z(τ1)‖_(H^(s−1−i)) ≤ C X(τ1) for i ≤ s − 1.\nThen"),
    ("RR44m4",
     "with B replaced by (2 + |Π|) B, gives u^(n+1)",
     "with B replaced by (2 + (1 + m) |Π|) B\n(as T ≤ T* ≤ m), gives u^(n+1)"),
    ("RR44n1",
     "its j-th derivative is l^(−j) (∂_t^j u)(b − (t − b)/l)",
     "its j-th derivative is (−1/l)^j (∂_t^j u)(b − (t − b)/l)"),
    ("RR44n2",
     "≤ C_E ⟦u⟧_(σ,[a,b]), C_E := Σ_l |c_l|",
     "≤ C_X ⟦u⟧_(σ,[a,b]), C_X := Σ_l |c_l|"),
    ("RR44n2",
     "‖E_b u‖_(H^σ([b,b+m])) ≤ C_E′",
     "‖E_b u‖_(H^σ([b,b+m])) ≤ C_X′"),
    ("RR44n2",
     "‖E_b u‖_(L²([b,b+m]×R^d)) ≤ C_E′ ‖u‖_(L²([b−m,b]×R^d)), C_E′ := Σ_l |c_l| l^(1/2).",
     "‖E_b u‖_(L²([b,b+m]×R^d)) ≤ C_X′ ‖u‖_(L²([b−m,b]×R^d)), C_X′ := Σ_l |c_l| l^(1/2)."),
    ("RR44n2",
     "⟦u^0 − u_*⟧_s ≤ C_E η ρ\n≤ ρ/2 for η ≤ 1/(2C_E)",
     "⟦u^0 − u_*⟧_s ≤ C_X η ρ\n≤ ρ/2 for η ≤ 1/(2C_X)"),
    ("RR44n2",
     "with C_𝒞 in place\nof C_E, and the split step",
     "with C_𝒞 in place\nof C_X, and the split step"),
    ("RR44n3",
     "u = (u_0, u′) ∈ R^(m_0) × R^(m−m_0), let",
     "u = (u_0, u′) with u_0 ∈ R^(m_0), let"),
    ("RR44n4",
     "For a solution U = (g, p_A, Θ_A, q_A) of the augmented system",
     "For a solution (g, p_A, Θ_A, q_A) of the augmented system"),
    ("RR44n4",
     "‖∂^i U − ∂^i ů‖_(L^∞) ≤ C 𝒩_k for the first-order variables U = (w, ∂w, δp_A, δΘ_A, δq_A)",
     "‖∂^i U‖_(L^∞) ≤ C 𝒩_k for the first-order differences U := (w, ∂w, δp_A, δΘ_A, δq_A)"),
]

text = open(sys.argv[1], encoding="utf-8").read()
new = text
for pid, old, rep in P:
    c = text.count(old)
    assert c == 1, (pid, c, old)
    assert new.count(old) == 1, (pid, "overlap")
    new = new.replace(old, rep)
    for ln in rep.split("\n"):
        assert "`" not in ln
bad = [(i + 1, len(l)) for i, l in enumerate(new.split("\n")) if len(l) > 120 and l not in text.split("\n")]
assert not bad, bad
json.dump([{"id": a, "file": F, "old": b, "new": c} for a, b, c in P], open(sys.argv[2], "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("OK  %d patches, each old unique, no new line over 120 characters" % len(P))
