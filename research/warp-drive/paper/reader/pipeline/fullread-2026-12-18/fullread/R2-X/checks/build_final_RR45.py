"""R2-X: build RR45/patches.final.json from the exact text of the chapters and check it.
Each old must occur exactly once in its file; new lines at most 120 characters; no new line may start with a Markdown
marker (= | - + * > # or digits and a full stop); no overlap among these patches or with RR44's final patches; every
[[label]] in a new text resolves somewhere in chapters/. Writes nothing but the output file.
Run: python3 build_final_RR45.py"""
import json, os, re, glob

P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters"
FR = "/tmp/claude-0/s/973586964190/scratchpad/fullread"
OUT = os.path.join(FR, "RR45", "patches.final.json")
C81 = open(os.path.join(P, "81-class-system.md"), encoding="utf-8").read()
C83 = open(os.path.join(P, "83-localised-data.md"), encoding="utf-8").read()
L81 = C81.split("\n")
L83 = C83.split("\n")
BAD_START = re.compile(r"^([=|\-+*>#]|\d+\.)")


def lines(src, a, b):
    return "\n".join(src[a - 1:b])


GLUE = ["e^(L |τ − τ0|)", "e^(L (τ1 − τ0))", "C (δ1 + ε)", "∂_y² η", "∂_y² h_X", "C ‖Δ_A‖_(L²(D∩𝒰_(2δ)))",
        "P_A(u_A) = 0", "(sup A3)^(−1/2)", "ζ_A = 1", "ω ∘ Λ_U", "ω_g ∘ Λ_U", "g_X ∘ Λ_X", "W_X ∘ Λ_X"]


def fill(text, width=120, first=None):
    """Greedy fill, keeping the GLUE phrases on one line; then move words down so that no line starts with a
    Markdown marker."""
    for g in GLUE:
        text = text.replace(g, g.replace(" ", "\x00"))
    out = _fill(text, width)
    return out.replace("\x00", " ")


def _fill(text, width):
    words = text.split(" ")
    out, cur = [], ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    changed = True
    while changed:
        changed = False
        for i in range(1, len(out)):
            if BAD_START.match(out[i].replace("\x00", " ")):
                prev = out[i - 1].split(" ")
                out[i - 1] = " ".join(prev[:-1])
                out[i] = prev[-1] + " " + out[i]
                changed = True
                if len(out[i]) > width:  # re-flow the rest
                    rest = " ".join(out[i:])
                    out = out[:i] + _fill(rest, width).split("\n")
                break
    return "\n".join(out)


patches = []

# RR45-M1 (modified): Step 10 of the proof of thm:class-stability, lines 2478-2485 up to "With zero".
old = lines(L81, 2478, 2485)
assert old.startswith("Here σ_A[□_g u_A] is computed") and old.endswith("With zero")
new = fill(
    "Here σ_A[□_g u_A] is computed from U′ := U with Θ_A replaced by □_g u_A = div_g P_A. 𝒩_k(U) controls div_g P_A "
    "at the order k − 1 only, so U′ lies in the ball 𝔅′ of [[lem:class-leaf-differences]], whose states have bounds "
    "(M, c), and the factor σ_A[Θ_A] + σ_A[□_g u_A] of the middle term is bounded on 𝒰_δ by (b) there. By the first "
    "paragraph of Step 10 of the proof of [[thm:class-stability-off-axes]], which holds on Ω_U unchanged, p_A = du_A "
    "with u_A an eikonal, so P_A(u_A) = 0, and near the axis the arcs of U′ lie on the level sets of u_A "
    "([[lem:class-leaf-differences]]). The equation above holds where ζ_A = 1 and Step 6 uses S_A^ax alone; where "
    "its partition of unity also uses the off-axes right side, P_A(Δ_A) is the combination, with the weights of that "
    "partition, of the right side above and that of [[eq:class-defect]], whose coefficient of Δ_A is bounded there. "
    "As ζ_A vanishes near some points of the axes (Step 6), the energy of Δ_A is taken on 𝒯′_A, the tube for P_A of "
    "T_(τ0,U)(S_A) ∪ L_A, where L_A is the union of the leaves of u_A in Σ_τ0 ∩ Ω_U over the disc {|y| ≤ δ1} that "
    "come within δ1 of T_(τ0,U)(S_A), and δ1 > 0 and ε are so small that 𝒯′_A, which lies within C (δ1 + ε) of "
    "𝒯̊_A, lies in {ζ_A = 1}. The axis {ρ2 = 0}, the zero set of K2, is invariant under the flow of P_A, since "
    "[P_A, K2] = 0; that flow being Lipschitz on the compact domain, ρ2 changes along it at most by a factor "
    "e^(L |τ − τ0|), and it carries level sets of u_A into level sets of u_A. So for 2δ e^(L (τ1 − τ0)) ≤ δ1 it "
    "carries the arc of U′ through a point of D := 𝒯′_A ∩ Σ_τ in 𝒰_δ, which lies in Ω_U as in Step 6, into the leaf "
    "of u_A in Σ_τ0 through a point of T_(τ0,U)(S_A) ∪ L_A with |y| ≤ δ1, a leaf of L_A; so that arc lies in D, and "
    "[[lem:class-leaf-states]] (c), with U′ in place of U, bounds the middle term on D ∩ 𝒰_δ by C "
    "‖Δ_A‖_(L²(D∩𝒰_(2δ))). The lateral boundary of 𝒯′_A is ruled by integral curves of P_A, so the transport has no "
    "flux through it. With zero")
patches.append({"id": "RR45-M1", "file": "81-class-system.md", "old": old, "new": new})

