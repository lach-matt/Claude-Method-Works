import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
M='merged/chapters/'
P=open(R+'proofs/P-T49.md').read().split('\n')
def L(a,b): return '\n'.join(P[a-1:b])
def rep(f,old,new):
    s=open(M+f).read(); assert s.count(old)==1,(f,old[:60],s.count(old)); s=s.replace(old,new); open(M+f,'w').write(s)
# text 3
rep('33-s14-constraint-damping.md',L(559,561),L(565,568))
# text 4 (corrected, on the current text)
old4="""ε_ind(h) < 40h/13 of [[lem:ec-lb-ind]], which is the smaller for h ≤ 6.309·10⁻⁹. [[cor:s14-eps-ind-point]] shows that
the upper bound δ_50 is attained at the end h = 10⁻⁶ of the interval on which ε_ind is
defined."""
new4="""ε_ind(h) < 40h/13 of [[lem:ec-lb-ind]], which is the smaller for h ≤ 6.309·10⁻⁹. [[cor:s14-eps-ind-point]] shows that
the upper bound δ_50 is attained at the end h = 10⁻⁶ of the interval on which ε_ind is defined; no positive lower
bound for ε_ind holds on any subinterval of (0, 10⁻⁶] of length 2·10⁻⁹ with the countable set 𝖹 removed
([[prop:t49-vector]]), and the point h = 10⁻⁶ itself lies outside 𝖹 ([[thm:t49-point]])."""
rep('33-s14-constraint-damping.md',old4,new4)
# text 1
s=open(M+'33-s14-constraint-damping.md').read(); assert s.endswith('([[thm:t49-point]]).\n')
s=s+'\n'+L(1,370)+'\n'; open(M+'33-s14-constraint-damping.md','w').write(s)
# text 2
old2="*Used in* [[lem:s14-vector-distance]].\n\n### The trace and determinant numerators on Tangherlini space"
new2="*Used in* [[lem:s14-vector-distance]].\n\n"+L(372,532)+"\n\n### The trace and determinant numerators on Tangherlini space"
rep('96-tables.md',old2,new2)
# text 5
rep('34-s15-linearised.md',L(583,583),L(587,589))
# text 6 (as proposed)
rep('71-explicit-constants.md',L(593,596),L(600,603))
# text 7 (corrected)
old7="""the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Every number of this
chapter that depends on the point is stated at it. For h ∈ 𝖧 the theorems use only 0 < ε_ind(h) ≤ δ_50
"""
new7="""the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Its damping and
gauge parameters avoid the countable exclusions: h = 10⁻⁶ ∉ 𝖹, and the set Z_exc of [[prop:iii-f1-2-3]] (e) is empty
at h = 10⁻⁶ ([[thm:t49-point]]). Every number of this chapter that depends on the point is stated at it. For h ∈ 𝖧
the theorems use only 0 < ε_ind(h) ≤ δ_50
"""
rep('71-explicit-constants.md',old7,new7)
print('merged')
