"""R2 (batch W), unit RR35: build patches.final.json, validate every patch against the corrected copy of the chapter
(front-c), and prepare a temporary copy of the paper's sources with all patches applied.
Validation: each old text occurs exactly once in the corrected copy (and, for information, in the repository copy);
new lines are at most 120 characters; the new text trips none of the paper's own forbidden patterns (taken from its
lint tool by import of the pattern list, without running the tool on the repository); every [[...]] label in new
text is defined somewhere in the chapters. Writes only under the scratchpad."""
import json, os, re, shutil, sys, hashlib
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad'
FRONT = S + '/pubaudit/front-c/63-own-data.md'
REPO = P + '/chapters/63-own-data.md'
REF = S + '/fullread/RR35/patches.json'
OUT = S + '/fullread/RR35/patches.final.json'
TMP = S + '/fullread/R2-W/tmpP-RR35'
TMP0 = S + '/fullread/R2-W/tmpP-RR35-base'

front = open(FRONT, encoding='utf-8').read()
repo = open(REPO, encoding='utf-8').read()
print('front-c md5', hashlib.md5(front.encode()).hexdigest(), ' repo md5', hashlib.md5(repo.encode()).hexdigest())
ref = {p['id']: p for p in json.load(open(REF, encoding='utf-8'))}

final = []
# RR35-m1, kept with its repair reworded (see REVIEW.md): same old text as the referee's.
final.append({"id": "RR35-m1", "file": "63-own-data.md", "old": ref['RR35-m1']['old'], "new":
    "[[eq:own-pointwise]] (the g_T satisfy it with constants independent of T, and its derivatives have order at most\n"
    "k1 − 2 ≤ k_J − 2: the bounds on derivatives of order at most k_J − 3 pass to the limit, the convergence being in\n"
    "C^(k_J−3), and those on derivatives of order k_J − 2, present only when k_J = k1, hold almost everywhere, as they\n"
    "bound the local Lipschitz constants of the derivatives of order k_J − 3 uniformly in T; the bounds with |β| = 0, the\n"
    "only ones that [[lem:own-two-continuations]] uses, hold everywhere), and has E_σ[Γ^α h_R^(J)] ≤ C ϑ(σ) → 0 as\n"
    "σ → −∞ for |α| ≤ k1. G-invariance passes to the limit."})
# RR35-n1 and RR35-n2, kept as they are.
final.append(ref['RR35-n1'])
final.append(ref['RR35-n2'])
# RR35-r2-1: completes m1 in the proof of lem:cutoff-independence.
final.append({"id": "RR35-r2-1", "file": "63-own-data.md", "old":
    "*Proof.* Let a_0 ∈ (0, ½). g := g^(J) satisfies the hypotheses of [[lem:own-two-continuations]] on g, as k_J − 3 ≥ 5.\n",
    "new":
    "*Proof.* Let a_0 ∈ (0, ½). g := g^(J) satisfies the hypotheses of [[lem:own-two-continuations]] on g, as k_J − 3 ≥ 5;\n"
    "when k_J = k1, the bounds of [[eq:own-pointwise]] on derivatives of order k_J − 2 hold only almost everywhere (Step 5\n"
    "of the proof of [[thm:own-continuation]]), but the proof of that lemma uses only the bounds with |β| = 0 of\n"
    "[[eq:own-pointwise]], which hold everywhere.\n"})
# RR35-r2-2: theta(T) as defined depended on the earlier start T-tilde; make it a function of T alone.
final.append({"id": "RR35-r2-2", "file": "63-own-data.md", "old":
    "W_(T̃) ∩ {t̃ ≤ T}, whose data are tails: 𝔈[h_(R,T̃)](T) ≤ C(𝔈(T̃) + 𝔉_(k1)(T̃, T) + (∫_(−∞)^T κ_Σ)²) =: ϑ(T), with\n"
    "𝔉(T̃, T) ≤ C(λ)|T|^(2a−7) (ℋ ∩ {t̃ ≤ T} lies in r ≥ |T| − C, [[lem:own-n-data]] (iii)), the cap at most\n"
    "C(λ, J)|T̃|^(2a−6) and ∫_(−∞)^T κ_Σ ≤ C λ |T|^(a−3). So the energy of ξ on W_T, estimated on the domains D_*(σ)\n"
    "of Step 2 with V_* → ∞, is at most C ϑ(T) → 0 as T → −∞, uniformly in T̃ < T: (g_T) is a Cauchy family in the\n",
    "new":
    "W_(T̃) ∩ {t̃ ≤ T}, whose data are tails: 𝔈[h_(R,T̃)](T) ≤ C(𝔈(T̃) + 𝔉_(k1)(T̃, T) + (∫_(−∞)^T κ_Σ)²), with\n"
    "𝔉(T̃, T) ≤ C(λ)|T|^(2a−7) (ℋ ∩ {t̃ ≤ T} lies in r ≥ |T| − C, [[lem:own-n-data]] (iii)), the cap at most\n"
    "C(λ, J)|T̃|^(2a−6) ≤ C(λ, J)|T|^(2a−6) and ∫_(−∞)^T κ_Σ ≤ C λ |T|^(a−3); as |T| ≥ 1, it follows that\n"
    "𝔈[h_(R,T̃)](T) ≤ ϑ(T) := C(λ, J)|T|^(2a−6) for every T̃ < T. So the energy of ξ on W_T, estimated on the domains\n"
    "D_*(σ) of Step 2 with V_* → ∞, is at most C ϑ(T) → 0 as T → −∞, uniformly in T̃ < T: (g_T) is a Cauchy family in the\n"})

