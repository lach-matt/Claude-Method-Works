import sys, hashlib
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad"
src = S + "/rpslabtxt/87-ten-l5.fixed.md"
dst = S + "/r2pslabtxt/87-ten-l5.fixed2.md"
data = open(src, encoding="utf-8").read()
assert hashlib.md5(data.encode()).hexdigest().startswith("a8686037"), "fixed copy hash"
lines = data.split("\n")
W = 120
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|")

def wrap(text):
    words = text.split(" ")
    out, cur = [], ""
    for w in words:
        cand = w if not cur else cur + " " + w
        if len(cand) <= W:
            cur = cand
        else:
            nxt = w
            while (nxt + " ").startswith(BAD) or nxt.startswith(BAD):
                head, _, last = cur.rpartition(" ")
                assert head, "cannot rewrap"
                cur, nxt = head, last + " " + nxt
            out.append(cur)
            cur = nxt
    out.append(cur)
    # fix forbidden starts by moving one word back
    for i in range(1, len(out)):
        if out[i].startswith(BAD):
            raise SystemExit("forbidden start: " + out[i][:30])
    return out

# 1. pointer after def:tl5-hf-domains (fixed line 3746, index 3745)
anchor = "If p ∈ Q(a, b), then Q(τ₁(p), τ₂(p)) ⊂ Q(a, b); and Q(a′, b′) ⊂ Q(a, b) for a′ ≤ a, b′ ≤ b."
i = lines.index(anchor)
assert lines[i + 1] == "" and lines[i + 2].startswith("#### The energy identity"), lines[i+1:i+3]
pointer = ("The integral of a function F ≥ 0 over an interval of t, the parameter of the faces Σ₁(t, b) and Σ₂(a, t), "
           "or over a face is its upper integral, which is the integral of F when F is measurable (the paragraph after "
           "[[lem:tl5-hft-face]]).")
plines = wrap(pointer)
lines[i + 1:i + 1] = [""] + plines

# 2. the tail of the paragraph after lem:tl5-hft-face
start = None
for k, l in enumerate(lines):
    if l.startswith("t). Let a_o′ and a_i′ be measurable functions at least a_o and a_i"):
        start = k
assert start is not None
end = start
while lines[end + 1] != "":
    end += 1
assert lines[end].endswith("So the statements above and below hold as written with these integrals."), lines[end]
tail = " ".join(lines[start:end + 1])
old1 = "Let a_o′ and a_i′ be measurable functions at least a_o and a_i with the least integrals,"
new1 = ("Let a_o′ and a_i′ be measurable functions on [−10, u*] and [1/2, v*] at least a_o and a_i with the least "
        "integrals,")
old2 = "Then f ≤ m + min((f − m)⁺, g) + f′, and the three terms are measurable."
new2 = ("Then f ≤ m + min((f − m)⁺, g) + f′, and the three terms are measurable, as a_o′(τ₁) and a_i′(τ₂) are: in the "
        "coordinates (τ₁, τ₂) and those of S³ the measure dμ du dv has a continuous density, so by Tonelli's theorem "
        "the points of Q(a′, b′) at which τ₁ lies in a null set of numbers form a null set, and likewise for τ₂.")
old3 = "by Y² (∫ a_o + ∫ a_i),"
new3 = "by Y² (∫_(−10)^(u*) a_o + ∫_(1/2)^(v*) a_i),"
for o, n in ((old1, new1), (old2, new2), (old3, new3)):
    assert tail.count(o) == 1, o
    tail = tail.replace(o, n)
assert tail.startswith("t). ")
# wrap: first line must begin with "t). " as in the fixed copy (continuation of the previous line)
tl = wrap(tail)
lines[start:end + 1] = tl
out = "\n".join(lines)
open(dst, "w", encoding="utf-8").write(out)
print("lines", out.count("\n") + (0 if out.endswith("\n") else 1))
print("md5", hashlib.md5(out.encode()).hexdigest())
print("pointer:"); print("\n".join(plines))
print("tail:"); print("\n".join(tl))
print("maxlen", max(len(x) for x in plines + tl))
