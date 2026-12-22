exec(open("rewrap.py").read().split("# fix e_rows wording first")[0])
rewrap_para("*Orders.* We say that a condition", "to be bounded at a fixed order.")
open(P, "w", encoding="utf-8").write(s)
print("ok")
