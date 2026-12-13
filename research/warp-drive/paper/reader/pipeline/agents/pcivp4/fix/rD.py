import json
R = []
def r(a, b): R.append((a, b))
r("give r_V, C_0, C_1, C_2, δ_p for both, depending only on 𝔐 and c.",
  "give r_V, C_0, C_1, C_2, δ_p for both, depending only on r_*, 𝔐 and c.")
r("infinite order on N; likewise the conservation laws.",
  "infinite order on N; likewise the conservation laws. And E(L̲, ·) on N_i, which in the form with u and v exchanged is "
  "the constraint E(∂_u, X) of the edge, depends only on the zeroth jet there, b̃ included, and vanishes by the choice of "
  "b̃.")
r("By the paragraph after [[eq:civp-axes-form]], for D ⊂ F these are the class solutions in the gauge through the axes of "
  "[[def:loc-axis-data]].",
  "By the paragraph after [[eq:civp-axes-form]], the class solutions in double-null form on D × S³ with D ⊂ F are the "
  "class solutions in the gauge through the axes of [[def:loc-axis-data]].")
r("at the end of the piece and along it,", "at the corner of the piece and along it,")
r("Data of finite regularity, densities that are only bounded, and shells, are not covered; for the 3 + 1 problem",
  "Data of finite regularity, densities that are only bounded, and shells, are not covered here; null shells along "
  "leaves of the cones, for data localised in a band away from the axes, are developed in [[thm:loc-shells]]. For the "
  "3 + 1 problem")
r("Then for cone data through the axes on the edges of Q_0,",
  "Then for cone data through the axes ([[def:loc-axis-data]]) on the edges of Q_0,")
json.dump(R, open('rD.json', 'w', encoding='utf-8'), ensure_ascii=False)