# the paper's own forbidden patterns, read from its lint tool's source text (not executed on the repository)
src = open(P + '/lint.py', encoding='utf-8').read()
ns = {}
start = src.index('FORBIDDEN = [')
end = src.index('\n]\n', start) + 3
exec(compile(src[start:end], 'lint-patterns', 'exec'), {'re': re}, ns)
FORB = ns['FORBIDDEN']
labels = set()
for f in sorted(os.listdir(P + '/chapters')):
    if f.endswith('.md'):
        labels |= set(re.findall(r'\{#([a-z]+:[a-z0-9][a-z0-9_\-]*)\}', open(P + '/chapters/' + f, encoding='utf-8').read()))
ok = True
# negative control for the marker check: the line the coordinator's trial merge flagged must fire
assert re.match(r'^(\+|\*(?!Proof\.\*)|>|#|=|\||-|\d+\.)', '|β| = 0, which hold everywhere.')
assert not re.match(r'^(\+|\*(?!Proof\.\*)|>|#|=|\||-|\d+\.)', '*Proof.* Let a_0')
for p in final:
    cf, cr = front.count(p['old']), repo.count(p['old'])
    lens = [len(l) for l in p['new'].split('\n')]
    hits = []
    for pat, why in FORB:
        for l in p['new'].split('\n'):
            if re.search(pat, l):
                hits.append(why)
    # no wrapped line may start with a Markdown marker (the paper's lint rule, widened as the coordinator asked):
    # every new line except a first line that is the old text's own first line
    nl = p['new'].split('\n')
    for j, l in enumerate(nl):
        if j == 0 and l == p['old'].split('\n')[0]:
            continue
        if re.match(r'^(\+|\*(?!Proof\.\*)|>|#|=|\||-|\d+\.)', l):
            hits.append('marker at line start: ' + l[:40])
    refs = re.findall(r'\[\[([a-zA-Z]+:[a-z0-9][a-z0-9_\-]*)\]\]', p['new'])
    unres = [r for r in refs if r not in labels]
    print('%-10s old in front-c: %d, in repo: %d; max new line %d; forbidden: %s; refs %s unresolved %s'
          % (p['id'], cf, cr, max(lens), hits or 'none', refs, unres or 'none'))
    if cf != 1 or max(lens) > 120 or hits or unres:
        ok = False
if not ok:
    sys.exit('VALIDATION FAILED')
# apply to front-c copy, sequentially, each old once
t = front
for p in final:
    assert t.count(p['old']) == 1, p['id']
    t = t.replace(p['old'], p['new'])
# changed lines only where intended: diff summary
import difflib
d = list(difflib.unified_diff(front.split('\n'), t.split('\n'), lineterm='', n=0))
print('diff hunks:', sum(1 for l in d if l.startswith('@@')), '; lines -', sum(1 for l in d if l.startswith('-') and not l.startswith('---')),
      '+', sum(1 for l in d if l.startswith('+') and not l.startswith('+++')))
long_lines = [i + 1 for i, l in enumerate(t.split('\n')) if len(l) > 120]
print('lines over 120 in patched chapter:', long_lines or 'none')
# temporary copies of the paper's sources: patched and baseline (front-c unpatched)
for dst, body in [(TMP, t), (TMP0, front)]:
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)
    shutil.copytree(P + '/chapters', dst + '/chapters')
    for f in ['assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md']:
        shutil.copy(P + '/' + f, dst + '/' + f)
    open(dst + '/chapters/63-own-data.md', 'w', encoding='utf-8').write(body)
json.dump(final, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', OUT, hashlib.md5(open(OUT, 'rb').read()).hexdigest())
open(S + '/fullread/R2-W/checks-RR35/63-own-data.patched.md', 'w', encoding='utf-8').write(t)
print('patched chapter md5', hashlib.md5(t.encode()).hexdigest())
