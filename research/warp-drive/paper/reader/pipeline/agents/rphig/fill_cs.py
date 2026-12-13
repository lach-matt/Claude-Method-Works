"""R-PHI-G: fill the Csmall figures into sec6 (TRACEC), the findings (M5), the verdict (VCOST) and vals.json (mem_*).
usage: python3 fill_cs.py  (reads code_fix/t_trace_Csmall.log; refuses if the run did not complete)"""
import re, json, os
R = os.path.dirname(os.path.abspath(__file__))
log = open(R + '/code_fix/t_trace_Csmall.log', encoding='utf-8').read()
m = re.search(r'gphi_cells ([\d.]+) CPU-s \(([\d.]+) per cell\); background ([\d.]+); phic own ([\d.]+); stages (\{[^}]*\}).*?Gmax k3 ([\d.e+-]+); peak RSS (\d+) MB', log)
assert m, 'Csmall did not complete'
cpu, pc, bg, own, stages, gmax, peak = m.groups()
st = eval(stages)
gb = '%.2f' % (int(peak) / 1000)
diag_blend = float(re.search(r"'t_blend': ([\d.]+)", log).group(1))
wall = float(re.search(r'wall ([\d.]+) s', log).group(1))
gmaxs = '%.3g' % float(gmax)
V = dict(CS_CPU=cpu, CS_PC=pc, CS_BG=bg, CS_OWN=own, CS_PEAK=gb + ' GB', CS_RES='completes; 𝒢^Φ_3 up to ' + gmaxs,
         CS_FITS='fits in ' + gb + ' GB')
t = open(R + '/tracec_tmpl.txt', encoding='utf-8').read()
for k, v in V.items():
    assert t.count('⟦%s⟧' % k) == 1, k; t = t.replace('⟦%s⟧' % k, v)
t += ('\n\n**What the worst batch costs.** On the synthetic blocks scaled by 10⁻⁶ the corner batch costs %s CPU-s, %s per cell: '
      'phic\'s own stages %s (stage 1 %.1f, stage 2t %.1f) and the background %s, where an interior rectangle\'s batch takes '
      '39–42 (the paired trace); the background\'s cost does not depend on the amplitudes, and its blend at the corner is the '
      'expensive part (one `cell_jets` call spent %.0f CPU-s in the blend). §6\'s arithmetic allows 120 per corner side batch; '
      'even if all of the %s were surcharge, the element\'s average would rise by 2 × (%s − 120)/1,296 = %.2f CPU-s per cell, so '
      '18–23 stands. At 0.2 of a core the batch took %.0f minutes of wall time (n9). Its peak, %s GB, is above §5\'s 1.5–1.8 '
      '(m5). On tB2\'s blocks, which are small, the background takes 3.1 and phic\'s own stages 148.0 (stage 1 51.3, stage 2t '
      '96.2).' % (cpu, pc, own, st['stage1'], st['stage2t'], bg, diag_blend, bg, bg, 2 * (float(bg) - 120) / 1296, wall / 60, gb))
s6 = open(R + '/sec6.md', encoding='utf-8').read()
assert s6.count('⟦TRACEC⟧') == 1; s6 = s6.replace('⟦TRACEC⟧', t)
open(R + '/sec6.md', 'w', encoding='utf-8').write(s6)

M5 = ('§5 gives "1.5–1.8 GB for batches of 8–12 cells" from interior batches: t_prof\'s phic rows are interior, and its strip '
      'and corner row is `cell_jets` alone (0.74 GB). The recipe\'s worst batch, 12 side-A cells meeting the corner, where phic '
      'carries the corner\'s Taylor models through `Side` and stage 2, was not measured, and PHI-G\'s synthetic set-up cannot '
      'measure it: phic refuses that batch on t_prof\'s blocks (`TMK pow: range reaches 0`, an artefact of independent random '
      'neighbours, §6). Measured at production size with the synthetic amplitudes × 10⁻⁶ it peaks at %s GB, above the 1.5–1.8 '
      'printed (1.51 GB on tB2); it fits, so not M, but the figure is not the worst batch\'s.' % (gb,))
