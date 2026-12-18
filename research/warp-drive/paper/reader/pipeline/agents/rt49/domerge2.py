R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
M='merged/chapters/'
P=open(R+'proofs/P-T49.md').read().split('\n')
def L(a,b): return '\n'.join(P[a-1:b])
def rep(f,old,new):
    s=open(M+f).read(); c=s.count(old); assert c==1,(f,old[:70],c); s=s.replace(old,new); open(M+f,'w').write(s)
sec=L(1,370)
def srep(old,new):
    global sec; c=sec.count(old); assert c==1,(old[:60],c); sec=sec.replace(old,new)
# in-section fixes
srep("""polynomials. This section decides them""","""polynomials. This section decides them""")
srep("""of the h at which (C2), (C3) or (C4) fails, and a point of 𝖹₁ ∖ 𝖹₁′ is one at which two distinct real roots of some
P_l, or of C, have sum 2k for an integer k ∈ [3, 51].""","""of the h at which (C2), (C3) or (C4) fails, and a point of 𝖹₁ ∖ 𝖹₁′ is one at which two distinct roots of some P_l,
or of C, that are not complex conjugates of each other, have sum 2k for an integer k ∈ [3, 51].""")
srep("""2(s − 2)(3s − 8) is −4.56 at""","""2(s − 2)(3s − 8) is 4.56 at""")
srep("""ι = 59/20, x = 0.0185 give |R₂ᵉ| < 1070, |R₂⁰| < 4310, |R₃ᵉ| < 43, |R₃⁰| < 38. Hence""","""ι = 59/20, x = 0.0185 give |R₂ᵉ| < 1070 and |R₂⁰| < 4310, while R₃ᵉ = ι(ι − 2)(ι − 1)²(ι + 1) and R₃⁰ = (3 − ι)R₃ᵉ,
with each factor at most its value at 59/20, resp. at 21/10 for 3 − ι, give |R₃ᵉ| < 43 and |R₃⁰| < 38. Hence""")
srep("""κ ≥ κ₀. By [[lem:s14-half-plane-count]] with Ω = [κ₀, ∞) the number""","""κ ≥ κ₀. By [[lem:s14-half-plane-count]] with Ω = [κ₀, ∞) × {10⁻⁶} the number""")
# remove rem:t49-count (lines 319-361) 
cnt=L(319,361)+'\n'
srep(cnt,'')
open('sec_fixed.md','w').write(sec)
# text 3
rep('33-s14-constraint-damping.md',L(559,561),L(565,568))
old4="""ε_ind(h) < 40h/13 of [[lem:ec-lb-ind]], which is the smaller for h ≤ 6.309·10⁻⁹. [[cor:s14-eps-ind-point]] shows that
the upper bound δ_50 is attained at the end h = 10⁻⁶ of the interval on which ε_ind is
defined."""
new4="""ε_ind(h) < 40h/13 of [[lem:ec-lb-ind]], which is the smaller for h ≤ 6.309·10⁻⁹. [[cor:s14-eps-ind-point]] shows that
the upper bound δ_50 is attained at the end h = 10⁻⁶ of the interval on which ε_ind is defined; no positive lower
bound for ε_ind holds on any subinterval of (0, 10⁻⁶] of length 2·10⁻⁹ with the countable set 𝖹 removed
([[prop:t49-vector]]), and the point h = 10⁻⁶ itself lies outside 𝖹 ([[thm:t49-point]])."""
rep('33-s14-constraint-damping.md',old4,new4)
s=open(M+'33-s14-constraint-damping.md').read(); s=s+'\n'+sec+'\n'; open(M+'33-s14-constraint-damping.md','w').write(s)
old2="*Used in* [[lem:s14-vector-distance]].\n\n### The trace and determinant numerators on Tangherlini space"
new2="*Used in* [[lem:s14-vector-distance]].\n\n"+L(372,532)+"\n\n### The trace and determinant numerators on Tangherlini space"
rep('96-tables.md',old2,new2)
rep('34-s15-linearised.md',L(583,583),L(587,589))
new6="""strip −101 ≤ Re ≤ 5. No root of P_l with hκ > 70, κ = l(l + 2), has real part in [2, 51] ([[cor:t49-right]]). The
roots of real part below −101 (the ι^C_(·,≪) − 1 and the gauge roots −l, 1 − l, 2 − l, 2 − ι^Υ of large degree) are
simple as well: (C1)–(C4) of [[sec:iii-f1-1]] hold at h = 10⁻⁶ and Z_exc is empty there, so every indicial root of
L̂_b(0) is simple at each type and degree at which it occurs ([[thm:t49-point]]), and N(L̂_b(0), ·)⁻¹ has only simple
poles, by the argument for the poles in the proof below."""
rep('71-explicit-constants.md',L(593,596),new6)
old7="""the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Every number of this
chapter that depends on the point is stated at it. For h ∈ 𝖧 the theorems use only 0 < ε_ind(h) ≤ δ_50
"""
new7="""the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Its damping and
gauge parameters avoid the countable exclusions: h = 10⁻⁶ ∉ 𝖹, and the set Z_exc of [[prop:iii-f1-2-3]] (e) is empty
at h = 10⁻⁶ ([[thm:t49-point]]). Every number of this chapter that depends on the point is stated at it. For h ∈ 𝖧
the theorems use only 0 < ε_ind(h) ≤ δ_50
"""
rep('71-explicit-constants.md',old7,new7)
old9="these the bound 7 serves, and their exact multiplicities, which this paper does not decide, are not needed. So the\n"
new9="these the bound 7 serves, and their exact multiplicities, which are 1 ([[thm:t49-point]]), are not needed. So the\n"
rep('71-explicit-constants.md',old9,new9)
old10="""x ≤ 70 the roots are enclosed by [[lem:s14-sextic-small]] and [[lem:s14-sextic-large]]; for x > 70 this paper locates
the roots of P_l only in {Re ι > 2} with no real root in (2, 5], and shows those of real part at most 5 simple, which
suffices for every statement above but leaves the largest l contributing a pole below real part 5 unevaluated. This
section does not determine the multiplicities of the indicial roots of real part at most 0 or in (4, 5]: they are 1
at real part in [−101, 5] ([[prop:is-mult]]) and at most 7 everywhere ([[prop:iii-f1-2-3]] (b)). Nor does it
determine L of [[cor:sp-lstar]] (a), which lies in [39, 50] ([[prop:is-logs]]); l_* = 50 is admissible for every
value of L in that range."""
new10="""x ≤ 70 the roots are enclosed by [[lem:s14-sextic-small]] and [[lem:s14-sextic-large]]; for x > 70 no root of P_l has
real part in [2, 51] ([[cor:t49-right]]), so every pole of real part at most 5 comes from a degree with x ≤ 70. Every
indicial root of L̂_b(0) is simple at each type and degree at which it occurs ([[thm:t49-point]]). This section does
not determine L of [[cor:sp-lstar]] (a), which lies in [39, 50] ([[prop:is-logs]]); l_* = 50 is admissible for every
value of L in that range."""
rep('71-explicit-constants.md',old10,new10)
print('ok')
