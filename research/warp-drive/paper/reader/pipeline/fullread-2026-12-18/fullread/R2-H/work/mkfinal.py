#!/usr/bin/env python3
"""R2-H: write RR14/patches.final.json and RR27/patches.final.json (and copies under R2-H/work/)."""
import json, os, sys
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
ref14 = json.load(open(f'{S}/RR14/patches.json'))
for p in ref14:
    p['file'] = p['file'].split('chapters/')[-1]
own14 = [
 {"id": "RR14-r2-1a", "file": "26-s07-energy.md",
  "old": "(iv) t^♭ extends to {r ≥ r^♯, t_* ≥ 1/2}, and for ε_P small there is δ_♮ > 0 such that, after shrinking η_0 (we take\n"
         "η_0 ≤ 1/2): dt^♭ is past timelike for the metric of P^ext on the region Ω⁻_*, the union of {t^♭ ≥ 1, r ≥ r^♯} and of",
  "new": "(iv) t^♭ extends to {r ≥ r^♯, t_* ≥ 1/2}, with C′t_* ≤ t^♭ ≤ t_* there, and for ε_P small there is δ_♮ > 0 such that,\n"
         "after shrinking η_0 (we take η_0 ≤ 1/2): dt^♭ is past timelike for the metric of P^ext on the region Ω⁻_*, the union of\n"
         "{t^♭ ≥ 1, r ≥ r^♯} and of"},
 {"id": "RR14-r2-1b", "file": "26-s07-energy.md",
  "old": "([[lem:ii-c-3-2]] (a)) and t^♭ = C′(t_* + r′_0) for r ≤ r′_0 − 1 ([[lem:ii-c-3-2]] (c)), on all of {t_* ≥ 1/2}.",
  "new": "([[lem:ii-c-3-2]] (a)) and t^♭ = C′(t_* + r′_0) for r ≤ r′_0 − 1 ([[lem:ii-c-3-2]] (c)), on all of {t_* ≥ 1/2}.\n"
         "The bound C′t_* ≤ t^♭ ≤ t_* of [[lem:ii-c-3-2]] (b) holds there too: its proof applies, the step\n"
         "C′(t_* + r′_0 + r) ≤ t_* on {r ≤ C t_*/2} needing only r′_0 ≤ C t_*/2, and r′_0 < C/4 ≤ C t_*/2 for t_* ≥ 1/2."},
 {"id": "RR14-r2-1c", "file": "26-s07-energy.md",
  "old": "*The collar.* Near the face {t^♭ = 1}, which lies in {t_* ≥ 1} by [[lem:ii-c-3-2]] (b), dt^♭ is past timelike, so the",
  "new": "*The collar.* Near the face {t^♭ = 1}, which lies in {t_* ≥ 1} as t^♭ ≤ t_*, dt^♭ is past timelike, so the"},
 {"id": "RR14-r2-2", "file": "28-s09-forward.md",
  "old": "([[lem:ii-c-3-2]] (b): C′t_* ≤ t^♭ ≤ t_*). For T > 1 the *slab* Ω_(1,T) := Ω_* ∩ {t^♭ ≤ T} is that of\n"
         "[[sec:ii-e-1-1]]. On Ω we use the defining functions of [[sec:ii-a-1]] ([[lem:ii-a-8-8]]),",
  "new": "([[lem:ii-c-3-2]] (b) and [[lem:ii-e-1-2]] (iv): C′t_* ≤ t^♭ ≤ t_*). For T > 1 the *slab* Ω_(1,T) := Ω_* ∩\n"
         "{t^♭ ≤ T} is that of [[sec:ii-e-1-1]]. On Ω we use the defining functions of [[sec:ii-a-1]] ([[lem:ii-a-8-8]]),"},
]
final14 = ref14 + own14
ref27 = json.load(open(f'{S}/RR27/patches.json'))
assert len(ref27) == 1
final27 = [{"id": "RR27-m1", "file": "40-s21-parameters.md", "old": ref27[0]["old"],
  "new": "Of [[sec:s25-rows]] this chapter uses the choice of [[lem:s25-p6]] (rows at b, corrections at b₀), the\nidentity [[eq:iii-i15-1-1]], which is [[lem:iii-i9-2-6]] (e), proved here, and [[lem:iii-i15-1-2]], proved by\nperturbation from statements at b₀, with (P3) and [[lem:iii-i9-2-2]] (e) at b. The proofs of [[lem:iii-i7-1-3]] (a),\n[[lem:iii-i9-2-2]] (a)–(e) and [[lem:iii-i9-2-6]] (e) at b use, of [[ch:s25a]] and [[ch:s25]], only that choice and (P3)\nand (P5) of [[lem:iii-i15-1-1]], which [[ch:s25a]] proves from nothing after [[ch:s19]]; so these citations are not\ncircular."}]
for u, fin in (('RR14', final14), ('RR27', final27)):
    paths = [f'{S}/R2-H/work/{u}.patches.final.json'] + ([] if '--dry' in sys.argv else [f'{S}/{u}/patches.final.json'])
    for path in paths:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(fin, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(u, len(fin), 'entries')