# RR45-m1 (kept): lem:class-leaf-reference (o) Step 1, line 2070.
patches.append({"id": "RR45-m1", "file": "81-class-system.md",
                "old": "such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold uniformly. "
                       "Its proof provides C_1, C_2",
                "new": "such z0, since its constants are bounds over a neighbourhood of (z0, 0) that hold uniformly; "
                       "of the metric they need\nonly the C² norms, G being written as in Step 2 of the proof of "
                       "[[lem:class-leaf-states]] through the components of\nγ3 and their first derivatives, C3 among "
                       "them. Its proof provides C_1, C_2"})

# RR45-m2 (kept, rewrapped): lem:class-leaf-tame (ii), lines 2201-2204.
old = lines(L81, 2201, 2204)
assert old.endswith("smallness of 𝒩_k.") and old.count("order at most six of g_X ∘ Λ_X") == 1
new = fill(old.replace("\n", " ").replace("order at most six of g_X ∘ Λ_X", "order at most five of g_X ∘ Λ_X"))
patches.append({"id": "RR45-m2", "file": "81-class-system.md", "old": old, "new": new})

# RR45-n1 (kept, reworded): lem:class-leaf-reference (o) Step 1, lines 2065-2066.
old = lines(L81, 2065, 2066)
assert old.count("spatial part of p_V is p_V(∂_z) dz ([[lem:class-phase-axis]])") == 1
new = fill(old.replace("\n", " ").replace(
    "spatial part of p_V is p_V(∂_z) dz ([[lem:class-phase-axis]])",
    "spatial part of the invariant covector p_V is p_V(∂_z) dz (the argument of [[lem:class-phase-axis]])"))
patches.append({"id": "RR45-n1", "file": "81-class-system.md", "old": old, "new": new})

# RR45-n2 (kept as the referee wrote it): lem:class-leaf-states Step 3, line 1681.
old = lines(L81, 1681, 1681)
new = old.replace("on R. As there,", "on R ∩ {r ≤ 1}. As there,").replace(" and 𝒯 has Lipschitz", " and 𝒯 has\nLipschitz")
patches.append({"id": "RR45-n2", "file": "81-class-system.md", "old": old, "new": new})

# RR45-r2-1 (own, n): rem:loc-axis-scope (ii) describes the Step 10 set as it stood before RR45-M1.
old = lines(L83, 3259, 3261)
assert old.startswith("reaches an axis inside F would need") and old.endswith("meet the axes. Neither case is treated here, nor are further")
new = fill(old.replace("\n", " ").replace(
    "on a region that contains a whole neighbourhood of the axis on which its cut-off ζ_A equals 1, as in Step 10",
    "on a region on which its cut-off ζ_A equals 1 and which contains, with each of its points near the axis, the "
    "arc of the leaf through that point from the axis, as in Step 10"))
patches.append({"id": "RR45-r2-1", "file": "83-localised-data.md", "old": old, "new": new})

# ---- checks
SRC = {"81-class-system.md": C81, "83-localised-data.md": C83}
alltext = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(P, "*.md")))
bad = False
spans = {}
for p in patches:
    t = SRC[p["file"]]
    n = t.count(p["old"])
    if n != 1:
        print("BAD", p["id"], "old occurs", n, "times"); bad = True
        continue
    i = t.index(p["old"])
    a = t[:i].count("\n") + 1
    spans.setdefault(p["file"], []).append((i, i + len(p["old"]), p["id"], a, a + p["old"].count("\n")))
    for ln in p["new"].split("\n"):
        if len(ln) > 120:
            print("BAD", p["id"], "line of", len(ln), "chars"); bad = True
    for k, ln in enumerate(p["new"].split("\n")):
        if k > 0 and BAD_START.match(ln):
            print("BAD", p["id"], "line starts with a marker:", ln[:40]); bad = True
    # first line of the new text continues the previous source line when old starts mid-line or at a line start
    if BAD_START.match(p["new"].split("\n")[0]) and t[i - 1:i] == "\n" and t[i - 2:i - 1] != "\n":
        print("BAD", p["id"], "first line starts with a marker"); bad = True
    for lab in re.findall(r"\[\[([a-z]+:[a-z0-9\-]+)\]\]", p["new"]):
        if "{#" + lab + "}" not in alltext:
            print("BAD", p["id"], "unresolved label", lab); bad = True
    for w in ("`", "\\", ".py", "finding", "repair", "referee", "patch"):
        if w in p["new"]:
            print("BAD", p["id"], "contains", repr(w)); bad = True
    print("%-10s %s lines %d-%d, new lines %d, max len %d" % (
        p["id"], p["file"], spans[p["file"]][-1][3], spans[p["file"]][-1][4], p["new"].count("\n") + 1,
        max(len(x) for x in p["new"].split("\n"))))
for f, s in spans.items():
    s.sort()
    for x, y in zip(s, s[1:]):
        if x[1] > y[0]:
            print("BAD overlap", x[2], y[2]); bad = True
# overlap with other units' patch sets on the same files
for g in glob.glob(os.path.join(FR, "RR*", "patches*.json")):
    if "/RR45/" in g:
        continue
    for q in json.load(open(g, encoding="utf-8")):
        fn = os.path.basename(q["file"])
        if fn not in SRC or SRC[fn].count(q["old"]) != 1:
            continue
        j = SRC[fn].index(q["old"])
        for (a, b, pid, la, lb) in spans.get(fn, []):
            if j < b and a < j + len(q["old"]):
                print("BAD overlap with", g, q["id"], "and", pid); bad = True
json.dump(patches, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("patches:", len(patches), "written to", OUT)
print("ALL OK" if not bad else "SOME CHECK FAILED")
