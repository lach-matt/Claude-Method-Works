import json, sys
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/83-localised-data.md'
txt=open(P,encoding='utf-8').read()
L=txt.split('\n')
def ln(n): return L[n-1]
patches=[]
# m1: hypothesis of lem:loc-axis-shear
old = "let ů be a smooth\n" + ln(2784)
assert ln(2783).endswith("let ů be a smooth")
new = ("let ů be a smooth\n"
       "G-invariant state near Σ_s whose p_A are minus the differentials of null phases and whose Θ_A are div P_A,\n"
       "for instance a class solution, and let δ, the balls 𝔅 ⊂ 𝔅′ and C_L be those of [[lem:class-leaf-differences]] and")
assert ln(2784)=="class solution near Σ_s, and let δ, the balls 𝔅 ⊂ 𝔅′ and C_L be those of [[lem:class-leaf-differences]] and"
patches.append({"id":"RR48m1","old":old,"new":new})
# n1: support of Delta
old = ln(2896)+"\n"+ln(2897)
new = ("by 0 to Q^♯, smoothly, as it vanishes outside {|u| ≤ 2δ_e, v ≥ −2δ_e} ∪ {|v| ≤ 2δ_e, u ≥ 0} and 2δ_e < δ_1, so\n"
       "that Δ vanishes near Σ_init, where (u + δ_c)(v + δ_c) ≤ δ_c²/4 as the terms in β are nonnegative; χ := χ_𝒰, with no\n"
       "factor χ_ϑ, equal to 1")
assert ln(2897).endswith("χ := χ_𝒰, with no factor χ_ϑ, equal to 1")
patches.append({"id":"RR48n3","old":old,"new":new})
# n2: Sigma_init has U# to its future
old = ln(2888)+"\n"+ln(2889)
assert ln(2888).endswith("so these pieces are spacelike, with 𝒰^♯ to their") and ln(2889).startswith("past. (3) Every slice")
new = (ln(2888)[:-len("to their")] + "to the\n"
       "future of Σ_init and to the past of the other pieces. (3) Every slice of 𝒰^♯, of P ∩ 𝒰^♯ and of 𝔗(s) is a union of\n"
       "spheres {(u, v)} × S³, these sets being defined by")
assert ln(2889).endswith("is a union of spheres {(u, v)} × S³, these sets being defined by")
patches.append({"id":"RR48n2","old":old,"new":new})
# n3: chi_flat supported in Q# in place of the collar
old = ln(2899)
assert "and Ů, Û, 𝐔_c := 𝐔̊, ϒ and A^μ_♭ as there. Let 𝒰_3 be a compact" in old
new = old.replace("and Ů, Û, 𝐔_c := 𝐔̊, ϒ and A^μ_♭ as there. Let 𝒰_3 be a compact",
                  "and Ů, Û, 𝐔_c := 𝐔̊, ϒ and A^μ_♭ as there, with\nχ_♭ supported in Q^♯ in place of 𝒮. Let 𝒰_3 be a compact")
patches.append({"id":"RR48n4","old":old,"new":new})
# n4: corner segment
old = "of the corner circle {(u_c, v_c)} × (0, π/2)"
new = "of the corner segment {(u_c, v_c)} × (0, π/2)"
patches.append({"id":"RR48n1","old":old,"new":new})
out=[]
patches.sort(key=lambda p: ["RR48m1","RR48n1","RR48n2","RR48n3","RR48n4"].index(p["id"]))
for p in patches:
    c=txt.count(p["old"])
    mx=max(len(s) for s in p["new"].split('\n'))
    print(p["id"],"occurrences",c,"max new line",mx)
    for s in p["new"].split('\n'): print("   |",len(s),s)
    assert c==1 and mx<=120
    out.append({"id":p["id"],"file":"83-localised-data.md","old":p["old"],"new":p["new"]})
# apply all to a copy to ensure they compose
t=txt
for p in out:
    assert t.count(p["old"])==1; t=t.replace(p["old"],p["new"])
json.dump(out,open('/tmp/claude-0/s/973586964190/scratchpad/fullread/RR48/patches.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("written",len(out))
