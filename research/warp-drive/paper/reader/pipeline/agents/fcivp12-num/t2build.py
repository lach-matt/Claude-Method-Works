import sys,re
D='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fcivp12-num/'
sys.path.insert(0,D)
from wrap import wrap
orig=open(D+'P-CIVP2.orig.md',encoding='utf-8').read()
head=open(D+'head2.txt',encoding='utf-8').read()
# wrap head: paragraphs are single lines; displays start with 4 spaces
out=[]
for line in head.split('\n'):
    if line.startswith('    ') or line.startswith('#') or len(line)<=120:
        out.append(line)
    else:
        out.append(wrap(line))
head='\n'.join(out)
H='#### The reduced system in a double-null frame {#sec:civp-large-frame}\n'
assert head.endswith(H) or head.endswith(H.rstrip('\n'))
body=orig[orig.index(H)+len(H):]
s=head.rstrip('\n')+'\n'+body
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit('count %d for: %r'%(n,old[:90]))
    s=s.replace(old,new)
def reppar(start,end,newpar):
    """replace text from start-anchor to end-anchor (inclusive) by wrapped newpar"""
    global s
    a=s.index(start); b=s.index(end,a)+len(end)
    assert s.count(start)==1
    s=s[:a]+wrap(newpar)+s[b:]
def joinpar(start,end):
    a=s.index(start); b=s.index(end,a)+len(end)
    return ' '.join(s[a:b].split('\n'))
# B1 nit 6
p=joinpar('with ∇ the connection of h and ∇_i := ∇_(e_i).','another one.')
p=p.replace('∇_i := ∇_(e_i). We write','∇_i := ∇_(e_i). These are not the quantities of the same names in [[sec:loc-cone-proof]]. We write')
reppar('with ∇ the connection of h and ∇_i := ∇_(e_i).','another one.',p)
# B3
rep('(b) Let cone data be given. Define on 𝒞_out','(b) Let cone data on Q1 be given. Define on 𝒞_out')
# B4-B6
a=s.index('*What is required of [[pending:civp-tier1-local]].*')
b=s.index('**Proposition {#prop:civp-large-corner}**')
s=s[:a]+s[b:]
st=joinpar('**Proposition {#prop:civp-large-corner}**','q̊_out) at the points with ϑ ∉ [κ, π/2 − κ].')
st=st.replace('Let m be the regularity index of [[pending:civp-tier1-local]] and κ ∈ (0, π/8].',
   'Let m := 114, the regularity index m_1 = 12k + 42 of [[prop:loc-cone-local]] for k = 6, and κ ∈ (0, π/8].')
assert 'm := 114' in st
reppar('**Proposition {#prop:civp-large-corner}**','q̊_out) at the points with ϑ ∉ [κ, π/2 − κ].',st)
pr=('*Proof.* Choose d ∈ (0, 1] such that the open set 𝒪 of the notation at the beginning of this section contains the '
 'points within 4d of Q1 in each coordinate. In the notation of [[prop:loc-cone-local]], with Q := Q1, k := 6, η := κ, '
 'λ_u := l_u and λ_v := l_v, the background is g_e = −2e^(2σ_e) du dv + R_e² dΩ₃² with e^(2σ_e) := 2Ω² and R_e := R, '
 'solving [[eq:two-dust-limit]] on 𝒪 ∩ {u ≥ 0, v ≥ 0}, and the given functions are data of that proposition, with '
 'ϰ_1 = ½ ln γ_ϑ, ϰ_2 = A_c, ϰ_3 = A_s: the C^m norm of ϰ_1 − ϰ̊_1 is half that of ln γ_ϑ − ln γ̊_ϑ, so each difference '
 'has C^m norm at most Λ. That proposition gives the solution, with σ depending only on κ, Λ, d and bounds for the '
 'background on the points within 4d of Q1. ∎')
reppar('*Proof.* This is the development theorem of [[pending:civp-tier1-theorem]]','the remaining steps of that proof apply unchanged. ∎',pr)
# B7
t=joinpar('**Theorem {#thm:civp-large}**','the following hold.')
t=t.replace('Let cone data be given ([[def:civp-large-data]])','Let cone data on Q1 be given ([[def:civp-large-data]])')
assert 'cone data on Q1 be given' in t
reppar('**Theorem {#thm:civp-large}**','the following hold.',t)
# B8 signs of densities
old8=joinpar('Likewise on 𝒞_in its f₄-components are f̄₄ and','along {u = const, ϑ = const}.')
new8a=('Likewise on 𝒞_in its f₄-components are f̄₄ and its f₃-components the solution of [[lem:civp-large-data]] (b) (i), '
 'b vanishing there.')
