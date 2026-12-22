import json, sys
src = "/tmp/claude-0/s/973586964190/scratchpad/fullread/RR52/patches.json"
out = "/tmp/claude-0/s/973586964190/scratchpad/fullread/RR52/patches.final.json"
P = json.load(open(src, encoding="utf-8"))
final = []
for p in P:
    q = dict(p)
    if p["id"] == "RR52-n2":
        # second reader: fold in RR52-r2-1 (the width claim holds only for v > v_s)
        q["new"] = ("itself) and on those that reach across √μ(v) + C_h λ and have √μ(v) − r_q(v) ≥ C′ λ, the latter a condition\n"
                    "that fails for v > v_s only on a set of v whose width tends to 0 with λ; at most one zero, within C_h λ of\n"
                    "√μ(v), everywhere.")
    final.append(q)
json.dump(final, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, len(final))
