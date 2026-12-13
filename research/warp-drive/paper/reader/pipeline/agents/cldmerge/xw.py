import json
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/crosswalk/'
rows=json.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cldmerge/rows.json'))
def load(f):
    t=open(R+f,encoding='utf-8').read(); assert t.endswith('\n')
    return [l.split('\t') for l in t[:-1].split('\n')]
def save(f,L):
    for r in L: assert len(r)==4,r
    open(R+f,'w',encoding='utf-8').write('\n'.join('\t'.join(r) for r in L)+'\n')
def idx(L,lab):
    i=[k for k,r in enumerate(L) if r[0]==lab]; assert len(i)==1,lab; return i[0]
X=load('81-class-system.tsv')
# changed rows in chapter 81
r=X[idx(X,'lem:class-leaf-differences')]
r[1]='paper/reader/proofs/P-CLD.md@5c0c1bfd:202; '+r[1]
r[2]+='; proof P-CLD (statement and proof replaced)'
r[3]=('ů any smooth state; (a) for σ², at every order, spacetime derivatives for families; (b) from '
      'lem:class-leaf-states (c); (c) the leaves, ∂_(z0)^j δh in L²(I; H^(k+2−j)), j ≤ 2, used by def:class-adapted; the '
      'zero order by the radial form (R-P-CIVP4 Major 5); the definitions of the leaves, with P-CIVP3\'s reading of H_L, moved '
      'before lem:class-leaf-states'
      '; Step 1: for a family Stein\'s operator in x on each slice, a reflection in τ and mollification in (τ, x); '
      'last statement: u_A a phase in the class (P-CLD review A, B)')
r=X[idx(X,'lem:class-leaf-reference')]
r[1]+='; paper/reader/proofs/P-CLD.md@5c0c1bfd (Placement 2–4, 10, 11)'
r[3]+=('; one definition of state (before lem:class-leaf-states); V smooth up to the closure of 𝒰_(r_*); (a), (b) '
       'are lem:class-leaf-differences with ů := V; (o), (b′) with the lower bounds for −g⁻¹(dτ, dτ) and g on TΣ_τ (P-CLD)')
X[idx(X,'lem:class-planar-shear')][3]+='; bound stated for σ², step (5) by the Cartesian form of χ̸ (P-CLD Placement 8)'
X[idx(X,'ch:class-system')][3]+=('; opening paragraph: the square of the planar shear (P-CLD Placement 9); after '
    'prop:class-flat-model, the recovery for σ in L² and σ² in H^k (P-CLD Placement 12)')
for lab in ('def:class-adapted','thm:class-stability'):
    X[idx(X,lab)][3]+='; lem:class-leaf-differences (c), and (a) for σ² at every order, cited (P-CLD Placement 5, 6)'
# new rows
i=idx(X,'lem:class-planar-shear'); assert X[i+1][0]=='lem:class-leaf-differences'
X[i+1:i+1]=[list(f) for f in rows[:8]]
j=idx(X,'lem:class-leaf-differences'); assert X[j+1][0]=='rem:class-leaf-numerics'
X[j+1:j+1]=[list(f) for f in rows[8:]]
save('81-class-system.tsv',X)
Y=load('83-localised-data.tsv')
Y[idx(Y,'lem:loc-lens-dependence')][3]+=('; δ ≤ δ_0 of lem:class-leaf-differences with r_* := 1/2, finitely many axis '
    'points, χ_Z at the scale δ (P-CLD Placement 13)')
Y[idx(Y,'sec:loc-axis-leaves')][3]+='; H_L[V] as defined before lem:class-leaf-states (P-CLD Placement 14)'
Y[idx(Y,'lem:loc-axis-system')][3]+='; (a) for σ² (P-CLD Placement 7)'
save('83-localised-data.tsv',Y)
print(len(X),len(Y))
