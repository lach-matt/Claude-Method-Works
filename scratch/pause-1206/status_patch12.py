import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a))
    t=t.replace(a,b)
def bullet(s):
    l=textwrap.wrap(s,width=118,break_long_words=False,break_on_hyphens=False)
    return '- '+l[0]+'\n'+''.join('  '+x+'\n' for x in l[1:])
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
rep('## Work in progress (2026-12-06, 11:35 UTC)','## Work in progress (2026-12-06, 13:15 UTC)')
i=t.index('- R-PHI-C, since 11:30 UTC'); j=t.index('- SLAB-G',i)
t=t[:i]+bullet('PHI-G, since 13:15 UTC: production\'s ĝ as the background of the 𝒢^Φ code (the four elements of layout B, '
 'each in its own chart, with the blend of the appendix), tested end to end on a small case of the rule and on segment '
 '0\'s element file; and, for each case, the elements with a point in the tilted domain, which alone need targets.')+ \
 bullet('PHI-F, since 13:15 UTC: the 𝒢^Φ code made fast and tight enough for the full runs: the reader\'s form of ρ⁻¹ '
 'checked at the hottest cells and on the second chart, wider cells in t, σ and x, and a faster path at the case μ in '
 'which the small words are bounded rather than built, with a proof of the bound; target about 520 CPU-hours for the '
 'inputs to 𝒞_f, against 1,440.')+t[j:]
rep('- The reference rerun s1C_r (layout B, M = 184): 12 of 30 columns done, about 4.6 h per column.',
    '- The reference rerun s1C_r (layout B, M = 184): 13 of 30 columns done, about 4.7 h per column.')
add=('R-PHI-C (notes/reviews/R-PHI-C.md): confirmed with the fixed copy (0 major, 6 minor, 9 notes), adopted. The cliff '
 'in t is mainly the way ρ⁻¹ was formed, as a reciprocal of R⁴; formed as √72 (R⁻¹)⁴, the same quantity enclosed, the '
 'loss at t half-width 2⁻⁴ falls from ×155 to ×1.6 and from ×24,400 to ×4.6 at the two cells measured, so the 2⁻⁵ rule '
 'may go once this is checked at the hottest cells (PHI-F). PHI-C\'s F2 is corrected: the float code\'s shortfall at μ = 1 '
 'is real but no printed pin rests on it. ')
rep('so a faster path is needed before that run. PORT-B','so a faster path is needed before that run. '+add+'PORT-B')
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
