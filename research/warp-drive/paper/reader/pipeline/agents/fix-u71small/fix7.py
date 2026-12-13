exec(open("wraplib.py").read())
rewrap_para("*Placement.* The subsection above, from its heading", "[[prop:uc-d-small]] (d).")
rep("""d_FM, d_Ψ ≤ 62N_Λ + 10." by "d_FM, d_Ψ ≤ 62N_Λ + 10." Both lines become shorter.""",
    """d_FM, d_Ψ ≤ 62N_Λ + 10." by "d_FM, d_Ψ ≤ 62N_Λ + 10." The first line becomes 121 characters long, the second shorter.""")
rewrap_para("*10. In [[lem:uc-dr]],* replace", "the second shorter.")
save(); print("ok")