M5FIX = ('Give the measured worst batch and say that the synthetic blocks take only interior batches through phic (fixed copy: '
         'Summary and §5). `--batch 12` stands for (1, D_A). The D* estimate (2.0–2.3 GB at batch 12) is scaled from interior batches, '
         'so a D* corner batch of 12 could reach about 2.5 GB: keep `--batch 8` there and measure a corner batch on the pilot.')
f = open(R + '/sec_findings.txt', encoding='utf-8').read()
for k, v in (('M5', M5), ('M5FIX', M5FIX)):
    assert f.count('⟦%s⟧' % k) == 1, k; f = f.replace('⟦%s⟧' % k, v)
N10 = ('| n10 | n | report 377 (§9 item 2) | "Pilot the widths first … two batches": the pilot of §7 (`--batches 2`: side A '
       'first, cells in index order) reaches the corner in (2, 2) only, the ξ-strip in (2, 1), the v-strip in (1, 2), and '
       'neither strip in (1, 1) (`t_pilot_kinds.py`). On tB2 the corner batch\'s 𝒢^Φ_3 is 277 against the strip pilot\'s '
       '8.27, so the corner can set an element\'s number, and a comparison of widths read on (1, 1) would not see it. | Say '
       'which cells the pilot reaches and read the comparison in (2, 2), or pilot a corner batch of each element (fixed copy, '
       '§9 item 2). |')
anchor = [l for l in f.splitlines() if l.startswith('| n9 |')]
assert len(anchor) == 1; f = f.replace(anchor[0], anchor[0] + '\n' + N10)
open(R + '/sec_findings.txt', 'w', encoding='utf-8').write(f)

vt = open(R + '/verdict.txt', encoding='utf-8').read()
VC = ('phic\'s own stages cost the same on either background, so production\'s ĝ adds only its own calls, and the recipe\'s worst '
      'batch, 12 cells at the corner, fits, in %s GB at production size, above the 1.5–1.8 printed (m5)' % gb)
assert vt.count('⟦VCOST⟧') == 1; vt = vt.replace('⟦VCOST⟧', VC).replace('n1–n9 are wording', 'n1–n10 are wording')
open(R + '/verdict.txt', 'w', encoding='utf-8').write(vt)

vals = json.load(open(R + '/vals.json'))
vals['mem_summary'] = ('The recipe\'s worst batch, 12 side-A cells meeting the corner, measured at production size with the '
    'synthetic amplitudes scaled by 10⁻⁶: %s GB, above the interior batches\' 1.5–1.8 (`S/rphig/code_fix/t_trace.py Csmall`); on tB2\'s own blocks 1.51 GB. With '
    't_prof\'s amplitudes phic refuses that batch (`TMK pow: range reaches 0`): independent random neighbours make G′ − G_ij as '
    'large as the perturbation itself, so this set-up takes only interior batches through phic.' % gb)
vals['mem_long'] = ('For (1, D_A) the worst batch is now measured: 12 cells at the corner, %s GB at production size (synthetic '
    'amplitudes × 10⁻⁶; above the 1.5–1.8 GB of the interior batches) and 1.51 GB on tB2, so `--batch 12` stands there. The D* estimate above '
    'was scaled from interior batches: the corner batch\'s peak is above theirs, so a D* corner batch of 12 could reach about 2.5 GB; `--batch 8` there stands, and a corner batch is to be measured on the pilot.' % gb)
vals['pilot'] = ('[R-PHI-G] The pilot of §7 (`--batches 2`: side A first, cells in index order) reaches the corner in (2, 2) only, '
    'the ξ-strip in (2, 1), the v-strip in (1, 2), and neither strip in (1, 1) (`S/rphig/code_fix/t_pilot_kinds.py`). On tB2 '
    'the corner batch\'s 𝒢^Φ_3 is 277 against 8.27 on the strip pilot, so the corner can set an element\'s number: read the '
    'comparison in (2, 2), or pilot a corner batch of each element.')
json.dump(vals, open(R + '/vals.json', 'w'), ensure_ascii=False, indent=1)
print('filled: peak', gb, 'GB; cpu', cpu, 'bg', bg, 'own', own, 'gmax', gmaxs)
