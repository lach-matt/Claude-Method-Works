import sys
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble as A
R = {}
R["71-explicit-constants.md"] = [
("""numbers assigned to both constructions, and d_NM ≥ d_acc. (i) is [[def:ec-accounted-loss]] with [[lem:ec-closed-forms]],
[[rem:ec-other-losses]], [[lem:ec-round-loss]], [[thm:fwd-loss]] and [[cor:fwd-near-b0]].
""",
"""numbers assigned to both constructions, and d_NM ≥ d_acc. (i) is [[def:ec-accounted-loss]] with [[lem:ec-closed-forms]],
[[rem:ec-other-losses]], [[lem:ec-round-loss]], [[thm:fwd-loss]], [[cor:fwd-near-b0]] and [[lem:iii-j2-2-1]] (a), which
charges the forward solution operators 3 more at the backgrounds h + h_rem(q) + h_tot(p⃗).
"""),
("""([[lem:ec-closed-forms]], [[rem:ec-other-losses]]), except the loss of the forward solution operators, which is at most
20,180 at every base point ([[thm:fwd-loss]] at b₀, [[cor:fwd-near-b0]] at b ∈ ℬ̄_*), and at most 20,183 at the
backgrounds h + h_rem(q) + h_tot(p⃗) ([[lem:iii-j2-2-1]] (a));
""",
"""([[lem:ec-closed-forms]], [[rem:ec-other-losses]]), except the loss of the forward solution operators, which at every
base point ([[thm:fwd-loss]] at b₀, [[cor:fwd-near-b0]] at b ∈ ℬ̄_*) is at most 20,180 at the backgrounds h,
h + h^(−1)(S) and h + h_tot(p⃗), and at most 20,183 at the backgrounds h + h_rem(q) + h_tot(p⃗) ([[lem:iii-j2-2-1]] (a));
"""),
("""h + h_rem(q) + h_tot(p⃗) the forward solution operators are charged 3 more, 20,183, the order of q that h_rem(q) reads
([[lem:iii-j2-2-1]] (a), [[lem:cs-elem]] (e)). The order of choices behind ℓ + 1 is: d_acc and d_NM first, then N_NM,
""",
"""h + h_rem(q) + h_tot(p⃗) the forward solution operators are charged 3 more, 20,183, the 3 bounding the order of the
t_*-derivatives of q that h_rem(q) reads ([[lem:iii-j2-2-1]] (a), [[lem:cs-elem]] (e)). The order of choices behind
ℓ + 1 is: d_acc and d_NM first, then N_NM,
"""),
]
R["90-scope.md"] = [
("""step is N_NM = 21d + 6; d_acc is composed of elementary losses in closed form, of the loss of the forward solution
operators, at most 20,180, and of the numbers of steps of the iterations of the construction ([[thm:loss-d]] (i)). At the
""",
"""step is N_NM = 21d + 6; d_acc is composed of elementary losses in closed form, of the loss of the forward solution
operators, at most 20,180, or 20,183 at the backgrounds h + h_rem(q) + h_tot(p⃗) of [[ch:s23]], and of the numbers of
steps of the iterations of the construction ([[thm:loss-d]] (i)). At the
"""),
]
chs = []
for fname, lines in A.load():
    text = "\n".join(lines)
    for old, new in R.get(fname, []):
        assert text.count(old) == 1, (fname, old[:60], text.count(old))
        text = text.replace(old, new)
    chs.append((fname, text.split("\n")))
numbered, labels, probs = A.number(chs)
final, cnum, order, p2 = A.resolve(numbered, labels)
print("problems", probs, p2)
FORB = ("+ ", "- ", "* ", "> ", "#", "=", "|")
for (fname, src), (_, num) in zip(chs, numbered):
    if fname not in R: continue
    for old, new in R[fname]:
        for nl in new.split("\n"):
            if not nl: continue
            idx = src.index(nl)
            r = A.REF_RX.sub(lambda mm: labels[mm.group(1)+":"+mm.group(2)], num[idx])
            flag = "FORB" if nl.startswith(FORB) else ""
            print(fname, idx+1, len(nl), len(r), flag)
