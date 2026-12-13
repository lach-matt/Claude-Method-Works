import re
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-TR.md'
s=open(P).read()
if '### Crosswalk rows' in s: s=s[:s.index('### Crosswalk rows')].rstrip('\n')+'\n'
L=s.split('\n')
pos={}
for i,l in enumerate(L,1):
    for m in re.finditer(r'\{#([a-z]+:[a-z0-9\-]+)\}',l):
        if i<s[:s.index('### Placement')].count('\n')+1: pos.setdefault(m.group(1),i)
src=lambda k: 'paper/reader/proofs/P-TR.md@PENDING:%d'%pos[k]
rows=[
('sec:tr','transfer proof P-TR, section heading','new section, inserted before sec:ec-linear, after sec:uc-data-order.'),
('def:tr-exceptional','transfer proof P-TR, Definition (The condition (H_ε) and the set 𝖩.)',
 'new: (H_ε) asks dist ≥ ε_Υ for every h-dependent root with |ι − 1| ≤ 50; 𝖩 collects the h at which ι_B, Re ι_P (with b ≤ 50.2, or any b for n = 3) or ι_v (n ≥ 4) is within ε_Υ of an integer n ∈ [3, 51], and the h at which P_l, 123 ≤ l ≤ 142, has a multiple root.'),
('thm:tr-transfer','transfer proof P-TR, Theorem (The bounds at other values of h.)',
 'new: at h ∈ [4.76·10⁻¹¹, 10⁻⁶) ∖ 𝖩 with (h, 1/100, 1/100) admissible: the inputs (a)–(d) as at the computational point; d_NM > 2.0517·10¹⁰/μ(h); under (R_h), the bound of prop:uc-dependence at ε_K < ε_+ < μ(h) and N̄_Λ = max(N̄(h), N₁).'),
('rem:tr-scope','transfer proof P-TR, Remark (What the theorem assumes.)',
 'admissibility, (R_h) and μ(h) are decided or evaluated only at h = 10⁻⁶; N̄(h) is bounded by a multiple of h^(−1/2); no h ≤ 13ε_Υ/40 satisfies (H_ε); 𝖩 cannot be dropped.'),
('sec:tr-split','transfer proof P-TR, subsection heading','new.'),
('lem:tr-split','transfer proof P-TR, Lemma (The sextic and its derivative in h.)',
 'P_l = U + eF from lem:s14-sextic-split at ε₀ = e/h, with F_k = ϖR_k; ∂_hP_l at fixed l; 𝒬 and F at 2 + x; F₁ expanded about a.'),
('eq:tr-split','transfer proof P-TR, display','P_l = U + eF and F₁, F₂, F₃.'),
('eq:tr-dh','transfer proof P-TR, display','the h-derivative of P_l at fixed l.'),
('eq:tr-gb','transfer proof P-TR, display','𝒬(ι), 𝒬(2 + x + s) and F(2 + x) = −x g_B.'),
('eq:tr-aj','transfer proof P-TR, display','the coefficients A₀, …, A₄ of F₁(a + s).'),
('sec:tr-roots','transfer proof P-TR, subsection heading','new.'),
('lem:tr-c-v','transfer proof P-TR, Lemma (The scalar type 0 and the vector type.)',
 'ι₁ ∈ (2 + 7·10⁻⁵, 5/2) and ι_v(l, h) at every h ∈ (0, 10⁻⁶], with its integer values and its h-derivative.'),
('eq:tr-vslope','transfer proof P-TR, display','∂_hι_v.'),
('lem:tr-small','transfer proof P-TR, Lemma (The degrees with y ≤ 3/20.)',
 'form of lem:s14-sextic-small for l ≤ 122 at every h ∈ (0, 10⁻⁶], uniform in h; uses lem:ec-lb-ind at l = 2.'),
('lem:tr-large','transfer proof P-TR, Lemma (The degrees with y ≥ 3/20.)',
 'form of lem:s14-sextic-large and lem:s14-sextic-count (b) uniform in h: Rouché discs about 2 + x, a and ζ, with two tables; for b ≥ 56 and h ≥ h_m, ι_P within ϱ of ζ by a convex majorant.'),
('lem:tr-slopes','transfer proof P-TR, Lemma (The roots move fast at the integers.)',
 '∂_hι_B ≥ 0.98κ, ∂_h Re ι_P ≥ 2κ/5 (also for b ≥ 56 near real part 3), ∂_hι_v ≥ 0.99κ near the integers.'),
('sec:tr-inputs','transfer proof P-TR, subsection heading','new.'),
('prop:tr-eps','transfer proof P-TR, Proposition (The number ε_ind(h).)',
 '(H_ε) and ε_ind(h) ≥ ε_Υ off 𝖩 on [4.76·10⁻¹¹, 10⁻⁶]; no h ≤ 13ε_Υ/40 satisfies (H_ε).'),
('prop:tr-inputs','transfer proof P-TR, Proposition (The other three inputs.)',
 'prop:is-iota, prop:is-logs (c), prop:is-mult, lem:sp-roots, thm:sp-spectrum (b) and cor:sp-lstar (a)–(c) at h; simplicity from the location lemmas and h ∉ 𝖩.'),
('sec:tr-lambda','transfer proof P-TR, subsection heading','new: the exponent set Λ at h.'),
('def:tr-excess','transfer proof P-TR, Definition (The roots below 3 and the least excess.)',
 'new: Z(h), Z₃(h), the least excess μ(h), the count N̄(h) and the condition (R_h); at h = 10⁻⁶ they are Z₃, μ_Z, N̄_Λ and cor:t49-right.'),
('lem:tr-z3','transfer proof P-TR, Lemma (The roots below 3 at h.)',
 'new: form of lem:is-z3 (a), (c) at h ∉ 𝖩 under (R_h); Z₃(h) finite, fewer than 426 + 2.7177h^(−1/2) elements, Σ y² < 426 + 0.90257h^(−1/2).'),
('prop:tr-lambda','transfer proof P-TR, Proposition (The set Λ at h.)',
 'new: prop:is-lambda, thm:is-gap and prop:is-count (a) at h; (G) iff ε_K < μ(h); N_Λ ≤ N̄(h) < 4.961·10¹⁴ + 1.0155·10¹²h^(−1/2).'),
('sec:tr-proof','transfer proof P-TR, subsection heading','new; the proof of thm:tr-transfer.'),
('sec:tr-exceptional','transfer proof P-TR, subsection heading','new.'),
('prop:tr-measure','transfer proof P-TR, Proposition (The size of 𝖩.)',
 'finitely many intervals and points, total length below 1.698·10⁻¹¹; the multiple roots by prop:t49-simple.'),
('prop:tr-fail','transfer proof P-TR, Proposition (The bound fails near a crossing.)',
 'if ε_ind(h) < 1.99·10⁻²⁸, d_acc > 3(1 − 2.1·10⁻⁸)/ε_ind(h)² > 7.5755·10⁵⁵, by lem:ec-lb-rounds; h_c = 1/1001992 ∈ 𝖩.'),
('prop:tr-mu-small','transfer proof P-TR, Proposition (The least excess has no positive lower bound.)',
 'new: μ(h) → 0 as h decreases to some h_μ ∈ (5·10⁻⁷, 10⁻⁶), through ι_B(390, h) + 356327𝔡₀ + 1116082𝔡₁; the lower bound tends to infinity there.'),
]
def wrap(t,W=118):
    import re as _r
    B=_r.compile(r'^(\+ |- |\* |> |#|=|\|)')
    out=[];cur=''
    for w in t.split(' '):
        if cur and len(cur)+1+len(w)>W:
            if B.match(w+' '):
                a,_,last=cur.rpartition(' ')
                out.append(a); cur=last+' '+w
            else:
                out.append(cur); cur=w
        else: cur=w if not cur else cur+' '+w
    out.append(cur); return out
txt=['### Crosswalk rows','',
"New rows for the crosswalk table of [[ch:explicit-constants]], one per label, each given as its four fields (label;",
"location in this file; name; note), to be written with tab separators:",'']
bad=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
for n,(k,name,note) in enumerate(rows,1):
    ls=wrap('Row %d. %s; %s; %s; %s'%(n,k,src(k),name,note))
    for a,b in zip(ls,ls[1:]): assert not bad.match(b),b
    txt+=ls+['']
txt+=wrap("Notes for existing rows: ch:explicit-constants (opening states the transfer, text 2); rem:ec-point-outside (text 3); rem:ec-lb-unbounded (text 4); rem:uc-data-order-limits (text 8); in the crosswalk table of [[ch:theorems]], the list of further results (text 5); in that of [[ch:scope]], sec:scope-constants (text 6); in that of [[ch:s14]], rem:s14-eps-ind-scope (text 7).")
assert set(k for k,_,_ in rows)==set(pos), (set(pos)^set(k for k,_,_ in rows))
open(P,'w').write(s.rstrip('\n')+'\n\n'+'\n'.join(txt)+'\n')
print(pos)
