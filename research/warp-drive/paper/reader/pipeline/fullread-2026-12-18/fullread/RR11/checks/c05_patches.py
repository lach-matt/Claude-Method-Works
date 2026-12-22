"""Build and verify RR11/patches.json: every old occurs exactly once in the chapter, every line of every new
is at most 120 characters, no backticks, and applying all patches in order keeps each old unique."""
import json
import os
import sys

CH = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/26-s07-energy.md"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "patches.json")
F = "26-s07-energy.md"

P = [
    ("RR11-M1",
     "such that on U_F := {|ξ̂| ≤ 1/2, x′_I ≤ x_0, 1/2 ≤ t_* ≤ t̄} in ^(eb)S*M, for P with ε_P ≤ 1,",
     "such that on U_F := {|ξ̂| ≤ 1/2, |η̂| ≤ 1/2, x′_I ≤ x_0, 1/2 ≤ t_* ≤ t̄} in ^(eb)S*M, for P with ε_P ≤ 1,"),
    ("RR11-M1",
     "and the last term is x′_I^(2ℓ_I) times a function bounded by C_d t_* on the cosphere bundle. By [[eq:ii-b-7-4]] and",
     "and the last term is x′_I^(2ℓ_I) times a function bounded by C_d t_* on U_F. By [[eq:ii-b-7-4]] and"),
    ("RR11-M1",
     "𝔐_R ≥ 4 and 𝔐 ≥ x_1⁻¹, on supp ψ(𝔐_R q) ψ(𝔐 x′_I) we have |ξ̂| ≤ 1/2, x′_I ≤ x_1 and",
     "𝔐_R ≥ 4 and 𝔐 ≥ x_1⁻¹, on supp ψ(𝔐_R q) ψ(𝔐 x′_I) we have |ξ̂| ≤ 1/2, |η̂| ≤ 1/2, x′_I ≤ x_1 and"),
    ("RR11-m1",
     "    t_− := T_0 − ω_0/2,     t_+ := T_1 + δ/2,     ω_0 := min(δ/2, η_0/4),",
     "    t_− := T_0 − ω_0/2,     t_+ := T_1 + δ/2,     ω_0 := min(δ/4, η_0/4),"),
    ("RR11-m2",
     "below; fix a cut-off χ_1 equal to 1 near Ω_1 and supported in U_2 ∩ {t^♭ > T_0 − ω_0/2}, and let all operators be",
     "below, and T_1 the final time of Ω_1; fix a cut-off χ_1 equal to 1 near Ω_1 and supported in\n"
     "U_2 ∩ {T_0 − ω_0/2 < t^♭ < T_1 + δ/2}, and let all operators be"),
    ("RR11-m3",
     "{r = a} used in the proof, P is replaced by the operator whose coefficients are the Seeley extensions across {r = a}\n"
     "of those on Ω^K_([a,b]) (as in [[lem:ii-e-1-2]]), which agrees with P on the r-slab.",
     "{r = a} used in the proof, P is replaced by P_0 plus the operator whose coefficients are the Seeley extensions\n"
     "across {r = a} of those of P − P_0 on Ω^K_([a,b]) (as in [[lem:ii-e-1-2]]); it agrees with P on the r-slab and\n"
     "differs from P_0 below it by O(ε_P), so that dr stays timelike there ([[lem:ii-e-1-2]] (iv))."),
    ("RR11-n1",
     "with the opposite sign. As 𝖧q ≤ −q and 𝖧x′_I ≤ −x′_I/2 near R ([[prop:ii-d-3-6]]), the factors ψ(𝔐_R q) and",
     "with the opposite sign. As 𝖧q ≤ −(4𝔐_R)⁻¹ on supp ψ′(𝔐_R q) within the support of the other factors (on the\n"
     "characteristic set 𝖧q ≤ −q) and 𝖧x′_I ≤ −x′_I/2 near R ([[prop:ii-d-3-6]]), the factors ψ(𝔐_R q) and"),
]

text = open(CH, encoding="utf-8").read()
ok = True
cur = text
out = []
for pid, old, new in P:
    n = cur.count(old)
    if n != 1:
        print(pid, "old occurs", n, "times:", old[:60]); ok = False
    for ln in new.split("\n"):
        if len(ln) > 120:
            print(pid, "new line too long", len(ln), ln); ok = False
    if "`" in new:
        print(pid, "backtick in new"); ok = False
    cur = cur.replace(old, new, 1)
    out.append({"id": pid, "file": F, "old": old, "new": new})
# each old also unique in the original file
for d in out:
    if text.count(d["old"]) != 1:
        print(d["id"], "not unique in original"); ok = False
if not ok:
    sys.exit(1)
json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("patches.json written:", len(out), "entries; all olds unique, all new lines <= 120 chars")
for d in out:
    print(d["id"], max(len(l) for l in d["new"].split("\n")))
