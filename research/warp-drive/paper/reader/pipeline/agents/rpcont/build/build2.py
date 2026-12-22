import re, sys
sys.path.insert(0, sys.argv[1])
from wraplib import wrap, check
S = sys.argv[2]; B = S + '/rpcont/build/'
t = open(B + 'stage1.md', encoding='utf-8').read()
def once(s, old, new):
    n = s.count(old)
    if n != 1: raise SystemExit('count %d for: %s' % (n, old[:90]))
    return s.replace(old, new)
def para(s, first='', rest=''): return '\n'.join(wrap(s, first=first, rest=rest))

# ---- head
t = once(t, 'edited and nothing is committed. It is to be checked independently before anything is merged.\n',
 'edited and nothing is committed. It is to be checked independently before anything is merged.\n\n' + para(
 '**Fixed copy.** This is R-P-CONT\'s fixed copy of that draft (2026-12-13, finished @@TIME@@ UTC), with every finding of '
 'the review `S/reader/reviews/R-P-CONT.md` applied; the review lists each change by finding. Elsewhere the text is '
 'P-CONT\'s draft, md5 78999e4d365dcfd76a063bcf4cfdbfad (the copy committed as `proofs/P-CONT.md` at eeb34c03, md5 '
 '606cabd51dcfa6fb5bf0912f56390b26, is the same draft with five long instruction lines rewrapped).') + '\n')
m = re.search(r'\*\*Merge condition \(the decision\'s own\):\*\*.*?proposed label\.\n', t, re.S)
t = t.replace(m.group(0), para(
 '**Merge condition (the decision\'s own):** merged only when the certificates it rests on are complete, that is when '
 'every marker of section 4 closes for every case the theorem states (section 6 gives the text if the cases close at '
 'different times). Before that it also needs, in the tree: Appendix C (`proofs/P-APPC2.md`) merged as '
 '`app:approximant` by its Placement items 1 to 3, with the change of site 2.14 made in it before or at its merge (the '
 'three rate markers, and what the targets marker must close with); and S-DATA\'s `lem:appc-data` merged into Appendix C '
 'with its markers admitted (`notes/reports/S-DATA.md` l.355 and l.424–447). `P-APPCPEND`, which the draft listed as a '
 'prerequisite, is already merged (commit 56924576). Of the @@NLAB@@ labels the new text cites, @@NDEF@@ are defined at '
 'the md5s below (in chapters/ or in `proofs/P-APPC2.md`); `thm:tl5-beyond` is defined here, and `lem:appc-data` is '
 'S-DATA\'s proposed label.') + '\n')
t = once(t, 'line numbers hold: 12092–12093, 4766–4773, 3617–3631, the insertion after 3615, 3574–3579, 3544–3546, 2548–2549,\n'
            '602–604, 21–23. The other four files have one site each.',
 'line numbers hold: 12092–12093, 4766–4773, 3617–3631, the insertion after 3615, 3574–3579, 3544–3546, 2548–2549,\n'
 '2010–2013 (site 2.15), 602–604, 21–23. The other four files have one site each, and Appendix C\'s change (site 2.14) is\n'
 'made in `proofs/P-APPC2.md` before or at its merge.')

# ---- new sites 2.14 and 2.15, after 2.13 and before section 3
old1316 = open(B + 'old_1316.txt', encoding='utf-8').read().rstrip('\n')
new1316 = once(' '.join(old1316.split('\n')),
 'each set of a finite covering of D^κ, and the rates are entered with the targets [[pending:computational-appc-targets]].',
 'each set of a finite covering of D^κ. The rates are entered with the targets [[pending:computational-appc-targets]], '
 'and that condition is shown for each case on a covering of its tilted domain [[pending:computational-appc-rates-1a]] '
 '[[pending:computational-appc-rates-2d]] [[pending:computational-appc-rates-1d]].')
n1316 = wrap(new1316); check(n1316)
targ_add = wrap(
 'The marker closes only with, for each case, numbers k₃^Ξ ≥ sup_(D^κ) k₃ and 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,Θ)] bounded as in '
 '[[lem:tl5-hfxi-theta]] (b), with 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ), so that 𝔰₁ satisfies '
 '[[eq:tl5-hftheta-s1]], and with the numbers of [[eq:appc-split]] proved bounds of the constants with index ℵ.',
 first='  ', rest='  ')
rates_bul = wrap(
 '[[pending:computational-appc-rates-1a]], [[pending:computational-appc-rates-2d]] and '
 '[[pending:computational-appc-rates-1d]]: hypothesis (b) of [[thm:tl5-hfaleph4]] for each case, which the certificates '
 'of the residual do not give. For each case: a finite covering 𝒰₁, …, 𝒰_L of the tilted domain, and on each set the '
 'matrices 𝔐̄_ℓ, Ē_(o,ℓ), Ē_(i,ℓ) and the numbers α_ℓ, β_ℓ of [[lem:tl5-hfxi-rates]] for 𝔐 := 𝔅_N, ℰ_o := E_o^N, '
 'ℰ_i := E_i^N with N = 4 and the rates (1 − ϑ₁) a_o and (1 − ϑ₂) a_i of the case, each bound proved, with 𝔘_ℓ positive '
 'semidefinite on every set. For (1, D_A) the inputs are the enclosures of the rate test that the author\'s decision of '
 '2026-12-13 runs (E); for (2, D*) and (1, D*) no run is planned yet.', first='- ', rest='  ')
