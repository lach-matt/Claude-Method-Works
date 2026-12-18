import sys, re
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/tools')
from wrapx import wrap as _w
def wrap(*a,**k): return _w(*a,**k).replace('~',' ')
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
def L(p): return open(R+p,encoding='utf-8').read().split('\n')
c83=L('chapters/83-localised-data.md'); c81=L('chapters/81-class-system.md'); c03=L('chapters/03-theorems.md'); c90=L('chapters/90-scope.md')
t1=L('proofs/P-CIVP.md')
def find(Ls,start,n):
    for i,l in enumerate(Ls):
        if l.startswith(start): return i, '\n'.join(Ls[i:i+n])
    raise SystemExit('nf '+start)
out={}
# item 2: ch83 opening lines 8-9
i,old=find(c83,'Three answers are proved.',2); out['o2']=(i+1,old)
new2=("Three answers are proved. On the null cones the constraints are ordinary differential equations along the generators, "
"and data localised in an angular band exist exactly ([[prop:loc-cones]], [[lem:loc-cone-in]]); when the band avoids the "
"axes they have a development in the double-null gauge on a neighbourhood of the two cones, with or without dust, equal "
"to the background outside a slightly wider band: without smallness, on a neighbourhood that depends on the data and "
"unique in the gauge among solutions that equal the background near the axes ([[thm:civp-large]]), and, for data near the "
"background's, on an explicit neighbourhood and with an estimate ([[thm:loc-cone-development]]). Data near the "
"background's need not be localised away from the axes: they have a development in that gauge on the whole rectangle "
"spanned by the two cones, with an estimate, unique in the gauge among nearby solutions ([[thm:loc-axis]]). On Σ_τ0 the "
"constraints split, after Rácz")
out['n2']=wrap(new2)
# item 3: ch83 paragraph after prop:loc-cones
i,old=find(c83,'When these cone data carry no dust',8); out['o3']=(i+1,old)
new3=("[[thm:loc-cone-development]] develops these cone data, completed on 𝒞_in by [[lem:loc-cone-in]], when they are near the "
"background's and their band avoids the axes, with or without dust: on the explicit neighbourhood G_* of the two cones "
"there is a class solution in the gauge [[eq:loc-double-null]] that induces them, with an estimate, equal to the "
"background outside a slightly wider band and unique in the gauge near the background off the axes. Every small "
"perturbation of the shell on 𝒞_out ∩ {3 < v < 4.5} or of the packet on 𝒞_in ∩ {5.7 < u < 7.2}, and every small density "
"added in the band, supported away from the axes, is of this kind, with v_1 = 4.5 and u_1 = 7.2 "
"([[lem:loc-cone-strips]]~(c)). Near the background's the restriction to a band can be dropped: cone data given as in "
"[[prop:loc-cones]] and [[lem:loc-cone-in]] with no restriction of their supports in angle, their metrics on the spheres "
"and their densities smooth through the axes, among them every small perturbation of the shell and of the packet at "
"once and every small density added on either cone, the axes included, have a development in the gauge "
"[[eq:loc-double-null]] on the whole rectangle [0,~7.2]~×~[0,~4.5] in which the two dusts cross, with an estimate, "
"unique in that gauge among nearby solutions ([[thm:loc-axis]], [[cor:loc-axis-cones]]). Without smallness, these cone "
"data, completed on 𝒞_in in the gauge b = 0 ([[def:civp-large-data]]), have a development in the gauge "
"[[eq:loc-double-null]] on a neighbourhood {min(u, v) ≤ δ} of the two cones whenever their band avoids the axes; among "
"them, when the background is defined on [0,~u_1]~×~[0,~v_1] for some v_1 > 4.5 and u_1 > 7.2, are every perturbation of "
"the shell or of the packet of any amplitude for which e^ϕ stays positive and every density added in the band. That "
"development equals the background outside a slightly wider band and is unique in the gauge among solutions that equal "
"the background near the axes ([[thm:civp-large]]); the number δ depends on the data. For vacuum data of any size, "
"before the shell (v_1 < 3) and on 𝒞_in before the packet (u_1 < 5.7), a development near the two cones exists also by "
"[CTG23, Theorem 1.1] ([[thm:std-ctg-neighbourhood]]), which gives neither uniqueness in the gauge nor localisation. No "
"development is asserted for cone data that are not near the background's at an axis, for data of finite regularity or "
"for densities that are not smooth ([[rem:loc-axis-scope]]), and no other result of this paper uses these developments.")
out['n3']=wrap(new3)
# item 4: Tier 1 rem:loc-cone-scope (ii)
i,old=find(t1,"background, which reach the axes, are carried there by the background itself.",5); out['o4']=(None,old)
new4=("background, which reach the axes, are carried there by the background itself. For data whose perturbation reaches an "
"axis this proof fails: at an axis the augmented system is not local, and its Cauchy theory ([[thm:class-stability]]) "
"needs lateral boundaries adapted to the dust. Near the background's such data are developed on the whole rectangle, "
"with uniqueness in the gauge among nearby solutions, by a reduction that keeps the closure of the Raychaudhuri "
"equation at the axes ([[thm:loc-axis]]); (d) gives uniqueness near the axes only among solutions that equal the "
"background there. (iii) *Regularity.* The data are smooth and near the background's in C^m, m = 6k + 21. Densities")
out['n4']=wrap(new4)
# item 4b: (iv)
i,old=find(t1,'achieves the prescribed initial data." (iv) *The domain.*',3); out['o4b']=(None,old)
new4b=(old.replace('\n',' ')+" That rectangle is reached by [[thm:loc-axis]] when the background is defined on it with a "
"margin, as the background of [[sec:bg-data]] is on [0,~7.2]~×~[0,~4.5] ([[lem:loc-axis-rectangle]], "
"[[cor:loc-axis-cones]]).")
out['n4b']=wrap(new4b)
# item 5: rem:loc-cone-local-scope last sentence
i,old=find(t1,"b(0, 0, ϑ) on N_o; it is the identity on N_o and off the band;",4); out['o5']=(None,old)
new5=("b(0, 0, ϑ) on N_o; it is the identity on N_o and off the band; and the C^(m_1) norms of the new functions are bounded "
"in terms of the C^(m_1 + 1) norms of the old ones. A statement with no background, the data being prescribed up to the "
"axes, needs a local theory of the augmented system at the axes for data that are not near a known solution there, and "
"is not given in this paper: [[thm:loc-axis]] solves the reduced problem through the axes about the background only, "
"and its statement of dependence on the past faces of a double-null rectangle ([[lem:loc-axis-dependence]]), which needs "
"no smallness, gives uniqueness and not existence.")
out['n5']=wrap(new5)
# item 7: ch81
i,old=find(c81,"be the graphs z = h(r) through the points of the axis near that point, each solving",4); out['o7']=(i+1,old)
new7=("be the graphs z = h(r) through the points of the axis near that point, each solving [[eq:class-leaf-volterra]] with "
"H_L~:=~H_L[Θ_A], the formula of step (1) of [[lem:class-planar-shear]] with Θ_A in place of Θ, the spatial part p_A^Σ "
"of p_A in place of ∇_Σ u, p_A(n) in place of n(u), the sign that of p_A(∂_z), and the trace of K_Σ taken over the "
"γ3-orthogonal complement of p_A^Σ in TM3 in place of TΣ_L. That plane is fixed by p_A at each point, so H_L[Θ_A] is a "
"function of the point, as [[lem:class-volterra]] requires; when p_A is the differential of a phase it is the tangent "
"plane of the level set of the phase through the point, and H_L[Θ_A] is the formula of step (1) for that level set. "
"The leaves exist and are unique by [[lem:class-volterra]], and for U near ů they are C¹-close to the leaves of ů and "
"foliate a neighbourhood of the axis. Let σ[U] at a point be the planar shear [[eq:class-shear-leaf]] of")
out['n7']=wrap(new7)
# item 8: ch03
i,old=find(c03,"  construction of that background does not decide ([[cor:vlasov-two-dust]]); and exactly localised vacuum data",1); out['o8']=(i+1,old)
new8=("construction of that background does not decide ([[cor:vlasov-two-dust]]); developments in the double-null gauge "
"of data on the two null cones through the corner sphere of the explicit two-dust background of [[sec:bg-data]], "
"localised in an angular band away from the axes, with or without dust and without smallness, on a neighbourhood of "
"the two cones that depends on the data, localised and unique in the gauge among solutions equal to the background "
"near the axes ([[thm:civp-large]]), and, for data near the background's, on an explicit neighbourhood with an "
"estimate ([[thm:loc-cone-development]]) and, whether or not their band avoids the axes, on the whole rectangle "
"of the two cones in which the two dusts cross, [0,~7.2]~×~[0,~4.5], with an estimate and unique in the gauge among "
"nearby solutions ([[thm:loc-axis]], [[cor:loc-axis-cones]]); and exactly localised vacuum data")
out['n8']=wrap(new8,indent='  ',first='  ')
# item 9: ch90
i,old=find(c90,"small amplitude when the first-order part perturbs the extrinsic curvature alone ([[thm:charge-sign]]).",1); out['o9']=(i+1,old)
new9=("small amplitude when the first-order part perturbs the extrinsic curvature alone ([[thm:charge-sign]]). On the two null "
"cones through the corner sphere, data localised in an angular band exist exactly, with or without dust "
"([[prop:loc-cones]], [[lem:loc-cone-in]]); when the band avoids the axes they have a development in the double-null "
"gauge on a neighbourhood {min(u, v) ≤ δ} of the cones, without smallness, equal to the background outside a slightly "
"wider band and unique in the gauge among solutions that equal the background near the axes ([[thm:civp-large]]); δ "
"depends on the data, and for data near the background's the neighbourhood is explicit and the solution carries an "
"estimate ([[thm:loc-cone-development]]). Cone data near the background's, localised in angle or not, have a "
"development on the whole rectangle of the two cones, [0,~7.2]~×~[0,~4.5], in which the two dusts cross, with an "
"estimate and unique in the gauge among nearby solutions ([[thm:loc-axis]], [[cor:loc-axis-cones]]). Developments of "
"cone data that are not near the background's at an axis are not established ([[rem:loc-axis-scope]]).")
out['n9']=wrap(new9)
import json
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
for k,v in out.items():
    txt=v[1] if isinstance(v,tuple) or isinstance(v,list) else v
    ls=txt.split('\n')
    print('==',k, v[0] if isinstance(v,(tuple,list)) else '', max(len(l) for l in ls))
    print(txt)
