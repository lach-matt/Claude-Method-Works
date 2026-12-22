# PREFLIGHT: assemble S/reader/reports/PREFLIGHT.md from draft/ (placeholders filled from their files); lists any left.
import re, subprocess, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
D = S + '/pflt/draft/'
rd = lambda n: open(D + n).read().rstrip('\n') + '\n'
runstats = open(D + 'runstats.txt').read().strip() if len(sys.argv) < 2 else sys.argv[1]
head = rd('s0head.md').replace('__RUNSTATS__', runstats)
s5 = rd('s5.md').replace('__S5TABLE__', rd('s5t.md').rstrip('\n'))
s6 = rd('s6.md').replace('__S6TABLE__', rd('s6t.md').rstrip('\n'))
s8 = rd('s8.md').replace('__S8TABLE__', rd('s8b.md').rstrip('\n').replace('__S8DSTAR__', rd('s8d.md').rstrip('\n')))
files = subprocess.run(['sh', S + '/pflt/mkfiles.sh'], capture_output=True, text=True).stdout
parts = [head, rd('s0sum.md'), rd('s1_4.md'), s5, s6, rd('s7a.md'), rd('s7b.md'), rd('s7c.md'), s8, rd('s9.md'), files]
txt = '\n'.join(p.rstrip('\n') + '\n' for p in parts)
open(S + '/reader/reports/PREFLIGHT.md', 'w').write(txt)
left = sorted(set(re.findall(r'__[A-Z0-9]+__', txt)))
print('written', len(txt.splitlines()), 'lines; placeholders left:', left)
