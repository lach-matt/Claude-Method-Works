"""mkfixed.py (R-WP-F1): the fixed copy of notes/reports/WP-F1.md (md5 b25e79c6...), by line, each edit checked against
the line it replaces.  usage: python3 mkfixed.py SRC OUT VALUES.json"""
import sys, json, hashlib

src, out, vf = sys.argv[1:4]
V = json.load(open(vf))
L = open(src, encoding='utf-8').read().split('\n')
assert hashlib.md5(open(src, 'rb').read()).hexdigest() == 'b25e79c6a405a25d6a06cc522c557f3e', 'not the reviewed report'
R = 'S/rwpf1'
E = {}          # line number (1-based) -> (expected prefix, replacement lines)
INS = {}        # insert after line number -> lines


def rep(n, prefix, *new):
    assert L[n - 1].startswith(prefix), (n, L[n - 1][:80], prefix)
    E[n] = list(new)


def ins(n, *new):
    INS.setdefault(n, []).extend(new)


def note(n, prefix, txt):
    x = L[n - 1]
    assert x.startswith(prefix), (n, x[:80], prefix)
    E[n] = [x[:-1].rstrip() + ' ' + txt + ' |' if x.rstrip().endswith('|') else x + ' ' + txt]


ins(6, '',
    '**Fixed copy by R-WP-F1 (2026-12-13).** Changes are marked [R-WP-F1]; the review is '
    'S/reader/reviews/R-WP-F1.md. The fixed code is in %s/code_fix/ (md5s in §1). Everything not marked is WP-F1\'s '
    'text as delivered.' % R)

rep(28, '- **s_ρ** on the 70 chunks',
    '- **s_ρ** on the 70 chunks at s_u = 0.125: **3.586 × 10¹⁰, FLOAT** [R-WP-F1: with the k₁ the text prescribes, '
    'k₁^(0,ν,p) with 𝔨_♯K_rec (87:6865, 8790, 8802–8803), on cells refined by that constant (16 levels, 2,636 cells, last '
    'step 0.13 %; Job C of the review, under WP-PROV2\'s drun, W at the choice equal to F\'s bit for bit). On WP-F1\'s own '
    '1,740 cells the same correction gives 3.916 × 10¹⁰, 1.342 times the 2.918 × 10¹⁰ delivered here, which used K_rec^r, '
    'a factor the text admits only in the first-order constants.] The evaluator stub gives 4.109 × 10⁹ (FLOAT,')
rep(29, '  reproduced exactly). The letter-free part',
    '  reproduced exactly). The letter-free part of C_(1,ϱ)^Π is PROVED (PORT-B\'s), and so are 𝔨_♯K_rec (PORT-B\'s lf3 '
    'per cell, [R-WP-F1]), z′ and r_♯; q₁,')

ins(30,
    '- [R-WP-F1] **Σ^Π.** On both stores Σ^Π is proved exactly on the cover cells where ϖ′ falls back to the stub (22.0 % '
    'and 70.0 % are the stub shares of ϖ′ in WP-F1\'s own accounting). Where the store serves ϖ′, its lower end is '
    '−1.5 × 10⁻³²³ (outward rounding of 0), and `wpfrun.EntryAleph._bo_lo` takes √(2ϖ′_lo) = NaN, so Σ^Π fails closed '
    'there. The move of the minimum between the stores follows from that, not from the background (§3.2).')

note(41, '| code/sufix.py | 3e7c90d4', '[R-WP-F1: the two scans ran with sufix.py md5 a6202297, before `choose` was '
     'added at 03:52; that version is not kept.]')

ins(53, '',
    '[R-WP-F1] The fixed code (%s/code_fix/), with md5s:' % R, '',
    '| file | md5 | change |', '|---|---|---|')
for f, m, c in V['code_fix']:
    ins(53, '| code_fix/%s | %s | %s |' % (f, m, c))

note(59, '| sufix.py selftest', '[R-WP-F1: the points are 16 random points and the 8 corners of each of 20,000 cells. '
     'The selftest does not test the outward rounding: with the steps removed it still passes. The rounding holds when '
     'held against exact rationals (3,000 cells, both directions); the fixed selftest adds that check and exits 1 on '
     'failure.]')
note(60, '| cinf.py selftest', "[R-WP-F1: `face_int` and `store()` are not tested: sup R³ dropped from face_int, or "
     "K_rec^r halved in store(), still passes. The fixed selftest tests both, the 𝔨_♯ factor and the s1 file's dict "
     "digest; 20 items PASS.]")
