#!/usr/bin/env python3
"""RR46: write ../patches.json and verify it against the chapter (read only).

Each old string must occur exactly once in 82-vlasov.md; the patches must not overlap and must not
touch line 1438 (RR01-r2-2 of the second reader covers it); after applying all of them to a copy in
memory every line of the chapter must still be at most 120 characters, and no patched line may
carry a backtick or a LaTeX backslash.  Run: python3 make_patches.py [path-to-82-vlasov.md]
"""
import json
import os
import sys
import textwrap

CH = sys.argv[1] if len(sys.argv) > 1 else \
    '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/82-vlasov.md'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'patches.json')
text = open(CH, encoding='utf-8').read()
lines = text.split('\n')


def L(n):
    return lines[n - 1]


def wrap(par, width=118, indent=''):
    return '\n'.join(textwrap.wrap(par, width=width, initial_indent=indent, subsequent_indent=indent,
                                   break_long_words=False, break_on_hyphens=False))


patches = []

# RR46-m1: the extension of the witness and the neighbourhood on which u is an eikonal avoid the axes
patches.append({
    "id": "RR46-m1",
    "old": L(1707),
    "new": wrap("{r ≥ 2, |ϑ − π/4| ≤ 0.6} × [−0.65, 0.65], where ϑ, and so u, is smooth; only its values on a "
                "neighbourhood in Ω × S¹ of the (x, α) with x in the tubes of the set S"),
})
patches.append({
    "id": "RR46-m1b",
    "old": L(1754),
    "new": "neighbourhood ({r > 2, |ϑ − π/4| < 0.6} × (−0.65, 0.65)) ∩ (Ω × S¹) of 𝒟(S), in which |ϑ − π/4| ≤ 0.5775\n"
           "by the bound on ϑ in (V2) below.",
})
# RR46-n1: the harmonic bound of the motivating paragraph
patches.append({
    "id": "RR46-n1",
    "old": "harmonics e^(i j·θ) with |j|₁ ≤ m + 2, and a harmonic",
    "new": "harmonics e^(i j·θ) with |j|₁ ≤ 2(m + 2), and a harmonic",
})
# RR46-n2: the phases of the cross terms in the proof of thm:vlasov carry second harmonics
old_n2 = L(1550) + '\n' + L(1551)
new_n2 = wrap("have the phases k ν_A u_A ± k′ ν_B u_B, k, k′ ∈ {1, 2}, with nonzero differentials, since du_A, "
              "du_B are null and not parallel on the overlaps by (ii′); they tend to zero as λ → 0 at fixed n, by "
              "non-stationary phase.", width=118, indent='   ')
patches.append({"id": "RR46-n2", "old": old_n2, "new": new_n2})
# RR46-n3: the same in the proof of cor:vlasov-two-dust
old_n3 = L(2397) + '\n' + L(2398)
new_n3 = wrap("any other family have the phases k ν ϕ_𝔨 ± k′ ν′ u′, k, k′ ∈ {1, 2}, with nonzero differentials, "
              "the covectors being null and not parallel on the overlaps by (ii′), and they tend to zero at fixed n "
              "by non-stationary phase. With [[prop:vlasov-radial-background]]")
patches.append({"id": "RR46-n3", "old": old_n3, "new": new_n3})
# RR46-n4: lem:vlasov-axis-stress needs r(x0) > 0 for span(dτ, dr)
old_n4 = "symmetric 2-tensor field on a\nneighbourhood of a point x0 of the axis {ρ2 = 0}, invariant"
new_n4 = "symmetric 2-tensor field near a\npoint x0 of the axis {ρ2 = 0} with r(x0) > 0, invariant"
patches.append({"id": "RR46-n4", "old": old_n4, "new": new_n4})

for p in patches:
    p["file"] = "82-vlasov.md"
patches = [{"id": p["id"], "file": p["file"], "old": p["old"], "new": p["new"]} for p in patches]

# ---- verification ----
bad = []
spans = []
for p in patches:
    c = text.count(p["old"])
    if c != 1:
        bad.append("%s: old occurs %d times" % (p["id"], c))
        continue
    i = text.index(p["old"])
    spans.append((i, i + len(p["old"]), p["id"]))
    first = text[:i].count('\n') + 1
    last = first + p["old"].count('\n')
    if first <= 1438 <= last:
        bad.append("%s touches line 1438" % p["id"])
    for ln in p["new"].split('\n'):
        if len(ln) > 120:
            bad.append("%s: new line of %d chars" % (p["id"], len(ln)))
        if '`' in ln or '\\' in ln:
            bad.append("%s: backtick or backslash" % p["id"])
spans.sort()
for (a1, b1, n1), (a2, b2, n2) in zip(spans, spans[1:]):
    if a2 < b1:
        bad.append("overlap %s %s" % (n1, n2))
new_text = text
for p in patches:
    new_text = new_text.replace(p["old"], p["new"], 1)
long_after = [i + 1 for i, ln in enumerate(new_text.split('\n')) if len(ln) > 120]
long_before = [i + 1 for i, ln in enumerate(lines) if len(ln) > 120]
if len(long_after) > len(long_before):
    bad.append("patched file has new lines over 120 characters")
for p in patches:
    print("----", p["id"])
    print("OLD:", p["old"])
    print("NEW:", p["new"])
print("\nlines over 120 chars before/after:", len(long_before), len(long_after))
print("problems:", bad if bad else "none")
if not bad:
    json.dump(patches, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print("wrote", os.path.abspath(OUT))
sys.exit(1 if bad else 0)
