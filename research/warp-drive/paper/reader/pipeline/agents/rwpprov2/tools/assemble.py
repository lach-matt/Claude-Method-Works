"""R-WP-PROV2: assemble the review from its drafts and the measured values (vals.json); refuses if a placeholder is left."""
import json, re, sys, hashlib, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open(os.path.join(R, 'vals.json')))
rd = open(os.path.join(R, 'review_draft.md')).read()
plan = open(os.path.join(R, 'plan_section.md')).read().rstrip('\n')
s12 = open(os.path.join(R, 'sec12_draft.md')).read().rstrip('\n')
s12 = s12.replace('⟨CFROWS⟩', open(os.path.join(R, 'cfrows.txt')).read().rstrip('\n'))
s13 = open(os.path.join(R, 'sec13_draft.md')).read().rstrip('\n')
for f in sorted(os.listdir(os.path.join(R, 'code_fix', 'prov'))) and []:
    pass
md = {}
for line in open(os.path.join(R, 'code_fix.md5')):
    h, p = line.split(None, 1); md[p.strip()] = h[:8]
s12 = re.sub(r'⟨md:([^⟩]+)⟩', lambda m: md[m.group(1)], s12)
out = rd.replace('⟨PLAN⟩', plan).replace('⟨FIXES⟩', s12) + '\n' + s13 + '\n'
for k, v in V.items():
    out = out.replace('⟨' + k + '⟩', v)
left = sorted(set(re.findall(r'⟨[^⟩]{1,40}⟩', out)))
if left:
    print('placeholders left:', left); sys.exit(1)
dst = sys.argv[1]
open(dst, 'w').write(out)
print(dst, hashlib.md5(out.encode()).hexdigest(), len(out.splitlines()), 'lines')