check(targ_add); check(rates_bul)
old2010 = open(B + 'old_2010.txt', encoding='utf-8').read().rstrip('\n')
new2010 = once(' '.join(old2010.split('\n')), 'on an explicit region ([[thm:tl5-dn]]).',
               'on an explicit region, under explicit conditions on the two metrics ([[thm:tl5-dn]]).')
n2010 = wrap(new2010); check(n2010)
sites = '''### 2.14. proofs/P-APPC2.md, lines 1316–1320 and Placement item 2 (md5 a0e957744ba5f030344d021d992104e3)

''' + para('Appendix C, before or at its merge (review findings M1 and M2): hypothesis (b) of `thm:tl5-hfaleph4` gets '
 'markers of its own, and the closing of the targets marker names the numbers through which Step 3 shows the condition '
 'on 𝔰₁. Lines 1316–1320 are appendix text (the paragraph after `lem:appc-closing`); Placement item 2 is merge '
 'instruction.') + '''

Old (lines 1316–1320, 5 lines):

```text
''' + old1316 + '''
```

New (%d lines):

```text
''' % len(n1316) + '\n'.join(n1316) + '''
```

''' + para('Placement item 2: at the end of the bullet of `[[pending:computational-appc-targets]]`, which ends at line 1472 '
 '("... and the numbers 𝒢^ϱ_ij are entered with the certificates."), add:') + '''

```text
''' + '\n'.join(targ_add) + '''
```

and after that bullet, before the bullet of `[[pending:computational-appc-1a]]` (line 1473), insert:

```text
''' + '\n'.join(rates_bul) + '''
```

### 2.15. chapters/87-ten-l5.md, lines 2010–2013 (md5 102eaeba528380ac7603eeddbef2c08b)

''' + para('The overview of `sec:tl5-wg` (review finding n). The passage to the double-null gauge is said to hold under '
 'conditions, as at sites 2.3 and 2.5. Recommended: the solution of `thm:tl5-beyond` is close to ĝ, and the sentence as '
 'it stands reads as putting every solution close to ĝ into the double-null gauge.') + '''

Old (lines 2010–2013, 4 lines):

```text
''' + old2010 + '''
```

New (%d lines):

```text
''' % len(n2010) + '\n'.join(n2010) + '''
```

'''
t = once(t, '## 3. The proof in outline, with the labels it rests on\n', sites + '## 3. The proof in outline, with the labels it rests on\n')

# ---- section 3 outline
t = once(t, '''    and `sec:appc-spot`, for every element. Every element's use interval meets D^κ, by `def:appc-layouts` and
    `sec:appc-norm`.''', '''    and `sec:appc-spot`, for every element. Every element's use interval meets D^κ, by `def:appc-layouts`, so every
    element carries targets and a certificate (`sec:appc-norm`). The corners, recomputed by the reader with rational
    bounds, are u = −4.181156, −2.066352, −3.175470 and −1.485411.''')
t = once(t, '''- **Step 3: the hypotheses of `thm:tl5-hfaleph4`, at N = 4, in the setting of `sec:appc-outcomes`.**
''', '''- **Step 3: the hypotheses of `thm:tl5-hfaleph4`, at N = 4, in the setting of `sec:appc-outcomes`.**
  - The setting: 𝔰₁ satisfies `eq:tl5-hftheta-s1` by `lem:tl5-hfxi-theta` (b), which `rem:tl5-hfaleph-what` carries
    to `thm:tl5-hfaleph4`, with k₃^Ξ and 𝔰_θ^Ξ entered with the targets.
''')
t = once(t, '''  - (b), on the rates, comes from `lem:tl5-hfxi-rates` (a): the matrices 𝔘_ℓ are positive semidefinite on a finite
    covering. This is entered with the targets.''', '''  - (b), on the rates, comes from `lem:tl5-hfxi-rates` (a): the matrices 𝔘_ℓ are positive semidefinite on a finite
    covering, under the rate markers of site 2.14. (b) also gives the admissibility of a_o, a_i that the setting asks,
    the condition being nondecreasing in the rates.''')
t = once(t, '''  - The proof chain behind it is `thm:tl5-hfc`, then `lem:tl5-hfc-cont`, then `lem:tl5-continuation`, with y_σ = Y_σ of
    `def:tl5-hf-norm`. (H1), (H2) and (H4) come from the a priori estimate and persistence; (H3) comes from
    `eq:tl5-hfaleph-closing4` and Y_(1/2) = 0.''', '''  - Through the proofs it repeats, back to `thm:tl5-hfc` and `thm:tl5-hf4`, it obtains g from `lem:tl5-hfc-cont`,
    the form of `lem:tl5-continuation` with a threshold below 2A, with y_σ = Y_σ of `def:tl5-hf-norm`.''')
