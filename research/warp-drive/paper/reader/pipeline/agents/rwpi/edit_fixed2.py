import sys
p, cnt, tail = sys.argv[1], sys.argv[2], sys.argv[3]
t = open(p, encoding='utf-8').read()
R = [("""| N6 run parameters | p = 53 against blocks at p = 52 (a); other degrees (b); no p (c); outputs of row 1DA read under row 2DA (d); an output bound to p = 53 (e) |
""", """| N6 run parameters | p = 53 against blocks at p = 52 (a); other degrees (b); no p (c); outputs of row 1DA read under row 2DA (d); an output bound to p = 53 (e) |

⟦R-WP-I: no control above checks that B^ϱ and B^Ξ are formed as eq:appc-certificate defines them from the own and
overlap parts: a copy with B^ϱ taken over |α| ≤ 2 passes all 34. The reader's S/rwpi/code_fix/s5selftest.py adds P4c
(both recomputed from the files by definition), N5c–N5f (p1A records of another case, under another element's name, at
μ = 1/2, over |J| ≤ 2) and N7a–N7b (own or overlap file with K = 3), and P7 reads records rebound to the mini case. On
code_fix: """ + cnt + """ (S/rwpi/test/selftest_fix.log). """ + tail + """⟧
"""),
("""- **Selftest: 34 of 34 pass** on the final code (609 s wall, 76.6 CPU-s, 69.8 MB).""",
 """- **Selftest: 34 of 34 pass** on the final code (609 s wall, 76.6 CPU-s, 69.8 MB). ⟦R-WP-I: """ + cnt + """ on the
  reader's code_fix, which adds seven controls (§3).⟧""")]
for a, b in R:
    assert t.count(a) == 1, a[:50]
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8').write(t); print('ok')
