"""R-W-L2: apply M1 to the fixed copy. Usage: fix_floors.py RC_DEEP_FLOOR RC_COVQ_FLOOR (log10, full precision)."""
import sys, math
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
f = S + '/rwl2/W-L2.fixed.md'; t = open(f).read()
rcd, rcc = float(sys.argv[1]), float(sys.argv[2])
WD_RC, WC_RC = 11.407537533, 11.402906096          # RC7cr's deep and covq W (records, 9 decimals)
def dn6(x): return math.floor(x * 1e6) / 1e6
RCD = '%.6f (deep − %.6f)' % (dn6(rcd), WD_RC - rcd); RCC = '%.6f (W − %.6f)' % (dn6(rcc), WC_RC - rcc)
rep = []
rep.append(("""   −0.1892 and −0.1858 against W-DEC's lowest, +0.1051 and +0.1091 over the records. It sits 0.0434 above the point floor
   and 0.0737 above the node floor (both FLOAT as floors). At W, 𝔨_rec leads 𝔤₁C_S^h by 0.109 decades.""",
"""   −0.1892 and −0.1858 against W-DEC's lowest, +0.1051 and +0.1091 over the records. It sits 0.0003 above its own
   setting's point floor taken at the top cells of its own query (%s and %s) and 0.0737 above the node floor (both FLOAT
   as floors). At W, 𝔨_rec leads 𝔤₁C_S^h by 0.109 decades. [R-W-L2 M1]""" % ('%.6f' % dn6(11.401882440854564), '%.6f' % dn6(rcc))))
rep.append(("""   V0x −0.0677. On those three the refinement setting's W already meets its point floor in six of the seven runs (the
   maximum sits at the x = 1 edge of D^κ), and `covq` goes 0.004 lower.""",
"""   V0x −0.0677. On all four rate sets the deep and `covq` W sit at one cell at the x = 1 edge of D^κ, and wherever the
   points were taken there the refinement setting's W meets its point floor to 0.0003–0.0007; `covq` goes 0.004 lower,
   and on the evaluator's rates its own point floor is 0.0003 below it. [R-W-L2 M1]"""))
