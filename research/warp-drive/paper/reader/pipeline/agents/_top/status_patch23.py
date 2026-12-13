import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def para(s): return '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False))
k='**Running (2026-12-11, 05:42 UTC).**'
assert t.count(k)==1
new=para("""**Done since the resumption.** WPF, (1, D_A) complete (notes/reports/WPF.md, updated in place; held for its
reader). The interim report's reading of the evaluator's factor qm_ was wrong and is corrected: it is the leaf factor
C_(E,0)(𝔶)/C_(E,0)(1,1), part of W, which the evaluator applies once at the end; the text-against-record difference
(+0.0499 decades) is unchanged. With PORT-B's proved letter-free parts in place of the stub, the text's W at (1, D_A)
rises to log10 W = 11.9285, +0.58 decades over the stub and +0.63 over the record, and every first-order quantity rises
at the 1,000 nodes (by 0.08 to 0.59 decades), none falls: the evaluator's figures are point floats at its own per-node
choices, PORT-B's are enclosures over cover cells, so neither is in error; the rise is not yet decomposed beyond
PORT-B's own cell-to-point ratios (at most 0.045 decades). What this does to the margins is for WPH's aggregate.
(2, D_A) was mid-run at the hand-back; (1, D*) and (2, D*) follow.""")
t=t.replace(k,new+'\n\n'+k)
open(p,'w').write(t)