assert old8.startswith(new8a[:60])
new8b=('*The signs of the densities.* The components q_in and q_out of F are nonnegative on 𝒮_δ × (0, π/2). Let (u′, v′) ∈ '
 '𝒮_δ and ϑ′ ∈ (0, π/2). Since 𝒮_δ is a past set, the segments [0, u′] × {v′} and {u′} × [0, v′] lie in it. The '
 'component b of F is smooth on 𝒮_δ × (0, π/2) and vanishes at the angles outside [ϑ_a − η0, ϑ_b + η0], where F = f̊; '
 'so the constant functions ϑ_a − η0 and ϑ_b + η0 solve dϑ/du = b(u, v′, ϑ), and by uniqueness the solution ϑ(·) with '
 'ϑ(u′) = ϑ′ stays in [ϑ_a − η0, ϑ_b + η0] if ϑ′ lies there, and is constant otherwise. It therefore exists on all of '
 '[0, u′], with values in (0, π/2), and c(u) := (u, v′, ϑ(u)) is an integral curve of D_3 = ∂_u + b∂_ϑ. By the '
 'equation D_3q_in = −e^α χ̲ q_in of [[eq:civp-large-system]], (q_in ∘ c)′ = −(e^α χ̲ q_in) ∘ c, so')
new8c='    q_in(u′, v′, ϑ′) = q_in(0, v′, ϑ(0)) exp(−∫_0^(u′) (e^α χ̲)(c(u)) du).'
new8d=('At u = 0, q_in is a component of f̄₃, the q_in of the data, which is nonnegative; so q_in(u′, v′, ϑ′) ≥ 0. Likewise '
 'the equation ∂_vq_out = −e^α χ q_out gives q_out(u′, v′, ϑ′) = q_out(u′, 0, ϑ′) exp(−∫_0^(v′) (e^α χ)(u′, v, ϑ′) dv), '
 'and q_out(u′, 0, ϑ′) is a component of f̄₄, the q_out of the data, which is nonnegative.')
a=s.index('Likewise on 𝒞_in its f₄-components are f̄₄ and'); b=s.index('along {u = const, ϑ = const}.',a)+len('along {u = const, ϑ = const}.')
s=s[:a]+wrap(new8a)+'\n\n'+wrap(new8b)+'\n\n'+new8c+'\n\n'+wrap(new8d)+s[b:]
# B9
p9=joinpar('*Step 4: F is geometric.*','of them, 𝒯 = [0, l1] × [0, l2].')
p9n=p9.replace('Where F is geometric, (g_F, v, u, q_in, q_out) is a class solution in the gauge, by that proposition.',
 'Where F is geometric, (g_F, v, u, q_in, q_out), extended by (g0, q̊_in, q̊_out) to the axes, is a class solution in the '
 'gauge, by that proposition, the densities being nonnegative and F being f̊ off [ϑ_a − η0, ϑ_b + η0].')
assert p9n!=p9
reppar('*Step 4: F is geometric.*','of them, 𝒯 = [0, l1] × [0, l2].',p9n)
# B10
p10=joinpar('**Remark {#rem:civp-large-domain}**','bounded or measure-valued.')
p10=p10.replace('[[pending:civp-tier1-theorem]] gives','[[thm:loc-cone-development]] gives')
assert 'pending' not in p10
reppar('**Remark {#rem:civp-large-domain}**','bounded or measure-valued.',p10)
# B11
p11=('**Remark {#rem:civp-large-beyond}** (What the theorem adds.) With [[thm:civp-large]], the cone data of '
 '[[sec:loc-cones]] that are localised in a band away from the axes have developments without any smallness. With '
 'u_1 = 7.2 and v_1 = 4.5, which are admissible ([[lem:civp-large-rectangle]] (a)), every perturbation of the shell on '
 '𝒞_out ∩ {3 < v < 4.5} and of the packet on 𝒞_in ∩ {5.7 < u < 7.2}, together or apart, and every density added in the '
 'band, of any amplitude for which the factors e^ϕ stay positive on [0, 4.5] and on [0, 7.2], gives cone data on Q1 '
 '([[lem:civp-large-free]] (a)) and so has a development. Such data exist with densities of every amplitude: the '
 'density of the shell may be multiplied by 1 + c with −1 ≤ c ≤ 76, and that of the packet by 1 + c with −1 ≤ c ≤ 4.5, '
 'c a smooth function of ϑ with compact support in the band, and densities of any supremum may be added on short enough '
 'intervals ([[lem:civp-large-rectangle]] (b)). The development contains the strip {u ≤ δ} along all of 𝒞_out ∩ {v ≤ '
 'v_1} and the strip {v ≤ δ} along all of 𝒞_in ∩ {u ≤ u_1}, so the dust on the cones lies in it; it is in the '
 'double-null gauge of the class, with u and v the phases of the two families; it is localised, equal to the background '
 'outside {ϑ_a − η0 ≤ ϑ ≤ ϑ_b + η0}, so that localisation on the cones is localisation of a spacetime; and it is unique '
 'in the gauge among solutions that equal the background near the axes. For vacuum cone data (v_1 < 3 and u_1 < 5.7, '
 'the densities zero), [CTG23, Theorem 1.1] ([[thm:std-ctg-neighbourhood]]) gives a vacuum development for data of any '
 'size; the theorem adds the double-null gauge, uniqueness in it, and localisation. Compared with '
 '[[thm:loc-cone-development]], smallness is dropped and uniqueness holds among all solutions that equal the background '
 'near the axes, not only near the background; the neighbourhood is not explicit and no estimate of the solution is '
 'given.')
reppar('**Remark {#rem:civp-large-beyond}**','no estimate of the solution is\ngiven.',p11)
open(D+'P-CIVP2.stage1.md','w',encoding='utf-8').write(s)
print('stage1 ok', s.count('pending'))
