# K3-DEC: cost of retol TOL on p1A after DONE.json (estimated).  Every input is printed with its source and label.
# Reads region.json (computed counts over the copied complete chunks); writes costmodel.json.
#
# Cells added by a retol pass = 8 N1 (1 + m + m^2 + ... over D levels), N1 = the leaves above (1+TOL) L at the pass's first
# refine (level-0 interior leaves N0, plus the leaves 'thr' leaves under the seam strip with k3 in ((1+TOL) L, 21,332), S),
# m = 8 p, p = the share of a refined leaf's children still above (1+TOL) L.  Three contraction cases:
#   strong   (RIG-LIE2 s2.3: 2.2-4.7x -> within 2-8 % after one halving; WP-D F4 1S: 472x -> 1.12-2.31x): D = 2, p = 1/8
#   moderate (the wrapping excess halves per level; WP-GF s3.5's interior cell is tight at level 0):  D = 3, p = 1/4
#   slow     (D = 4, p = 3/8)
# A fourth case, "no end": the true k3 exceeds (1+TOL) L on a set of positive measure; the pass then runs to maxlev with
# about 8^d growth under that set and never writes complete: true.  No figure is given for it.
# Unit costs per new cell (R-WP-PROV s5, WP-AX measured): letters 20.5 CPU-s (p1A's own chunks.log: median 21 in 32-cell
# chunks), cpl 12.7, cpf2 45.5, ax 0.002, L4 0 (042da6c7 takes a child's L4 from its parent on levels not enabled; R-WP-GF s8
# enables level 0 only), CF 0 (per element, not per cell).  High end: cpf at MMAX 3, 155.4 (R-WP-PROV s5), i.e. 189 per cell.
import json, math
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
R = json.load(open(S + '/k3dec/region.json'))
LET = 20.5; POST = 12.7 + 45.5 + 0.002; POST_HI = 12.7 + 155.4 + 0.002
KB_CELL = 1.0 + 14.0          # KB per cell: letters (p1A L00, 28 KB per 32 cells) + extras (rwpax pilot, 111 KB per 8 cells)
CASES = [('strong', 2, 1 / 8), ('moderate', 3, 1 / 4), ('slow', 4, 3 / 8)]
TOLS = [('0.08', '1.08L'), ('0.25', '1.25L'), ('0.5', '1.5L'), ('0.8', '1.8L')]
# N0: (2,1) side 0 counted (computed); (2,1) side 1 and (2,2) not yet read in full: forecast as (2,1) side 0 x [2, 4]
# (low: side 1 alone, as large as side 0 [its rows 0-1 read run at 0.97-0.98 of side 0's]; high: (2,2) as large as (2,1),
# as (1,2) is 1.04 x (1,1)).  (1,1) and (1,2) contribute 0 at every TOL here (computed: max 2,472.5 and 2,568.3).
e21 = R['elements']['2,1']
# S: leaves under the seam strip that 'thr' leaves between (1+TOL) L and 21,332 (unknown until level 1 is read):
SRANGE = {'0.08': (100, 500), '0.25': (60, 400), '0.5': (30, 300), '0.8': (10, 150)}   # estimated
out = {}
print('TOL   | N0 read | N0 all (est.) | S (est.) | case     | cells added | CPU-h letters | CPU-h post (cpf2 / MMAX3) | GB')
for tol, tag in TOLS:
    n0r = e21['tol'][tag]['n']
    n0 = (2 * n0r, 4 * n0r)
    for cs, D, p in CASES:
        m = 8 * p; f = sum(m ** k for k in range(D))
        lo = 8 * (n0[0] + SRANGE[tol][0]) * f; hi = 8 * (n0[1] + SRANGE[tol][1]) * f
        r = dict(N0_read=n0r, N0=n0, S=SRANGE[tol], case=cs, D=D, p=p, cells=(lo, hi),
                 cpu_letters_h=(lo * LET / 3600, hi * LET / 3600), cpu_post_h=(lo * POST / 3600, hi * POST_HI / 3600),
                 gb=(lo * KB_CELL / 1e6, hi * KB_CELL / 1e6))
        out['%s|%s' % (tol, cs)] = r
        print('%-5s | %7d | %4d-%-4d     | %3d-%-4d | %-8s | %6.0f-%-7.0f | %5.1f-%-6.1f | %5.1f-%-7.1f | %.2f-%.2f' % (
            tol, n0r, n0[0], n0[1], SRANGE[tol][0], SRANGE[tol][1], cs, lo, hi, r['cpu_letters_h'][0], r['cpu_letters_h'][1],
            r['cpu_post_h'][0], r['cpu_post_h'][1], r['gb'][0], r['gb'][1]))
json.dump(out, open(S + '/k3dec/costmodel.json', 'w'), indent=1)
