# prop:fwd-calculus: every "aT + b [n]" and "aT [n]" in lines 1-1845 checked against a*100 + b
# (the proof says the bracketed integers are those for T = 100). Prints the mismatches, and the exact
# T = 100 counts behind the two expressions concerned.
import re, sys
P = sys.argv[1] if len(sys.argv) > 1 else \
    '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/71-explicit-constants.md'
txt = '\n'.join(open(P, encoding='utf-8').read().split('\n')[:1845])
mis = []
for pat, has_b in [(r'(\d*)T \+ (\d+) \[([\d,]+)\]', True), (r'(\d*)T \[([\d,]+)\]', False)]:
    for m in re.finditer(pat, txt):
        a = int(m.group(1) or 1); b = int(m.group(2)) if has_b else 0
        v = int(m.group(3 if has_b else 2).replace(',', ''))
        if 100 * a + b != v:
            mis.append((txt[:m.start()].count('\n') + 1, m.group(0), 100 * a + b))
for x in mis: print('line %d: %s, but the expression at T = 100 is %d' % x)
e = lambda x: x + 2 if x % 2 == 0 else x + 1          # least even integer strictly above x
T, n = 100, 4
# (e), r = 6, S = 2T: J_C = 14T + 1, B = 7T + 6, J_R = 9T + 1
JC, B, JR = 14*T + 1, 7*T + 6, 9*T + 1
print('(e) last remainder at T = 100:', JC + B + e(19*T + 7) + 2*(JR - 1), ' bound 58T + 16 =', 58*T + 16)
print('    at T = 101:', (14*101+1) + (7*101+6) + e(19*101+7) + 2*(9*101), ' bound =', 58*101 + 16)
