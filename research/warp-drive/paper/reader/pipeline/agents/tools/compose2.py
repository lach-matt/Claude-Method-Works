import sys, json
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/tools')
from wrapx import wrap as _w
def wrap(*a,**k): return _w(*a,**k).replace('~',' ')
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
def L(p): return open(R+p,encoding='utf-8').read().split('\n')
c83=L('chapters/83-localised-data.md'); c81=L('chapters/81-class-system.md'); c03=L('chapters/03-theorems.md'); c90=L('chapters/90-scope.md')
def old(Ls,start,n):
    idx=[i for i,l in enumerate(Ls) if l.startswith(start)]
    assert len(idx)==1,(start,len(idx))
    i=idx[0]; return [i+1,'\n'.join(Ls[i:i+n])]
J=lambda t:' '.join(t.split())
out={}
# 2
out['o2']=old(c83,"background's, on an explicit neighbourhood and with an estimate ([[thm:loc-cone-development]]). On Σ_τ0 the",2)
out['n2']=wrap("background's, on an explicit neighbourhood and with an estimate ([[thm:loc-cone-development]]). Data near the "
 "background's need not be localised away from the axes: they have a development in that gauge on the whole rectangle "
 "spanned by the two cones, with an estimate, unique in the gauge among nearby solutions ([[thm:loc-axis]], "
 "[[cor:loc-axis-cones]]). On Σ_τ0 the constraints split, after Rácz")
# 3a
out['o3a']=old(c83,"added in the band, supported away from the axes, is of this kind, with v_1 = 4.5 and u_1 = 7.2 ([[lem:loc-cone-strips]]",2)
assert out['o3a'][1].split('\n')[1].endswith('have a')
out['n3a']=wrap("added in the band, supported away from the axes, is of this kind, with v_1 = 4.5 and u_1 = 7.2 "
 "([[lem:loc-cone-strips]]~(c)). Near the background's the restriction to a band can be dropped: cone data given as in "
 "[[prop:loc-cones]] and [[lem:loc-cone-in]] with no restriction of their supports in angle, their metrics on the spheres "
 "and their densities smooth through the axes, among them every small perturbation of the shell and of the packet at once "
 "and every small density added on either cone, the axes included, have a development in the gauge [[eq:loc-double-null]] "
 "on every rectangle [0,~7.2]~×~[0,~v_1], among them [0,~7.2]~×~[0,~4.5], in which the two dusts cross, with an estimate, "
 "unique in that gauge among nearby solutions ([[thm:loc-axis]], [[cor:loc-axis-cones]]). Without smallness, the cone "
 "data localised in a band, completed on 𝒞_in in the gauge b = 0 ([[def:civp-large-data]]), have a")
# 3b
out['o3b']=old(c83,"asserted for cone data that differ from the background's near an axis, for data of finite regularity or for densities",2)
out['n3b']=wrap("asserted for cone data that differ from the background's near an axis and are not near the background's "
 "([[rem:loc-axis-scope]]), for data of finite regularity or for densities that are not smooth, and no other result of "
 "this paper uses these developments.")
out['n3b_shell']=wrap("asserted for cone data that differ from the background's near an axis and are not near the background's "
 "([[rem:loc-axis-scope]]), for data of finite regularity or for densities that are not smooth, except finitely many null "
 "shells along leaves of the two cones and data that are smooth except across such leaves, which [[thm:loc-shells]] "
 "develops slab by slab with [[thm:civp-large]] and [[thm:loc-cone-development]]; no result of the other chapters uses "
 "these developments.")
# 4
out['o4']=old(c83,"background, which reach the axes, are carried there by the background itself. For data whose perturbation reaches an axis",5)
assert out['o4'][1].endswith('Densities')
out['n4']=wrap("background, which reach the axes, are carried there by the background itself. For data whose perturbation reaches an "
 "axis this proof fails: at an axis the augmented system is not local, and its Cauchy theory ([[thm:class-stability]]) "
 "needs lateral boundaries adapted to the dust. Near the background's such data are developed on the whole rectangle when "
 "the background is defined on it with a margin, with uniqueness in the gauge among nearby solutions, by a reduction that "
 "keeps the closure of the Raychaudhuri equation at the axes ([[thm:loc-axis]]); (d) gives uniqueness near the axes only "
 "among solutions that equal the background there. (iii) *Regularity.* The data are smooth and near the background's in "
 "C^m, m = 6k + 21. Densities")
# 5
out['o5']=old(c83,"achieves the prescribed initial data.\" (iv) *The domain.*",3)
out['n5']=wrap(J(out['o5'][1])+" That rectangle is reached by [[thm:loc-axis]] when the background is defined on it with a "
 "margin, as the background of [[sec:bg-data]] is on [0,~7.2]~×~[0,~v_1] for every v_1 > 0 ([[lem:civp-large-rectangle]] "
 "(a), [[cor:loc-axis-cones]]).")
