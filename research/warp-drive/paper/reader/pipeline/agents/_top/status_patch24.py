import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='(2, D_A) was mid-run at the hand-back; (1, D*) and (2, D*) follow.'
assert s.count(a)==1
s=s.replace(a,a+""" PHI-F (notes/reports/PHI-F.md; its reader R-PHI-F running): the 𝒢^Φ inputs to 𝒞_f now cost about 290 CPU-h
over both seeds' 30,528 cells, against 1,440 (target about 520), by words of length two or more taken in Ball
arithmetic, the eight q in one pass, one recomputation removed and the zero rows skipped in stage 2, under two lemmas
with proofs; the fast path loosens 𝒢^Φ by at most 1.31 %. ρ⁻¹ is now the per-cell minimum of the two rigorous forms,
never worse at the 54 cell and site pairs measured, and removes the t-width cliff (chart B, the 2⁻⁴ cell from ×6.8 to
×1.12). The μ = 1 run is estimated at 37 to 70 CPU-h. Every change is behind a switch whose old setting reproduces
the adopted code. Seventeen ordinary sites at μ = 1 and four at the case μ remain to be measured, and PHI-F is
measuring them with the code frozen.""")
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
open(p,'w').write(t)
