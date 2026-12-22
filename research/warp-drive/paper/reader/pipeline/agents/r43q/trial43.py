import sys
sys.path.insert(0, "/home/user/Claude-Method-Works/research/warp-drive/paper/reader")
import assemble as A
R = {"43-s24-tame.md": [
("""k_μ ≤ 3, [[def:iii-g2-table-1-1]]); on functions of t_*, ∂_(t_*) = t_*⁻¹(t_*∂_(t_*)), where t_*∂_(t_*) is the
b-vector field of the spaces of [[eq:iii-i14-1-1]] and t_*⁻¹ only adds decay; so
‖h_(b,rem)(q)‖_(𝒳^m) ≤ C_m ‖q‖_(𝒬^(m+3)). Hence, with E^j the space of [[eq:iii-i-5-1]] and G^j that of the solution
at the order j, the forward solution operator T_β satisfies
""",
"""k_μ ≤ 3, the towers being those of [[def:iii-i12-1-1]] with the k_μ of [[def:iii-g2-table-1-1]]); on functions of t_*,
∂_(t_*) = t_*⁻¹(t_*∂_(t_*)), where t_*∂_(t_*) is the b-vector field of the spaces of [[eq:iii-i14-1-1]] and t_*⁻¹ only
adds decay; so ‖h_(b,rem)(q)‖_(𝒳^m) ≤ C_m ‖q‖_(𝒬^(m+3)). Hence, with E^j the space of [[eq:iii-i-5-1]] and G^j that of
the solution at the order j, the forward solution operator T_β satisfies
"""),
("""and ‖P − P_0‖_((0;k+d−5)) ≤ C_k ‖β‖_(k+d), respectively C_k ‖β‖_(k+d+3), for d_0 ≥ d + 3 and δ_𝔹 small, which make
‖h̃‖_(𝒳^d) ≤ C‖β‖_(d+3) and |p⃗| as small as [[thm:iii-i-5-3]] asks. The norms being non-decreasing in the order,
""",
"""and ‖P − P_0‖_((0;k+d−5)) ≤ C_k ‖β‖_(k+d), respectively C_k ‖β‖_(k+d+3), for d_0 ≥ d + 3 and δ_𝔹 small, which make
‖h̃‖_(𝒳^d), at most C‖β‖_(d+3), and |p⃗| as small as [[thm:iii-i-5-3]] asks. The norms being non-decreasing in the order,
"""),
]}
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
            print(fname, idx+1, len(nl), len(r), "FORB" if nl.startswith(FORB) else "")
