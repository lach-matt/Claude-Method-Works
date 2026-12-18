"""RR35: build patches.json and validate it against the chapter (each old exactly once, new lines <= 120 chars,
the result keeps every other line unchanged). Reads the chapter; writes only into the RR35 directory."""
import json, sys, hashlib
CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/63-own-data.md'
OUT = '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR35/patches.json'
src = open(CH, encoding='utf-8').read()
print('md5', hashlib.md5(src.encode('utf-8')).hexdigest())
P = []
P.append({"id": "RR35-m1", "file": "63-own-data.md",
 "old": "[[eq:own-pointwise]] (the g_T satisfy it with constants independent of T, and its derivatives have order at most\n"
        "k1 − 2 ≤ k_J − 3), and has E_σ[Γ^α h_R^(J)] ≤ C ϑ(σ) → 0 as σ → −∞ for |α| ≤ k1. G-invariance passes to the limit.",
 "new": "[[eq:own-pointwise]] (the g_T satisfy it with constants independent of T; its derivatives have order at most\n"
        "k1 − 2 ≤ k_J − 2; those of order at most k_J − 3 converge, and those of order k_J − 2, which occur only when\n"
        "k_J = k1, satisfy it almost everywhere, as bounds uniform in T on the local Lipschitz constants of the derivatives of\n"
        "order k_J − 3; the parts with |β| = 0, all that [[lem:own-two-continuations]] uses of g, hold everywhere), and has\n"
        "E_σ[Γ^α h_R^(J)] ≤ C ϑ(σ) → 0 as σ → −∞ for |α| ≤ k1. G-invariance passes to the limit."})
P.append({"id": "RR35-n1", "file": "63-own-data.md",
 "old": "B_(J+1) = 2 + max(B_J + 1, J − 2) = B_J + 3, and B_J = 3J − 9. The coefficient S_q of r^(−q) involves the G_k, k ≤ J,\n"
        "only; by the same count its λ-order is at most J − 3, and the integral over v costs nothing: G_(J+1) has λ-order\n"
        "(J + 1) − 4. ∎",
 "new": "B_(J+1) = 2 + max(B_J + 1, J − 2): B_4 = 2 + max(0, 1) = 3, and for J ≥ 4, if B_J = 3J − 9, then B_J + 1 ≥ J − 2\n"
        "and B_(J+1) = B_J + 3; so B_J = 3J − 9 for J ≥ 4. The coefficient S_q of r^(−q) involves the G_k, k ≤ J, only; by\n"
        "the same count its λ-order is at most J − 3, and the integral over v costs nothing: G_(J+1) has λ-order (J + 1) − 4. ∎"})
old3 = "|ê(ω)| ω⁵ stays between 17 and 61 for ω = 10, …, 320, so a_1 is of"
i = src.index(old3)
ls = src.rfind('\n', 0, i) + 1
le = src.index('\n', src.index('\n', i) + 1)       # through the next line
block = src[ls:le]
print('n2 block:\n' + block)
new_block = block.replace("|ê(ω)| ω⁵ stays between 17 and 61 for ω = 10, …, 320, so a_1 is of",
                          "|ê(ω)| ω⁵ lies between 17 and 61 at ω = 10, 20, 40, …, 320, so a_1 is of")
# reflow the two lines to <= 120 characters
words = new_block.replace('\n', ' ').split(' ')
lines, cur = [], ''
for w in words:
    if cur and len(cur) + 1 + len(w) > 120:
        lines.append(cur); cur = w
    else:
        cur = (cur + ' ' + w) if cur else w
lines.append(cur)
P.append({"id": "RR35-n2", "file": "63-own-data.md", "old": block, "new": '\n'.join(lines)})
ok = True
for p in P:
    c = src.count(p["old"])
    long = [l for l in p["new"].split('\n') if len(l) > 120]
    print(p["id"], 'old occurs', c, 'times; new line lengths', [len(l) for l in p["new"].split('\n')])
    if c != 1 or long:
        ok = False
t = src
for p in P:
    t = t.replace(p["old"], p["new"])
if not ok:
    sys.exit('patch validation failed')
json.dump(P, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', OUT)
