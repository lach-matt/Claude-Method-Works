R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/71-explicit-constants.md'
s=open(R).read()
old="""modification ([[sec:iii-d2-1]]). So the computational point is a point at which the formulas of the proof can be
evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Every number of this chapter that
depends on the point is stated at it. For h ∈ 𝖧 the theorems use only 0 < ε_ind(h) ≤ δ_50 ([[prop:np-10-52]] (iii)),"""
print('count',s.count(old))
new="""modification ([[sec:iii-d2-1]]). So the computational point is a point at which the formulas of the proof can be
evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Its damping and gauge parameters
avoid the countable exclusions: h = 10⁻⁶ ∉ 𝖹, and the set 𝖹_exc of [[prop:iii-f1-2-3]] (e) is empty at h = 10⁻⁶
([[thm:t49-point]]). Every number of this chapter that depends on the point is stated at it. For h ∈ 𝖧 the theorems
use only 0 < ε_ind(h) ≤ δ_50 ([[prop:np-10-52]] (iii)),"""
open('newtexts.txt','w').write(new+'\n')
for o in ["these the bound 7 serves, and their exact multiplicities, which this paper does not decide, are not needed. So the\n",
"""x ≤ 70 the roots are enclosed by [[lem:s14-sextic-small]] and [[lem:s14-sextic-large]]; for x > 70 this paper locates
the roots of P_l only in {Re ι > 2} with no real root in (2, 5], and shows those of real part at most 5 simple, which
suffices for every statement above but leaves the largest l contributing a pole below real part 5 unevaluated. This
section does not determine the multiplicities of the indicial roots of real part at most 0 or in (4, 5]: they are 1
at real part in [−101, 5] ([[prop:is-mult]]) and at most 7 everywhere ([[prop:iii-f1-2-3]] (b)). Nor does it
determine L of [[cor:sp-lstar]] (a), which lies in [39, 50] ([[prop:is-logs]]); l_* = 50 is admissible for every
value of L in that range."""]:
    print('count',s.count(o), s[:s.find(o)].count('\n')+1)
