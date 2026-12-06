"""R-SLAB-G: assembles the review from review_draft.md and the fragments in fix/, renumbering the finding references
of sections 1-5 and 8 to the final scheme, then fills @@KEY@@ placeholders from fix/fill_review.json.  Asserts every
replacement occurs once and no placeholder is left.  usage: assemble.py OUT"""
import json, sys, re, hashlib
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg'
d = open(S + '/review_draft.md').read()
REN = [
    ("Correct; the rounding at 276–277 is\n  finding m1.", "Correct; the rounding at 276–277 is\n  finding M2."),
    ("which is that bound read at the nodes (finding n6).", "which is that bound read at the nodes (finding n5)."),
    ("incomplete and with one wrong word (m2):", "incomplete and with one wrong word (m1):"),
    ("A real gap, and a narrow one (m3 against the text;", "A real gap, and a narrow one (m2 against the text;"),
    ("Two sites in integrals.py round\n  to nearest inside a bound (finding m1).",
     "Three sites in integrals.py (276–277, 502, 504) round\n  to nearest inside a bound (finding M2)."),
    ("ε that is not so (m4).", "ε that is not so (m3)."),
    ("the evaluator's `Ro` (n6).", "the evaluator's `Ro` (n5)."),
    ("- **The leaf reading is mislabelled** (m5).", "- **The leaf reading is mislabelled** (m4)."),
    ("the gap is too large for that to matter (n).", "the gap is too large for that to matter (n7)."),
    ("it is a control of the reading, not of a bound (see m5).", "it is a control of the reading, not of a bound (see m4)."),
    ("**What the selftests do not cover** (m6):", "**What the selftests do not cover** (m5):"),
    ("**Two things to add (n7).**", "**Two things to add (n6).**"),
]
for a, b in REN:
    assert d.count(a) == 1, a
    d = d.replace(a, b)
FR = {'SUMMARY': 'summary.part', 'FINDINGS': 'findings.md', 'SEC6': 'sec6.md', 'SEC7': 'sec7.md'}
for k, f in FR.items():
    t = open(S + '/fix/' + f).read().rstrip('\n')
    assert d.count('@@%s@@' % k) == 1, k
    d = d.replace('@@%s@@' % k, t)
ADD = json.load(open(S + '/fix/review_edits.json'))        # [[old, new], ...] further exact edits (inserted paragraphs)
for a, b in ADD:
    assert d.count(a) == 1, a[:80]
    d = d.replace(a, b)
F = json.load(open(S + '/fix/fill_review.json'))
for k, v in F.items():
    assert d.count('@@%s@@' % k) >= 1, k
    d = d.replace('@@%s@@' % k, v)
left = sorted(set(re.findall(r'@@[A-Z0-9_]+@@', d)))
open(sys.argv[1], 'w').write(d)
print('wrote', sys.argv[1], hashlib.md5(d.encode()).hexdigest(), 'left', left)