rep.append(("""both FLOAT as floors: the point floor (the same proved code at several hundred points of the top query cells; a maximum
over points is a lower bound on the supremum for these choices) and the node floor (at the 12,150 evaluator nodes inside
D^κ).""",
"""both FLOAT as floors: the point floor (the same proved code at several hundred points of a query's top cells, for that
query's setting; a maximum over points is a lower bound on the supremum for these choices) and the node floor (at the
12,150 evaluator nodes inside D^κ). After REF the point floor was taken at REF 5's top cells, which in four of the ten
finals do not hold W's cell; §5 gives the floors at the deep and `covq` queries' own top cells. [R-W-L2 M1]"""))
old5_start = t.index('| point floor after REF (max of the proved code at 950 points of the top query cells; FLOAT as a floor)')
old5_end = t.index('| rates, leaf | lowest W (`covq`) | deep query | point floor after REF | node floor after REF |')
new5 = """| point floor of the `covq` setting at the `covq` query's own top cells (425 points inside D^κ; FLOAT as a floor; R-W-L2) | 11.401882 (W − 0.000298) | %s |
| deep query (the refinement setting) | 11.406815 | 11.407538 |
| point floor of the refinement setting at the deep query's own top cells (425 points; FLOAT as a floor; R-W-L2) | 11.406521 (deep − 0.000293) | %s |
| point floor after REF (950 points of REF 5's top cells, which do not hold W's cell; FLOAT as a floor) | 11.358767 | 11.359495 |
| node floor after REF (the 12,150 evaluator nodes inside D^κ; FLOAT as a floor) | 11.328491 (W − 0.073690) | 11.329172 (W − 0.073734) |
| W-DEC's node floor (its setting) | 11.538899 | 11.536153 |

(a) and (d) lower the node floor itself (by 0.210 and 0.207 decades), so the lowest W now sits 0.137 and 0.133 decades
below W-DEC's node floors and 0.0737 above its own. In all ten finals the deep and `covq` W sit at one cell at the x = 1
edge of D^κ (t −0.03627 to −0.03603, s 0.94287 to 0.94336, x 0.99951 to 1), between nodes. The floors after REF were taken
at REF 5's top eight cells, and on the evaluator's rates (all three leaves) those are interior cells (t −0.0539 to
−0.0234; best point t −0.049, s 0.903, x 0.653) that do not hold W's cell. The 0.0434 between W and those floors is
therefore not the query's cell part; an earlier version of this section said it was. Taken at the queries' own top cells
(wdrun2.py with R-W-L2's switches points_deep and points_covq), the best point is at the edge (t −0.036197, s 0.942920,
x 0.999951), and each setting's W is at its floor: at WPF's leaf the refinement setting's floor is 0.000293 below the
deep W and the `covq` setting's floor (each point its own order-2 enclosure) 0.000298 below the lowest W, and at RC7cr's
leaf %.6f and %.6f. Of W's 0.0737 above the node floor, 0.0734 lies between the nodes and the best point at the edge (the
maximum between the nodes, FLOAT) and 0.0003 is the query's cell part. At the lowest W the zeroth-order term 𝔤₁C_S^h is
0.109 decades below 𝔨_rec, so first-order levers alone can lower W by at most 0.109 decades at that cell before the
zeroth order leads. [R-W-L2 M1]

The other rate sets show the same, which the earlier version set against the evaluator's rates as a contrast. With WPE's
depth-2 rates, V0 and V0x, REF 5's top cells hold the edge cell in six of the seven runs (t −0.036, s 0.943, x 0.9996 to
0.9998), and there the refinement setting's point floor is within 0.0003 to 0.0007 of that setting's W at the deep
query. `covq` (each query cell's own order-2 enclosure) is a different setting, and its W falls 0.0040 to 0.0043 below
that point floor, as at the evaluator's rates (0.0043 at WPF's leaf, against the floor at the deep query's top cells).
The exception is V0x at WPE's leaf, whose REF 5 top cells also miss the edge (best point at x 0.952), so that floor is
0.0054 below the deep stage. The node floor is at the same node in every case.

""" % (RCC, RCD, WD_RC - rcd, WC_RC - rcc)
t = t[:old5_start] + new5 + t[old5_end:]
# drop the old paragraphs (now replaced) if any remain between the new text and the second table
rep.append(("""| rates, leaf | lowest W (`covq`) | deep query | point floor after REF | node floor after REF |
|---|---|---|---|---|
| WPE's depth-2, present pin | 11.578594 | 11.583228 | 11.582574 | 11.469160 |
| WPE's depth-2, RW1's rule row | 11.581451 | 11.586071 | 11.585416 | 11.471800 |
| WPE's depth-2, WPE's leaf | 11.581431 | 11.586049 | 11.585395 | 11.471764 |
| V0, present pin | 11.293680 | 11.298314 | 11.298012 | 11.192397 |
| V0, WPE's leaf | 11.296518 | 11.301135 | 11.300834 | 11.195001 |
| V0x, present pin | 11.334442 | 11.339076 | 11.338449 | 11.230525 |
| V0x, WPE's leaf | 11.337279 | 11.341897 | 11.336473 | 11.233129 |""",
"""| rates, leaf | lowest W (`covq`) | deep query | point floor after REF | REF 5's top cells hold W's cell | node floor after REF |
|---|---|---|---|---|---|
| evaluator's, WPE's leaf | 11.405019 | 11.409636 | 11.361634 | no | 11.331094 |
| WPE's depth-2, present pin | 11.578594 | 11.583228 | 11.582574 | yes | 11.469160 |
| WPE's depth-2, RW1's rule row | 11.581451 | 11.586071 | 11.585416 | yes | 11.471800 |
| WPE's depth-2, WPE's leaf | 11.581431 | 11.586049 | 11.585395 | yes | 11.471764 |
| V0, present pin | 11.293680 | 11.298314 | 11.298012 | yes | 11.192397 |
| V0, WPE's leaf | 11.296518 | 11.301135 | 11.300834 | yes | 11.195001 |
| V0x, present pin | 11.334442 | 11.339076 | 11.338449 | yes | 11.230525 |
| V0x, WPE's leaf | 11.337279 | 11.341897 | 11.336473 | no | 11.233129 |"""))
rep.append(("""4. **What is left of W.** On the evaluator's rates the lowest W is 0.0434 above its point floor on the refinement
   setting; on the other rates that setting is at its point floor (six runs of seven). At every W cell 𝔨_rec leads
   𝔤₁C_S^h by 0.109 to 0.112 decades,""",
"""4. **What is left of W.** On every rate set the deep and `covq` W sit at one cell at the x = 1 edge of D^κ, and where
   the point floor was taken there each setting's W is at it to a few 10⁻⁴ decades (the refinement setting 0.0003 to
   0.0007, `covq` 0.0003 on the evaluator's rates; §5, R-W-L2 M1): a deeper query has nothing left to give. At every W
   cell 𝔨_rec leads 𝔤₁C_S^h by 0.109 to 0.111 decades,"""))
rep.append(("""5. With phi-file rates the maximum sits at the x = 1 edge of D^κ, between nodes, and on the refinement setting the
   point floor leaves nothing to gain there (§5); a lower W on those rates needs a better setting, as `covq` is.""",
"""5. On every rate set, the evaluator's included, the maximum sits at the x = 1 edge of D^κ, between nodes, and each
   setting's point floor leaves almost nothing to gain there (§5); a lower W needs a better setting, as `covq` is, or
   other choices. [R-W-L2 M1]"""))
for a, b in rep:
    assert t.count(a) == 1, a[:80]
    t = t.replace(a, b)
open(f, 'w').write(t); print('applied', len(rep) + 1, 'edits; RC7cr', RCD, RCC)
