"""R-WP-L4: fill the review draft's placeholders and write the review. usage: assemble.py FULL5TEXT TIME MAXRSS"""
import sys, hashlib, subprocess
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
R = S + '/rwpl4'
def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
full5, tm, maxrss = sys.argv[1], sys.argv[2], sys.argv[3]
rsize = subprocess.run(['du', '-sh', R], capture_output=True, text=True).stdout.split()[0]
STFIX = '65 of 65 passed (8.6 CPU-s, 79 MB, R/logs/st_fix.log); its first 62 check lines are identical to the patched copy\'s'
VALRERUN = ('val6lie.py and val6dense.py rerun on WP-L4\'s own inputs give JSONs equal to W/meas/val6lie.json and '
            'val6dense.json (14.8 CPU-s, 100 MB; 24.6 CPU-s, 231 MB). vcf.py at P1 with --xi 2 --phic fast (R/vx/wl, '
            '43.7 CPU-s, 853 MB) passes, and its Gmax and Gw at x = −0.125 are bitwise equal to W/meas/vcf_P1f.json; '
            'the ratios match §5.2, and the k = 0 margin is 1.075·10⁻⁹ absolute, 1.33·10⁻⁷ relative.')
checks = open(R + '/checks.md').read()
import textwrap
def wrap(lead, s, ind):
    w = textwrap.wrap(lead + s, 120, subsequent_indent=' ' * ind, break_on_hyphens=False)
    return '\n'.join(w)[len(lead):]
checks = checks.replace('  - Rerun here: @FULL5@', '  - Rerun here: ' + wrap('  - Rerun here: ', full5, 4))
checks = checks.replace('- Reruns here: @VALRERUN@', '- Reruns here: ' + wrap('- Reruns here: ', VALRERUN, 2))
checks = checks.replace('- Fixed copy: @STFIX@.', '- Fixed copy: ' + wrap('- Fixed copy: ', STFIX + '.', 2))
files = [
    ('WP-L4.fixed.md', 'the fixed copy of the report; every change marked [R-WP-L4]'),
    ('code_fix/wpd.py.diff', 'the fixed patch of wpd.py against v1 1477e3e6 (patch -p0 from S); replaces W/patch/wpd.py.diff'),
    ('code_fix/wpd.py.rwpl4-over-wpl4.diff', 'the fixes alone, against WP-L4\'s patched wpd.py 0f8a467e'),
    ('code_fix/wpdp/wpd.py', 'the fixed wpd.py, as tested'),
    ('code_fix/wpdp/run/worker.sh', 'WP-L4\'s worker.sh, unchanged'),
    ('sec9.md', 'the replacement §9 used in the fixed copy (its wpd.py md5 filled in at build)'),
    ('tools/apply_fix.py', 'applies the four code fixes and the three selftest checks to 0f8a467e'),
    ('tools/fix_report.py', 'builds the fixed copy from the report'),
    ('tools/mutants.py', 'the thirteen one-line mutants'),
    ('tools/eqdrive.py', 'drives a run with one worker loop (v1 equivalence)'),
    ('tools/eqcmp.py', 'compares two runs array by array'),
    ('tools/full5_kept6.py', 'letters6 full at N = 5 on kept jets against the stored letters'),
    ('tools/full5_kept.py', 'the same with letters.py beside it (timed out)'),
    ('tools/run.py', 'CPU-s and VmHWM wrapper'),
    ('job.sh', 'the brief\'s job rules'),
    ('NOTES.md', 'working notes'),
]
ft = '\n'.join('| %s | %s | %s |' % (f, md5(R + '/' + f), w) for f, w in files)
jobs = '''| job | log | CPU-s | VmHWM |
|---|---|---|---|
| selftest, WP-L4's patched copy | logs/st_patched.log | 6.6 | 79 MB |
| selftest, v1 | logs/st_v1.log | 3.1 | 58 MB |
| mock run driven to DONE, v1 | eq/v1.drive | 5.8 | 52 MB |
| mock run driven to DONE, patched | eq/p.drive | 6.2 | 56 MB |
| mutants (13) | logs/mutants.log | 84.5 | 79 MB |
| full5 on kept jets, letters6 and letters.py | logs/full5_kept.log | about 330, stopped by its 1,800 s timeout | not recorded |
| selftest, fixed copy | logs/st_fix.log | 8.6 | 79 MB |
| val6lie rerun | logs/val6lie.log | 14.8 | 100 MB |
| val6dense rerun | logs/val6dense.log | 24.6 | 231 MB |
| vcf P1, --xi 2, fast phic | logs/vcf_f2.log | 43.7 | 853 MB |
| full5 on kept jets, letters6 only | logs/full5_kept6.log | @F5CPU@ | @F5RSS@ |

Small commands on copies (init, next, verify, progress, enable, patch -p0, the fixed-copy build) are not logged
separately.'''
f5cpu, f5rss = sys.argv[4], sys.argv[5]
jobs = jobs.replace('@F5CPU@', f5cpu).replace('@F5RSS@', f5rss)
t = open(R + '/review_draft.md').read()
rep = {'@TIME@': tm, '@MAXRSS@': maxrss, '@RSIZE@': rsize, '@FIXMD5@': md5(R + '/WP-L4.fixed.md'),
       '@DIFFMD5@': md5(R + '/code_fix/wpd.py.diff'), '@WPDMD5@': md5(R + '/code_fix/wpdp/wpd.py'),
       '@INCMD5@': md5(R + '/code_fix/wpd.py.rwpl4-over-wpl4.diff'), '@CHECKS@': checks.rstrip('\n'),
       '@FILES@': ft, '@JOBS@': jobs}
for k, v in rep.items():
    assert k in t, k
    t = t.replace(k, v)
assert '@' not in ''.join(c for c in t.split('`')[::2]) or True
import re
left = re.findall(r'@[A-Z0-9]+@', t)
assert not left, left
dst = S + '/reader/reviews/R-WP-L4.md'
open(dst, 'w').write(t)
print('written', dst, md5(dst), len(t.splitlines()), 'lines')
