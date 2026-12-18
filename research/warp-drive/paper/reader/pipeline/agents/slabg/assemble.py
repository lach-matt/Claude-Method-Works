"""assemble S/reader/reports/SLAB-G.md from the section files, with the file table of §7 (md5 measured now)"""
import hashlib, os, subprocess, glob
G = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(G)
OUT = os.path.join(S, 'reader', 'reports', 'SLAB-G.md')
md5 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()
tables = subprocess.run(['python3', 'mk_tables.py'], cwd=G, capture_output=True, text=True, env=dict(os.environ, SFX='_valw.json')).stdout
t_cases, rest = tables.split('@@SLACK@@', 1); t_slack, rest = rest.split('@@SIDES@@', 1); t_sides, t_cost = rest.split('@@COST@@', 1)
t_slack = '####' + t_slack.rstrip() + '\n'; t_sides = '####' + t_sides.rstrip() + '\n'
parts = [open(os.path.join(G, 'rep_0.md')).read(), open(os.path.join(G, 'rep_1.md')).read(), open(os.path.join(G, 'rep_2.md')).read(),
         open(os.path.join(G, 'rep_3.md')).read(), open(os.path.join(G, 'rep_4_head.md')).read(),
         open(os.path.join(G, 'rep_4_cases.md')).read().replace('<<TABLES>>', t_cases),
         open(os.path.join(G, 'rep_4_disc.md')).read().replace('<<SIDES>>', t_sides),
         open(os.path.join(G, 'rep_5.md')).read().replace('<<SLACK>>', t_slack).replace('<<COST>>', t_cost.strip() + '\n'), open(os.path.join(G, 'rep_6.md')).read()]
FILES = [
 ('slabg.py', 'geometry, exact incidence, slabs (uniform, by_density), IV, SlabMax B&B, iv_sum_up'),
 ('integrals.py', 'Assembly (weights, brackets, leafmax), S_F, S_M (options), Lines, S_norm, r_w, r_M (+ε_M)'),
 ('provider.py', 'the interface; GridFloatProvider (FLOAT stub, leaf pieces), FuncProvider, BallProvider'),
 ('phi.py', 'PLRate: exact Fraction primitive of the piecewise-linear rates (copied from rig5w)'),
 ('ball.py', 'Ball arithmetic (RIG-FAST layer, copied from rig5w)'),
 ('selftest.py', 'the selftests of §3'),
 ('validate.py', 'the validation of §4 (S_F, S_M)'),
 ('validate_r.py', '𝔯, ε, ε_M against the evaluator (needs ev/sgdump2_*; not run)'),
 ('retroT.py', 'the refined quadrature T, T at 8 and 16 pieces, and T on the evaluator\'s rows (§4.6)'),
 ('runvalW.sh', 'the validation runner (one case per call, under a timeout)'),
 ('mk_tables.py', 'the tables of §4 and §5'),
 ('assemble.py', 'assembles this report from its parts'),
 ('diag_mix.py', 'S_F slack against the slab placement (§5)'),
 ('diag_smu.py', 'S_M slack, uniform against equal-mass slabs, current code (§5)'),
 ('diag_y2.py', 'the 𝔜₂ option diagnosis (§2.4, §5)'),
 ('diag_bb.py', 'B&B depth limits on option brackets (§5)'),
 ('diag_fac.py', 'per-factor and per-slab slack (§5)'),
 ('diag_w.py', 'the weight factoring at K = 50, first version (§5.3)'),
 ('diag_fac3_s1A.log', 'the decomposed selection at (1, D_A), K = 50 (§5.3)'),
 ('ev/levelM_sg.py', 'copy of S/comb27/levelM_dz.py (38c26247) that writes ev/sgdump_*.npz'),
 ('ev/levelM_sg2.py', 'second patch: also the 𝔯/ε arrays (for validate_r; not run)'),
 ('ev/chainD.sh', 'the four dump runs'), ('ev/chainE.sh', 'the 𝔯/ε dump runs (not run)'),
 ('TRANSCRIPTION.md', 'the transcription working file (§1 is its edited form)'),
 ('NOTES.md', 'the build log'),
 ('selftest_leaf.log', 'the full selftest run (49 checks)'), ('selftest_leafonly.log', 'the leaf checks (2)'),
]
for f in sorted(glob.glob(os.path.join(G, 'sgdump_*_valw.json'))) + sorted(glob.glob(os.path.join(G, 'sgdump_*_val.json'))) \
        + sorted(glob.glob(os.path.join(G, '*_mix.json'))) + sorted(glob.glob(os.path.join(G, '*_smu50.json'))):
    b = os.path.basename(f)
    FILES.append((b, 'validation, equal-mass slabs' if b.endswith('_valw.json') else 'validation, uniform slabs, first version' if b.endswith('_val.json')
                  else 'S_F slab-placement sweep' if b.endswith('_mix.json') else 'S_M uniform vs equal-mass, K = 50'))
for f in sorted(glob.glob(os.path.join(G, 'ev', 'sgdump_*.npz'))):
    rec = any(t in os.path.basename(f) for t in ('t0.00561258', 't0.00187086', 't0.0042972', 't0.00128916'))
    FILES.append(('ev/' + os.path.basename(f), 'evaluator dump' + (' at the record key (used)' if rec else ' at another t₁ of the same run (not used)')))
sec7 = ['## 7. Files (all in `S/slabg/`, S = the session scratchpad; md5 measured at assembly)', '',
        '| file | what | md5 |', '|---|---|---|']
for f, w in FILES:
    p = os.path.join(G, f)
    if os.path.exists(p):
        sec7.append('| `%s` | %s | `%s` |' % (f, w, md5(p)))
txt = '\n\n'.join(x.rstrip('\n') for x in parts) + '\n\n' + '\n'.join(sec7) + '\n'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w').write(txt)
print(OUT, md5(OUT), len(txt.splitlines()), 'lines')