note(62, '| sufix.choose on the p70 scan', '[R-WP-F1: it checks only that the lines agree with one another; it does not '
     'hold them against D_k or 𝔰₁^Ξ, nor check that the letters came from the store. The fixed `choose` refuses those '
     'cases.]')
note(63, '| sufix_run.py', "[R-WP-F1: tested with the frozen wpfrun only, and the output JSON does not carry the "
     "choice's sha256. %s]" % V['jobD_note'])

rep(95, '- With 70 chunks the provider serves more',
    '- [R-WP-F1, replacing WP-F1\'s explanation] The ℵ letters (alphaA, aA1, aA7) fall back to the stub on every cover '
    'cell on both stores; only ϖ′ is served by the store, on 7,480 cells of the copy and 19,447 of the 70 chunks (WP-F1\'s '
    'acct files). Σ^Π is proved on 22.0 % of the 24,928 cover cells, against 70.0 % on the copy: exactly the cells where')
rep(96, '  22.0 % of the 24,928 cover cells',
    '  ϖ′ fell back (5,481 and 17,448). On every store-served cell ϖ′\'s lower end is −1.5 × 10⁻³²³, √(2ϖ′_lo) is NaN '
    'in `_bo_lo`, and Σ^Π fails; on every stub cell the lower end is a node value (FLOAT, > 0) and Σ^Π holds. %s So '
    'the 22 %% against 70 %% measures the store\'s coverage, not the background, and on the complete store under '
    'WPPROV_PURE=1 Σ^Π would hold on no cell. ϖ′ = 6ρ₁′² + 36ρ₂′² ≥ 0 (87:6523), so max(ϖ′_lo, 0) is a valid lower end; '
    'that is a change to the frozen provider and is for its owner.' % V['sigma_clamp_note'])

rep(128, '**0.125**, on rundigest 58ae48a0',
    L[127] + ' [R-WP-F1: and the one chosen function is then the only one the pass uses: for W, C₁^Π, krec, C_(1,ϱ)^Π '
    '(so s_ρ) and G.]')

ins(172,
    '| [R-WP-F1] the ϱ part at a point | the face constant above is not the k₁ of C_((∞,ϱ),ν). K_rec^r takes the place '
    'of 𝔨_♯K_rec "in k₁^D, in k₁^p and in the bounds of the second derivatives that the first-order step uses" (8790); '
    '"the constants k₁^(j,·,p) wherever they enter other than through the first-order constants, among them the products '
    'and the parts with ϱ and η₀ of the bounds at a point" are unchanged (8802–8803; lem:tl5-hfr-face (c), 8558–8559). '
    'So C_((∞,ϱ),ν) takes k₁^(0,ν,p) := 𝔨_♯K_rec(1 + ν^(1/2)𝔷′) + (1 − 𝔰₁^v)⁻¹ν^(1/2)𝔯_♯ (6865), α^(0,ν,ℵ) = 0, '
    'K_rec = max(|T|⁻¹, λ_M^(−1/2)) (4219); the evaluator does the same (levelM_dz.py 855, 896) |')

rep(183, '    k₁(p) = K_rec^r (1 + ν^(1/2) 𝔷′)',
    '    k₁(p) = 𝔨_♯K_rec (1 + ν^(1/2) 𝔷′) + (1 − 𝔰₁)⁻¹ ν^(1/2) 𝔯_♯,        [R-WP-F1; WP-F1 had K_rec^r]')

ins(191,
    '- [R-WP-F1] 𝔨_♯K_rec per cell is PORT-B\'s lf3.item4 at u = 1 on the same order-0 jets (`code_fix/ksharp.py`, '
    'h = 2 × 10⁻⁴ ≥ 𝔰₁, 𝔨_♯ increasing in h); it is 1.474–1.574 times K_rec^r on these cells. Without it, '
    '𝔨_♯K_rec ≤ c(h)K_rec^r with c(h) = (k_s²/(k_s² − 3k_t²))^(1/2) ≤ √2.5 is the sound fallback.')

rep(200, '| s_ρ, 70 chunks, s_u = 0.125 (the choice)',
    '| s_ρ, 70 chunks, s_u = 0.125 (the choice), cells refined by C_((∞,ϱ),ν) with 𝔨_♯K_rec, 16 levels to 2,636 '
    '[R-WP-F1] | **3.586 × 10¹⁰** (ln 24.3028) [R-WP-F1; on WP-F1\'s 1,740 cells, refined with K_rec^r: 3.916 × 10¹⁰ '
    'corrected, 2.918 × 10¹⁰ as delivered] | FLOAT |')
