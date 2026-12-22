"""R-WPP: WPP's S_F projection (section 5.3) re-derived, beside a projection by cells and an estimate of the store's memory.
Inputs: WPP's end-to-end outputs at K = 50 (S/wpp/out/e2e_*_K50*.json) and SLAB-G's section 5.1 (refinements at K = 200,
800 and the cells made by the K = 800 step, which runs S_F alone).  Arithmetic only; every output is an estimate."""
import json, sys, os
S = sys.argv[1]
cases = [('(1, D_A)', 's1_-2.0', 'e2e_s1_-2.0_K50_SF.json', (9504 + 2522, 40795 + 9844), 47337),
         ('(2, D_A)', 's2_-2.0', 'e2e_s2_-2.0_K50.json', (4171 + 2390, 17086 + 9517), 24379),
         ('(1, D*)', 's1_-1.1', 'e2e_s1_-1.1_K50_SF.json', (12354 + 2575, 53076 + 10018), 52448),
         ('(2, D*)', 's2_-1.1', 'e2e_s2_-1.1_K50_SF.json', (6416 + 2446, 34342 + 9361), 58294)]
B = 6 * (15 + 15 + 60) * 8          # bytes a cell: six kept names, lower and upper ends on 15 x nodes, 4 corners x 15
out = []
for nm, tag, fn, (r200, r800), c800 in cases:
    row = json.loads(open(os.path.join(S, 'wpp/out', fn)).readline())
    ref, w = row['ref'], row['wpp']
    nref = sum(ref['nref']); builds = w['stats']['builds']; spb = w['cpu'] / builds
    cap = 1024
    wc800 = w['cells'] / ref['cells'] * c800
    while cap < wc800:
        cap *= 2
    out.append(dict(case=nm, stub_ref_K50=nref, stub_cells_K50=ref['cells'], wpp_cells_K50=w['cells'], builds=builds,
                    s_per_build=round(spb, 4), builds_per_stub_ref=round(builds / nref, 3),
                    report_K200_s=round(builds / nref * r200 * spb), report_K800_s=round(builds / nref * r800 * spb),
                    stub_cells_per_ref_K50=round(ref['cells'] / nref, 2), stub_cells_per_ref_K800=round(c800 / r800, 2),
                    bycells_K800_s=round(builds / ref['cells'] * c800 * spb),
                    wpp_cells_K800_est=round(wc800), store_MB_exact=round(wc800 * B / 1e6), store_MB_doubling=round(cap * B / 1e6)))
print(json.dumps(out, indent=1))
