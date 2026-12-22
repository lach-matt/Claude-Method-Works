"""WPP: section 7 of the report (files with md5s, measured now)."""
import hashlib, os, glob
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpp/'
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
def size(p):
    n = os.path.getsize(p)
    return '%.1f MB' % (n / 1e6) if n > 1e6 else '%d B' % n if n < 1e4 else '%.0f kB' % (n / 1e3)
G = [
 ('Code', [('wpp.py', 'P1, products, WPPProvider (§2.2–2.3)'), ('wpp_tests.py', 'the selftests (§3); the command line: selftest, validate, costs'),
           ('wpp_validate.py', 'validation against the dumps (§4), costs and the store fit (§5.2)'),
           ('wpp_e2e.py', 'S_F and 𝔯_w with WPPProvider in the loop (§5.3)'), ('runjob.sh', 'one short job under the rules')]),
 ('`lib/` (copies; md5 equal to their sources)', [('lib/aleph.py', 'PORT-B `S/portb/aleph.py`'), ('lib/k3b.py', 'RIG4L2 `S/rig4l2/k3b.py`'),
           ('lib/ball.py', 'RIG-FAST, as in PORT-B, SLAB-G, RIG4L2'), ('lib/cg.py', 'PORT-B / RIG4L2'), ('lib/cg2.py', 'PORT-B / RIG4L2'),
           ('lib/phi.py', 'rig5w / SLAB-G'), ('lib/slabg.py', 'SLAB-G = R-SLAB-G code_fix'), ('lib/provider.py', 'SLAB-G = R-SLAB-G code_fix'),
           ('lib/integrals.py', 'R-SLAB-G `S/rslabg/code_fix/integrals.py`'), ('lib/sg_validate.py', 'SLAB-G `validate.py` = R-SLAB-G code_fix')]),
 ('`ev/` (evaluator runs)', [('ev/levelM_dz_ref.py', 'copy of COMB27 `levelM_dz.py`'), ('ev/levelM_wpp.py', 'the dump copy, made by mkpatch.py'),
           ('ev/mkpatch.py', 'makes levelM_wpp.py (three insertions, §2.2)'), ('ev/ceq.py', 'copy of COMB27 `ceq.py`'),
           ('ev/chain1.sh', 'one evaluator case with COMB27\'s settings'), ('ev/cpurun.py', 'child CPU, wall, peak RSS'),
           ('ev/memguard.sh', 'VmHWM guard, evaluator runs'), ('ev/memguard_e2e.sh', 'VmHWM guard, end-to-end runs'), ('ev/e2e1.sh', 'one end-to-end run'),
           ('ev/runs.log', 'run log')]),
 ('Dumps and records', [(p[len(W):], '') for p in sorted(glob.glob(W + 'ev/wppdump_*.npz')) + sorted(glob.glob(W + 'ev/levelV_*_WPP.json'))]
          + [(p[len(W):], 'SLAB-G\'s, copied') for p in sorted(glob.glob(W + 'sg/*.npz'))]),
 ('Results', [(p[len(W):], '') for p in sorted(glob.glob(W + 'out/val_*.json')) + [W + 'out/records.json', W + 'out/selftest.json']
          + sorted(glob.glob(W + 'out/costs_s*_-*.json')) + sorted(glob.glob(W + 'out/e2e_*.json')) + sorted(glob.glob(W + 'out/time_*.txt'))
          + sorted(glob.glob(W + 'ev/time_*.txt')) + sorted(glob.glob(W + 'ev/memguard_*.max')) if os.path.getsize(p) > 0 and 'old' not in p]),
 ('Report tools and notes', [('out/tables.py', 'tables of §4.3'), ('out/summ.py', 'one validation in brief'), ('out/compose.py', 'assembles this report'),
           ('out/gen_sec53.py', 'tables of §5.3'), ('out/gen_sec7.py', 'this section'), ('NOTES.md', 'working notes (still appended to after assembly)')]),
]
L = ['## 7. Files (all in `S/wpp/`; md5 measured at assembly)', '']
for g, rows in G:
    L.append('**%s**' % g); L.append(''); L.append('| file | md5 | size | what |'); L.append('|---|---|---|---|')
    for p, what in rows:
        L.append('| `%s` | %s | %s | %s |' % (p, md5(W + p), size(W + p), what))
    L.append('')
L.append('Superseded copies kept beside them: `out/wpp_pre_idcache.py.txt` (before the store), `out/wpp_pre_lean.py.txt` '
         '(63e141a0, before lean builds), `out/integrals_slabg_0111cec2.py.txt` (SLAB-G\'s integrals before R-SLAB-G\'s fix), '
         '`out/WPP_draft_0600.md` (the report draft of 06:00), `out/costs_s2_-2.0_old1206.json` (the costs run before the store), '
         '`out/val_s{1,2}_-2.0_old1206.json` (the D_A validations of 2026-12-06, identical apart from CPU). The (2, D_A) end-to-end run '
         'used `wpp_e2e.py` 0869d540, which differs from the listed one only by the switch that turns 𝔯_w off (default on).')
open(W + 'out/sec7.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