rep(201, '| s_ρ, 70 chunks, s_u = 2 / 4',
    '| s_ρ, 70 chunks, s_u = 2 / 4 | 9.841 × 10⁹ / 6.979 × 10⁹ [R-WP-F1; WP-F1: 7.347 × 10⁹ / 5.216 × 10⁹] | FLOAT |')
rep(202, '| s_ρ, 46 chunks',
    '| s_ρ, 46 chunks, s_u = 0.125 / 2 / seam (unrefined cells, 848) | 4.537 × 10¹⁰ / 1.139 × 10¹⁰ / 1.466 × 10¹⁰ '
    '[R-WP-F1; WP-F1: 3.598 × 10¹⁰ / 9.048 × 10⁹ / 1.013 × 10¹⁰] | FLOAT |')
ins(202, '| [R-WP-F1] s_ρ, 70 chunks at 0.125, WP-F1\'s cells, with the fallback c(h)K_rec^r in place of ksharp.py | '
    '4.081 × 10¹⁰ | FLOAT |')
rep(206, '| C_(1,ϱ)^Π(ν), 70 chunks at 0.125',
    '| C_(1,ϱ)^Π(ν), 70 chunks at 0.125: max over cells / at s_ρ\'s cell | 257.8 / 147.9 [R-WP-F1: s_ρ\'s cell of the '
    'refined cells] | FLOAT (letter-free part PROVED) |')
rep(207, '| k₁^(0,ν,r,ℵ) range over cells',
    '| k₁^(0,ν,p,ℵ) range over cells [R-WP-F1] | 2.873 – 8.048 (WP-F1\'s k₁^(0,ν,r,ℵ): 1.843 – 6.394) | PROVED given 𝔰₁ (FLOAT; it enters as (1 − 𝔰₁)⁻¹) [R-WP-F1] |')
rep(208, '| K_rec^r at s_ρ\'s cell',
    '| 𝔨_♯K_rec / K_rec^r at s_ρ\'s cell [R-WP-F1] | 2.3719 / 1.5666 | PROVED |')
rep(209, '| CrL2 at s_ρ\'s cell', '| CrL2 at s_ρ\'s cell | 0.0013252 [R-WP-F1] | PROVED |')
rep(217, '- s_ρ\'s cell is t ∈',
    '- s_ρ\'s cell is t ∈ [−0.0844, −0.0692], σ ∈ [0.1563, 0.1875], x ∈ [−0.0625, −0.0313] [R-WP-F1: of the 2,636 cells '
    'refined with 𝔨_♯K_rec, next to WP-F1\'s cell t ∈ [−0.0997, −0.0844], σ ∈ [0.1875, 0.2188], x ∈ [−0.0625, −0.0313]. '
    'On WP-F1\'s 1,740 cells the corrected maximum sits on an unrefined cell, t ∈ [−0.145, −0.023], σ ∈ [0, 0.25], '
    'x ∈ [0.5, 0.75], because their refinement was steered by K_rec^r.]')
rep(220, '  was still moving 0.9 % per level',
    L[219] + ' [R-WP-F1: with 𝔨_♯K_rec in the objective, 16 levels moved it from 6.245 × 10¹⁰ (844 cells) to 3.586 × 10¹⁰ '
    '(2,636 cells), the last step 0.13 %.]')
rep(223, '- At s_ρ\'s cell, C_(1,ϱ)^Π is 4.2 times',
    "- At s_ρ's cell, C_(1,ϱ)^Π is 4.1 times the evaluator's largest node value of the same term (t·C1rx_ = 36.4) "
    "[R-WP-F1: 147.9 at the refined cell; WP-F1's cell gave 152.3, 4.2 times].")
rep(224, '- k₁ is 1.5 times the evaluator',
    "- k₁ is 1.9 times the evaluator's largest (7.97 against at most 4.24) [R-WP-F1: with 𝔨_♯K_rec; WP-F1 had 6.30 with "
    "K_rec^r].")
rep(222, '**Why the store\'s s_ρ is 7.1 times',
    '**Why the store\'s s_ρ is 7.1 times the stub\'s** [R-WP-F1: 8.7 times with the text\'s k₁ on the refined cells, 9.5 '
    'on WP-F1\'s].')
ins(258,
    '[R-WP-F1] As delivered, `cinf.py store --s1-file` compares the file\'s `store` (a dict {digest: …}, as '
    '`s1file.make_h` writes it) with a string, so it refuses every s1 file made with --store-digest; the fixed cinf reads '
    'the digest from the dict and refuses a missing one.')

