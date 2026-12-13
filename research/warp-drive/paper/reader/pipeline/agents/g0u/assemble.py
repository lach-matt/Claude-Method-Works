"""assemble the report: head (@IMPL@ <- impl) + body1 + body2 + prices + item6 + tail + files -> G0u.md and ../reader/reports/G0u.md"""
d = lambda f: open(f).read()
s = d('G0u_head.md').replace('@IMPL@\n', d('G0u_impl.md')) + '\n' + d('G0u_body1.md') + d('G0u_body2.md') + d('G0u_prices.md') + d('G0u_item6.md') + '\n' + d('G0u_tail.md') + d('G0u_files.md')
assert '@' not in s.replace('@PENDING', ''), [l for l in s.split('\n') if '@' in l][:5]
open('G0u.md', 'w').write(s); open('../reader/reports/G0u.md', 'w').write(s); print(len(s.split('\n')), 'lines')
