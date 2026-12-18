import json
old = "every mode is gauge, that is when δ is gauge. ∎"
new = ("every mode is gauge, that is when δ is gauge: by [[lem:loc-harmonics]] (a) on each sphere R = const, the\n"
       "h_(R·) part and the (D̂D̂ − (1/3)γ̂Δ̂) parts of h|_(S³) and k|_(S³) have smooth potentials, zero where δ is zero,\n"
       "whose harmonic components are, up to powers of R, the b, e and z of the modes; so the generators of\n"
       "[[lem:loc-scalar-reduction]] (a), summed over the modes, and that of (d) add to one smooth generator, zero beyond\n"
       "supp δ and a constant multiple of N_s n = ξ on its inner side. ∎")
for l in new.split("\n"):
    print(len(l), l)
src = open("/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/83-localised-data.md", encoding="utf-8").read()
print("occurrences of old:", src.count(old))
json.dump([{"id": "RR51-m1", "file": "83-localised-data.md", "old": old, "new": new}],
          open("/tmp/claude-0/s/973586964190/scratchpad/fullread/RR51/patches.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(open("/tmp/claude-0/s/973586964190/scratchpad/fullread/RR51/patches.json", encoding="utf-8").read())