ins(252, '',
    '[R-WP-F1] η₀^♯ = min(𝔰₁/2, the 𝔯 term, 𝔰₁/(4s_η0)) cannot be bounded without the producer: a lower bound on η₀^♯ '
    'needs an upper bound on s_η0. Conditionally: with the stub s_η0 = 3.328 × 10⁸ and 𝔰₁ = 1.16365 × 10⁻⁴ the third '
    'term is 8.74 × 10⁻¹⁴, 4.1 × 10⁴ times the 𝔯 term (2.126 × 10⁻¹⁸), so it binds only if s_η0 > 1.37 × 10¹³; at the '
    'maxlev 𝔰₁ (about 5,040 times smaller) it binds once s_η0 > 2.71 × 10⁹, 8.2 times the stub.')

rep(278, '| `k1_0nu`, `K_rec_r`, `zp`, `rsharp`',
    '| `k1_0nu`, `Ksharp_Krec`, `K_rec_r`, `zp`, `rsharp` | k₁^(0,ν,p,ℵ) and its inputs [R-WP-F1: with 𝔨_♯K_rec; '
    'K_rec^r kept beside it] |')

note(283, 'The current file is out/cinf_p70_auto.npz', '[R-WP-F1: the fixed files, with '
     '𝔨_♯K_rec, are %s.]' % V['cinf_fix_file'])
note(145, '  the file\'s sha256 in their logs and meta.', '[R-WP-F1: as delivered, F\'s output JSON and cinf\'s JSON '
     'carry su2 but not the sha256 (only F\'s log has it). The fixed sufix_run writes the choice and its sha256 into F\'s '
     'output before drun hashes it; the fixed cinf copies the cells\' su_spec (the choice\'s path and sha256).]')
rep(293, '   for a constant and `SuSpec.cell_range`',
    L[292] + ' [R-WP-F1: the patch is on the class, so it reaches every EntryPi3 and subclass in the process; as '
    'delivered the originals are captured once without a check and wscan never uninstalls. The fixed sufix keeps the '
    'originals per module, refuses a foreign patch or an overriding subclass, and offers `installed`; the fixed wscan '
    'uninstalls in a finally.]')
rep(296, '   does not duplicate.',
    '   does not duplicate. [R-WP-F1: untested with WP-PROV2\'s wpfrun as delivered; %s It cannot run W-L2\'s wdrun2 '
    '(self-import), so W-L2\'s W stays at its own s_u and is a check only.]' % V['jobD_note'])

ins(316, '| [R-WP-F1] ksharp.py (𝔨_♯K_rec per cell), per cells file | 0.9–2 | about 65 MB | |')
note(302, '   theta, s1_file)`; `stub_rows`.', "[R-WP-F1: the fixed store() also takes `ksharp` (ksharp.py's output for "
     "the same cells, checked by md5 and boxes).]")
# section 7: replaced by the corrected procedure
s7 = next(i for i, x in enumerate(L) if x.startswith('## 7. Run procedure'))
s8 = next(i for i, x in enumerate(L) if x.startswith('## 8. What waits'))
for n in range(s7 + 1, s8 + 1):
    E[n] = []
E[s7 + 1] = (['## 7. Run procedure (post-pass, pass k) [R-WP-F1: replaced]', '',
              '[R-WP-F1] WP-F1\'s procedure did not run as written: drun.sh refuses the NAME F_k and an existing OUTPUT, '
              'F1-b set no WPF_OUT and no working directory, cinf refused every make-h s1 file, and the undo missed the '
              'logs, the digests, F\'s outputs in P\'s tree and the PORT-B cache. The procedure below replaces it.', '']
             + open(V['proc_file'], encoding='utf-8').read().rstrip('\n').split('\n')[2:] + [''])

rep(419, '- On the 70 chunks, Σ^Π is proved on 22 %',
    '- [R-WP-F1] On the 70 chunks, Σ^Π is proved on 22 % of the cover cells against 70 % on the copy: exactly the cells')
rep(420, '  12.4716 to 12.6926.',
    '  where ϖ′ falls back to the stub; on the store-served cells a NaN from ϖ′\'s lower end −1.5 × 10⁻³²³ makes Σ^Π fail '
    '(§3.2). W at 0.125 rises from 12.4716 to 12.6926 with it.')

note(425, '  level 8.', '[R-WP-F1: with 𝔨_♯K_rec in the objective, 0.13 % at level 16.]')

o = []
for i, x in enumerate(L, 1):
    o.extend(E[i] if i in E else [x])
    o.extend(INS.get(i, []))
open(out, 'w', encoding='utf-8').write('\n'.join(o))
print('wrote', out, hashlib.md5(open(out, 'rb').read()).hexdigest())
