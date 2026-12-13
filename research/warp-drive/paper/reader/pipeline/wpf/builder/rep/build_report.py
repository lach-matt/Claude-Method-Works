"""WPF: rebuild S/reader/reports/WPF.md in place from the staged pieces in rep/ (sections 7 and the md5 table are added by mkfiles)."""
import re, sys
R = sys.argv[1]
t = open(R).read()
rd = lambda p: open('rep/' + p).read()

def between(t, a, b, new, keep_b=True):
    i = t.index(a); j = t.index(b, i + len(a))
    return t[:i] + new + (t[j:] if keep_b else t[j + len(b):])

# 1. date line
old = "Builder WPF, 2026-12-06, for the reader's edition"
assert t.count(old) == 1
t = t.replace(old, "Builder WPF, 2026-12-06, completed 2026-12-11, for the reader's edition")
# 2. the incompleteness notice
t = between(t, "**This report is incomplete, and says where.**", "\n## Summary", rd('header_new.md').rstrip('\n') + '\n')
# 3. summary items 3-6
t = between(t, "3. **Selftests (§3), all passing at (1, D_A).**", "\n## 1. Transcription", rd('summary_new.md').rstrip('\n') + '\n')
# 4. section 2.4 additions
a = "The weight is the evaluator's rates in mode τ, as in `bnbw.py`.\n"
assert t.count(a) == 1
t = t.replace(a, a + rd('sec24_add.md'))
# 5. section 3.2
i = t.index("\n## 4. Validation, case by case")
t = t[:i] + '\n' + rd('sec32.md').strip('\n') + '\n' + t[i:]
# 6. section 4.1: the interim paragraph
new41 = ("**What changes with the proved letter-free parts** is in §4.1a. One fix was needed on the way: PORT-B's `_bo_lo` reads\n"
         "ϖ′ as a scalar, and `wpfrun.EntryAleph._bo_lo` overrides it to read ϖ′ per cover cell (the first try failed there after\n"
         "221.6 s CPU). PORT-B's own (1, D_A) run, with (1 − 𝔵^Π_q)⁻¹ and its stand-ins, is in PORT-B.md and is not repeated here.\n")
t = between(t, "**What changes with the proved letter-free parts.** Measured on 2026-12-11; see §4.1a.", "\n**υ.** At the nodes", new41)
# 7. sections 4.2-4.5
body = (rd('sec42.md').rstrip('\n') + '\n\n' + rd('sec43_stub.md').rstrip('\n') + '\n' + rd('sec43_prov.md').rstrip('\n') + '\n\n' +
        rd('sec44_stub.md').rstrip('\n') + '\n' + rd('sec44_prov.md').rstrip('\n') + '\n' + rd('sec45.md').rstrip('\n') + '\n\n')
body = re.sub(r'^#### (4\.[234]a )', r'### \1', body, flags=re.M)
t = between(t, "### 4.2 (2, D_A), (1, D*), (2, D*): not run", "## 5. Costs", body)
# 8. section 5
t = between(t, "## 5. Costs", "## 6. What is left", rd('sec5_new.md').rstrip('\n') + '\n\n')
# 9. section 6 (sec6_new.md runs from its heading up to and including the old section 7 heading line)
s6 = rd('sec6_new.md'); s6 = s6[:s6.index('## 7. Files')].rstrip('\n') + '\n\n'
t = between(t, "## 6. What is left", "## 7. Files", s6)
# 9b. the WP-D count (the interim report counted a_C^ℵ in both figures)
for a, b in [("   - **WP-D must hand over 10 numbers per cell** (13 with the optional a_C^ℵ), plus the letters Λ₁ and Λ₂. These are all",
              "   - **WP-D must hand over 7 numbers per cell** (10 with the optional a_C^ℵ), plus the letters Λ₁ and Λ₂. These are all"),
             ("So WP-D's couplings are **10 numbers per cell, or 13 with the optional a_C^ℵ**: ℳ^ℵ, a_C^ℵ (×3), 𝒜^Ξ_(ij′) (×6). With\nthe letters Λ₁ and Λ₂ that makes 12 or 15.",
              "So WP-D's couplings are **7 numbers per cell, or 10 with the optional a_C^ℵ**: ℳ^ℵ and 𝒜^Ξ_(ij′) (×6), and optionally\na_C^ℵ (×3). With the letters Λ₁ and Λ₂ that makes 9 or 12 (three more, 𝒜^Ξ_(ii), only if the plain α is wanted beside\nα^ℵ). The interim report said 10 or 13, and 12 or 15: it counted a_C^ℵ in both figures (corrected 2026-12-11)."),
             ("1. **The proved letters and couplings (WP-D).** The ten or thirteen numbers per cell",
              "1. **The proved letters and couplings (WP-D).** The seven or ten numbers per cell")]:
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
# 10. section 7 replaced by the caller (everything from the heading on)
t = t[:t.index("## 7. Files")]
open(R, 'w').write(t)
print('ok', len(t.splitlines()), 'lines')