# 6
out['o6']=old(c83,"terms of the C^(m_1 + 1) norms of the old ones. A statement with no background",3)
assert out['o6'][1].endswith('not given in this paper.')
out['n6']=wrap("terms of the C^(m_1 + 1) norms of the old ones. A statement with no background, the data being prescribed up to "
 "the axes, needs a local theory of the augmented system at the axes for data that are not near a known solution there, "
 "and is not given in this paper: [[thm:loc-axis]] solves the reduced problem through the axes about the background only, "
 "and the dependence on the past faces of a double-null rectangle that its proof uses ([[lem:loc-axis-dependence]]), "
 "which needs no smallness, gives uniqueness and not existence.")
# 7
out['o7']=old(c83,"are defined. The data must equal the background's near the axes:",3)
assert out['o7'][1].endswith('or measure-valued.')
ADD7=" Cone data near the background's that differ from it at the axes are developed on the whole rectangle by [[thm:loc-axis]]."
out['n7']=wrap(J(out['o7'][1])+ADD7)
shell7=("are defined. The data must equal the background's near the axes: the band lies in (0, π/2), and cone data that differ "
 "from the background's at the axes are not treated, nor are data of finite regularity, densities that are only bounded, "
 "or measure-valued densities other than finitely many null shells along leaves of the two cones with densities smooth in "
 "angle; those, and data that are smooth except across finitely many leaves, are developed slab by slab with "
 "[[thm:civp-large]] in [[thm:loc-shells]].")
out['n7_shell']=wrap(shell7+ADD7)
# 8
out['o8']=old(c81,"be the graphs z = h(r) through the points of the axis near that point, each solving",4)
out['n8']=wrap("be the graphs z = h(r) through the points of the axis near that point, each solving [[eq:class-leaf-volterra]] with "
 "H_L~:=~H_L[Θ_A], the formula of step (1) of [[lem:class-planar-shear]] with Θ_A in place of Θ, the spatial part p_A^Σ "
 "of p_A in place of ∇_Σ u, p_A(n) in place of n(u), the sign that of p_A(∂_z), and the trace of K_Σ taken over the "
 "γ3-orthogonal complement of p_A^Σ in TM3 in place of TΣ_L. That plane is fixed by p_A at each point, so H_L[Θ_A] is a "
 "function of the point, as [[lem:class-volterra]] requires; when p_A is the differential of a phase it is the tangent "
 "plane of the level set of the phase through the point, and H_L[Θ_A] is the formula of step (1) for that level set. "
 "The leaves exist and are unique by [[lem:class-volterra]], and for U near ů they are C¹-close to the leaves of ů and "
 "foliate a neighbourhood of the axis. Let σ[U] at a point be the planar shear [[eq:class-shear-leaf]] of")
# 9
out['o9']=old(c03,"  construction of that background does not decide ([[cor:vlasov-two-dust]]); developments in the double-null gauge",6)
assert out['o9'][1].endswith('and exactly localised vacuum data')
out['n9']=wrap("construction of that background does not decide ([[cor:vlasov-two-dust]]); developments in the double-null gauge of "
 "data on the two null cones through the corner sphere of the explicit two-dust background of [[sec:bg-data]]: of data "
 "localised in an angular band away from the axes, with or without dust and without smallness, on a neighbourhood of the "
 "two cones that depends on the data, localised and unique in the gauge among solutions equal to the background near "
 "the axes ([[thm:civp-large]]), and, for such data near the background's, on an explicit neighbourhood with an estimate "
 "([[thm:loc-cone-development]]), and of data near the background's, localised in angle or not, on the whole rectangle "
 "of the two cones in which the two dusts cross, [0,~7.2]~×~[0,~4.5], with an estimate and unique in the gauge among "
 "nearby solutions ([[thm:loc-axis]], [[cor:loc-axis-cones]]); and exactly localised vacuum data",indent='  ',first='  ')
# 10
out['o10']=old(c90,"estimate ([[thm:loc-cone-development]]). Developments of cone data that differ from the background's near an axis are",2)
N10=("estimate ([[thm:loc-cone-development]]). Cone data near the background's, localised in angle or not, have a "
 "development on the whole rectangle of the two cones, [0,~7.2]~×~[0,~4.5], in which the two dusts cross, with an "
 "estimate and unique in the gauge among nearby solutions ([[thm:loc-axis]], [[cor:loc-axis-cones]]). Developments of cone "
 "data that differ from the background's near an axis and are not near the background's are not established "
 "([[rem:loc-cone-scope]], [[rem:loc-axis-scope]]).")
out['n10']=wrap(N10)
out['n10_shell']=wrap(N10+" Cone data with finitely many null shells along leaves of the two cones, with densities smooth "
 "in angle and supported in a band away from the axes, have developments that are continuous, smooth between the shells "
 "and solutions in the sense of distributions, on a neighbourhood of the cones on which the shells do not cross, and a "
 "solution continues through a crossing sphere on a small square; general measure-valued densities and shells that are "
 "not round at an axis are not treated ([[thm:loc-shells]], [[prop:loc-shell-crossing]], [[rem:loc-shell-scope]]).")
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
for k,v in out.items():
    t=v[1] if isinstance(v,list) else v
    print('==',k,v[0] if isinstance(v,list) else '',max(len(x) for x in t.split('\n')))
    print(t)
