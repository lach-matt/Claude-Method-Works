import sys
PREF=("+ ","- ","* ","> ","#","=","|")
def wrap(text, width=121, first="", rest=""):
    words=text.split()
    lines=[]; cur=first
    for w in words:
        cand = (cur+" "+w) if cur.strip() else (cur+w)
        if len(cand)<=width: cur=cand
        else:
            if w.startswith(PREF) or (w+" ").startswith(PREF):
                head,last=cur.rsplit(" ",1)
                lines.append(head); cur=rest+last+" "+w
            else:
                lines.append(cur); cur=rest+w
    lines.append(cur)
    return lines
def check(lines):
    for i,l in enumerate(lines):
        assert len(l)<=121,(i,len(l))
        if i>0: assert not l.startswith(PREF),(i,l[:10])
    return True
blocks={}
blocks['A']=wrap("[[thm:settling]] is proved ([[rem:ec-point-outside]]). No result of [[ch:explicit-constants]] is used in the proof of any theorem outside that chapter; the explicit indices of [[prop:ii-a1-2-4]] and [[lem:ii-a-8-5]], which [[prop:fwd-calculus]] proves, and the value N′ = 13 of [[ch:s06]], which rests on [[lem:fwd-orders]], are used only in [[ch:explicit-constants]], whose opening states both.")
blocks['B']=wrap("([[cor:layer]]). Inside the layer, for δ ∈ (0, 1/2], P > 4 and λ small, the boundary is spacelike above the band between the levels λ^(3+δ) and λ^(3−δ), and it has points of both characters on every window of length 4πλ that starts where |env| first reaches a level between λ^P and λ^(3+δ) ([[prop:layer-regions]]); on the band its character is decided up to a factor 1 ± 2λ^(1/10) in the ratio of the first-degree amplitude to the margin ([[rem:edge-criterion]]). For an envelope increasing at its edge with the hypothesis (H_N) of [[def:edge-hypotheses]] the band is decided by one switch per column ([[thm:l-24]]), and the very edge for envelopes with the edge hypotheses, which hold for env_C ([[thm:very-edge]], [[cor:edge-envelope]]). Some regularity of the edge is needed: for an explicit smooth envelope whose intervals of zeros accumulate at the edge, the boundary is spacelike throughout intervals of length 4πλ below the level λ^(3+δ), for every small λ ([[prop:edge-dips]]), and at a dip of a general envelope the criterion of [[rem:edge-criterion]] decides nothing.")
blocks['C']=wrap("perturbations that (ii) reaches, directly or through gluing uniformly in the gluing radius, are exactly those small in Hintz's class: a perturbation of order of decay a > ℓ0, where ℓ0 ∈ (3, 4) is the order of the remainders of that class fixed in [[thm:settling]], and of small enough size is reached directly, which over the admissible ℓ0 covers every a > 3 ([[cor:after-shell-every-rate]]), for 3/2 < a ≤ ℓ0 the rate does not decide, and the statement that (ii) applies up to the gluing is false for fixed size and large radius at every such a ([[thm:after-shell-reach]]).")
blocks['D']=wrap("*The constants of [[thm:settling]].* The loss d with which the Nash–Moser step is applied, at least the loss that the proof assigns to the tame estimates, and its regularity N_NM = 21d + 6, with explicit lower bounds at a parameter point that lies outside the proved set ([[thm:loss-d]]) and, there, explicit upper bounds for d and N_NM at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]); through the lower bounds, upper bounds for δ and for the modulus of the initial family at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini ([[ch:resolvent-bounds]]); and where explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).", first="- ", rest="  ")
for k,v in blocks.items():
    check(v)
    print("==",k)
    for l in v: print(len(l), l)
