"""assembles G0v.md from its parts, replacing the placeholders; writes the report to reader/reports/G0v.md and a copy here."""
import re
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
rd = lambda f: open(S + 'g0v/' + f).read().rstrip('\n') + '\n'
head = rd('G0v_head.md').replace('@IMPL@\n', rd('G0v_impl.md'))
b1 = rd('G0v_body1.md').replace('@HEADNOTES@\n', rd('G0v_headnotes.md'))
b2 = rd('G0v_body2.md').replace('@BODY1NOTES@\n', rd('G0v_b1notes.md'))
pr = rd('G0v_prices.md')
for k, f in (('@PRICES6@\n', 'G0v_prices6.md'), ('@P4NOTES@\n', 'G0v_p4notes.md')):
    pr = pr.replace(k, rd(f))
doc = '\n'.join([head, b1, b2, rd('G0v_body3.md'), rd('G0v_body4.md'), pr, rd('G0v_item6.md'), rd('G0v_tail.md'), rd('G0v_files.md')])
left = re.findall(r'@[A-Z0-9]+@', doc)
assert not left, left
open(S + 'g0v/G0v.md', 'w').write(doc); open(S + 'reader/reports/G0v.md', 'w').write(doc)
print('ok', len(doc.split('\n')), 'lines')
