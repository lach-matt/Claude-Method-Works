"""WPP: assemble the report S/reader/reports/WPP.md from the draft's sections 1-2, 4.1-4.2 and the section files here."""
import re, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
O = S + '/wpp/out/'
d = open(O + 'WPP_draft_0600.md').read()

title = d.split('\n', 1)[0]
i1 = d.index('## 1. Transcription'); i3 = d.index('## 3. Selftests'); i4 = d.index('## 4. Validation')
body12 = d[i1:i3]; body4 = d[i4:]

# section 1.2: g_N
a = "Three points of reading:"
b = ("𝔤_N (4615) is the form of the bootstrap. At level four it is 𝔤_(𝒥,s) (5829) and, for the term with ϱ, 𝔤_(ϱ,s)\n"
     "(5830), which index q replaces by 𝔤_(ϱ,q) (6307) and index l by 𝔤_ϱ^l = min(𝔤^l_(ϱ,q), 𝔤^l_(ϱ,t)) (7637–7638). These are\n"
     "the 𝔤's built (row P1).\n\nThree points of reading:")
assert a in body12; body12 = body12.replace(a, b, 1)
# section 2.2: the e2e and its files
a = "- **`wpp_e2e.py`**: SLAB-G's S_F and 𝔯_w run with `WPPProvider` in the loop (§5.3)."
b = ("- **`wpp_e2e.py`**: SLAB-G's S_F and 𝔯_w run with `WPPProvider` in the loop (§5.3), with R-SLAB-G's fixed\n"
     "  `integrals.py` (bd46f5fd) in `lib/` and SLAB-G's dumps of the four cases copied into `sg/`.")
assert a in body12; body12 = body12.replace(a, b, 1)
a = "  - `memguard.sh` records each run's VmHWM and kills only its own job above 2,500 MB."
b = ("  - `memguard.sh` (evaluator runs) and `memguard_e2e.sh` (end-to-end runs) record each run's VmHWM and would kill only\n"
     "    their own job above 2,500 MB; neither had to.\n"
     "  - `e2e1.sh` runs one end-to-end case under the same rules.")
assert a in body12; body12 = body12.replace(a, b, 1)

# section 4.1: (2, D*) nodes
a = "| (2, D*) | 3 × 10⁻⁶ | 10⁻⁴ | 0.45 | 0.875 | (§4.3) |"
b = "| (2, D*) | 3 × 10⁻⁶ | 10⁻⁴ | 0.45 | 0.875 | 26,640 |"
assert a in body4; body4 = body4.replace(a, b, 1)
a = "with COMB27's (`comb27/levelV_s*_4_*_vq_dDK_XSC.json`). The counts of numeric leaves and of differing leaves are in\n  §4.3."
b = "with COMB27's (`comb27/levelV_s*_4_*_vq_dDK_XSC.json`). They are byte-identical (§4.3)."
assert a in body4, 'records sentence'; body4 = body4.replace(a, b, 1)

a = "No computed value changes; §4.1 checks this against COMB27's records."
assert a in body12; body12 = body12.replace(a, "No computed value changes; §4.3 checks this against COMB27's records: they are byte-identical.", 1)
head = open(O + 'head.md').read()
parts = [title, '', head.strip(), '', body12.rstrip(), '', open(O + 'sec3.md').read().strip(), '', body4.rstrip(), '',
         open(O + 'sec43.md').read().strip(), '', open(O + 'sec44.md').read().strip(), '', open(O + 'sec5.md').read().replace('[[TABLE53]]', open(O + 'sec53_table.md').read().strip()).strip(), '',
         open(O + 'sec6.md').read().strip(), '', open(O + 'sec7.md').read().strip(), '']
out = '\n'.join(parts)
left = re.findall(r'\[\[[^\]]*\]\]', out)
if left and not __import__('os').environ.get('ALLOW'):
    print('PLACEHOLDERS LEFT', left[:10]); sys.exit(1)
open(sys.argv[1], 'w').write(out)
print('written', sys.argv[1], len(out.splitlines()), 'lines')