t = once(t, '''(`thm:tl5-wg-data`), and (W1)–(W4) of `def:tl5-wg-data` are pointwise conditions on N⁺ and N₀ ∪ N₁.''',
 '''(`thm:tl5-wg-data`), and (W1)–(W4) of `def:tl5-wg-data`, stated with N₀⁺ and N⁺, are pointwise conditions on N⁺
    alone.''')

# ---- section 4
t = once(t, '''The theorem is written to be true as stated once every marker below closes, the two prerequisite merges of section 0
are made, and the closing of `[[pending:computational-appc-targets]]` includes the rate test of item 2 in section 5.
It proposes no new marker, but item 2 of section 5 may need one.''', '''The theorem is written to be true as stated once every marker below closes and the prerequisite merges of section 0 are
made. It proposes three new markers, the rate markers of site 2.14, which Appendix C carries once that change is made.''')
t = once(t, '''| `[[pending:computational-appc-targets]]` | Step 3 (twice) | the setting of `thm:tl5-hfaleph4` (rates, 𝔰₁, ϑ₁, ϑ₂, r_ℵ, s_ℵ, the split), and its hypothesis (b) |''',
 '''| `[[pending:computational-appc-targets]]` | Step 3 | the setting of `thm:tl5-hfaleph4` (rates, 𝔰₁ with k₃^Ξ and 𝔰_θ^Ξ, ϑ₁, ϑ₂, r_ℵ, s_ℵ, the split) |''')
t = once(t, '''**Which markers each part needs.**''', '''Proposed by this fixed copy (site 2.14), to be added to Appendix C:

| marker | used in | for |
|---|---|---|
| `[[pending:computational-appc-rates-1a]]`, `-2d`, `-1d` | Step 3 | hypothesis (b) of `thm:tl5-hfaleph4` for each case: 𝔘_ℓ positive semidefinite on a finite covering of D^κ |

**Which markers each part needs.**''')
t = once(t, '''`lem-appc-data`, together with that case's three suffixed markers (`-1a` for (1, D_A), `-2d` for (2, D*), `-1d` for
(1, D*)).''', '''`lem-appc-data`, together with that case's suffixed markers in the four families `appc`, `appc-data`, `appc-gauge` and
`appc-rates` (`-1a` for (1, D_A), `-2d` for (2, D*), `-1d` for (1, D*)).''')

# ---- section 5 annotations
def after_item(t, anchor, add):
    i = t.index(anchor)
    return t[:i] + add + t[i:]
t = after_item(t, '3. **R > 0 on the region is used but not stated in Appendix C.**',
 '   - *Settled by the review (M1).* No certificate covers (b) for any case. The fixed copy adds\n'
 '     `[[pending:computational-appc-rates-1a]]`, `-2d` and `-1d` (site 2.14), and Step 3 cites them. SCOPE-W does plan\n'
 '     E per case for D* (l.95–150), but no decision runs it.\n')
t = after_item(t, '4. **K̄₁ is enclosed per case',
 '   - *The review* recomputed the corners with rational bounds: −4.181156, −2.066352, −3.175470, −1.485411; τ₁ is at\n'
 '     most −4.1665 and −1.4708 there and τ₂ at most 2.0477. "Meets" is what is needed: each certificate covers its whole\n'
 '     box 𝔅 ⊃ U_ij, and the U_ij cover the region.\n')
t = after_item(t, '5. **u⁺ is fixed below −1.**',
 '   *Settled by the review.* `thm:tl5-xt` (c) itself takes any K̄₁ ≥ K₁, K₁ given by the formula of `lem:tl5-xt-gauge`\n'
 '   (a); Step 2 is right as written.\n')
t = after_item(t, '6. **Uniqueness is within the reduced problem',
 '   - *Settled by the review.* G^♯ at the points of N is given by `thm:tl5-wg-data` from ĝ and g_N on N⁺ alone, and\n'
 '     (W1)–(W4) are conditions on N⁺ alone; so the solution does not depend on the choice of u⁺ ∈ (u*, −1), and the\n'
 '     statement may keep "u⁺ ∈ (u*, −1)" as it is.\n')
t = after_item(t, '9. **If the cases close at different times.**',
 '   - *Settled by the review.* The decision places the statement in sec:tl5-beyond; the placement after l.12093\n'
 '     would not follow it and is not proposed.\n')
t = after_item(t, '10. **Provisional numbers.**',
 '   - *Drafted by the review:* section 6 below.\n')

# ---- rewrap long instruction lines outside code blocks
out, inblock = [], False
for l in t.split('\n'):
    if l.startswith('```'): inblock = not inblock; out.append(l); continue
    if not inblock and len(l) > 120 and not l.startswith('|'):
        ind = re.match(r'^(\s*(?:[-*] |\d+\. )?)', l).group(1)
        rest = ' ' * len(ind)
        out.extend(wrap(l[len(ind):], first=ind, rest=rest))
    else: out.append(l)
t = '\n'.join(out)
open(B + 'stage2.md', 'w', encoding='utf-8').write(t)
print('stage2 ok')
