- **Re-run.** `vdiag.py` at the seed-1 u* node (−1.1, 2.2136), the cell's three x-nodes x ∈ {−0.25, −0.21875, −0.1875},
  from my own gres run (`out/vdiag_r1.log`, `vdiag_r1.json`; 355 s, 191 CPU-s, 1.12 GB). Every number is the builder's:

  | p taken as | μ | k1 | k2 | k3 | 𝒢^Φ_(3) |
  |---|---|---|---|---|---|
  | the text (41 x-samples of (−1, 1)) | 1 | 64.186 | 310.79 | 3,623.8 | 8,351.7 |
  | gres (the cell's 3 x-nodes) | 1 | 48.847 | 148.37 | 623.43 | 1,973.8 |
  | the text | 10⁻⁶ | 47.453 | 111.90 | 263.66 | 693.38 |
  | gres | 10⁻⁶ | 42.877 | 101.06 | 237.90 | 625.66 |

  So at that node gres's p over the cell's three x-nodes gives ×5.81 less than the text at k3 and μ = 1 (×4.23 on
  𝒢^Φ_(3)), and ×1.108 less at μ = 10⁻⁶. The "nodes" row is gres5's v5 at the node to all printed digits (623.43).
- **But the ×5.8 belongs to the validation's three x-nodes, not to gres as the repository ran it.** P-RES2 ran gres on
  `sub2x.npz`, whose 9 x-nodes reach ±0.985. I evaluated the same node of P-RES2's lattice where its (1, D*) maximum
  sits, S1(2,1) at (−1.1, 2.2605), at all 9 of those x-nodes, with p over those 9 nodes and with p as the text takes it
  (`S/rphic/pnodes.py`, `out/pnodes.json`):

  ⟦PNODESTAB⟧

  At μ = 1 the text exceeds gres's p over the 9 nodes by ×1.17 at k3 (×1.08 at k2, ×1.02 at k1), not ×5.8. Against
  P-RES2's own printed figure at that node (gres3's v4, which splits U by the triangle inequality: 4,626.46) the text is
  ×1.101 higher at k3, **+0.042 decades**: D3's overestimate (×1.063 here) offsets more than a third of D2's shortfall.
  The supremum over x that p takes is reached far from the validation cell: P-RES2's 9 nodes out to ±0.985 recover most
  of the gap and the 41 samples out to ±0.999 the rest, while three x-nodes 1/32 apart see none of it. (The maximum of
  𝒢^Φ itself over the 9 x-nodes is at x = 0.)
- **The sentence to fix** is the summary's "at μ = 1, gres reports up to ×5.8 less than the text's definition gives".
  As stated it reads as a property of gres. It is a property of gres run with p over three adjacent x-nodes, which is
  how the validation ran it; on P-RES2's lattice, at its maximum node (the one node I measured), the shortfall from D2 is ×1.17 and the net
  shortfall of P-RES2's printed figure is ×1.10. The body's "any μ = 1 table built from gres with p over a few x-nodes"
  is right; the summary and §6 item 10 should carry the same qualifier and the 9-node figure.
- **"The enclosure's own looseness is ×2.07"** (summary and §3) is an upper estimate: 2.07 is the enclosure of the cell
  over the text's value at one node of it, and the text's supremum over the cell is at least that node's value. The
  report should say "at most ×2.07" (n1).
