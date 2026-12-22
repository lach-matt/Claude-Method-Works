exec(open("rewrap.py").read().split("# fix e_rows wording first")[0])
rewrap_para("(F2) In each comparison below", "once ‖β‖_(ρ+13+D) is bounded.")
open(P, "w", encoding="utf-8").write(s)
print("ok")
