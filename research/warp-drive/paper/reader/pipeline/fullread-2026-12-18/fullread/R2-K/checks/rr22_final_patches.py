"""R2-K: build RR22/patches.final.json from the referee's patches.json, check every patch, and apply the set to a temporary
copy of the reader's edition (chapters, assemble, lint, OUTLINE, STYLE) under R2-K/tmpP; then run the paper's own
assemble --check and lint --chapters on that copy and on an unpatched baseline copy. Never touches the repository.
Run: python3 -I rr22_final_patches.py"""
import json, os, re, shutil, subprocess, sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
F = '35-s16-iota-plus.md'
src = open(os.path.join(P, 'chapters', F), encoding='utf-8').read()

ref = json.load(open(os.path.join(S, 'RR22', 'patches.json'), encoding='utf-8'))
final = []
for p in ref:
    q = dict(p)
    if q['id'] == 'RR22-n1':
        # the referee's new text reuses v_1, which the backward half of the same proof (two lines up) uses for the limit
        assert 'its limit were v_1 < 0' in src
        q['new'] = ('𝖧v ≤ −c(v′, v_0) < 0 on {v′ ≤ v ≤ v_0} for −2 < v′ < v_0 < 0, so v reaches every value in (−2, v_0). ∎')
    if q['id'] == 'RR22-m1d':
        # the referee's text, with its first sentence saying what is restricted (the sign of H_p Phi), lines reflowed
        q['new'] = (
            '*Monotonicity of Φ.* Its sign is needed only near Σ over {v > −½}, as 𝖻 = b_in over {v ≤ −¼}.\n'
            'H_pΦ = ψf_2f_1′(ξ̃)H_pξ̃ + f_1f_2H_pψ, as H_p|η|² = 0 identically on {v < 4} ([[lem:iii-g-4-1]] (b)) and, in the\n'
            'cone region, {G_(ι,1), R²|η_cħ|²} = {v²p, |η|²} = 0 likewise. The second term vanishes on a neighbourhood of\n'
            'Σ ∩ {v > −½}: supp dψ ∩ supp(f_1(ξ̃)f_2(|η|²)) is compact, as ψ has compact support, and does not meet\n'
            'Σ ∩ {v ≥ −½}, as ψ = 1 near 𝒞. For the first, f_1′ ≤ 0, and H_pξ̃ > 0 on\n'
            '𝒞′ := Σ ∩ supp f_1′(ξ̃) ∩ supp f_2(|η|²) ∩ {v ≥ −½}, a compact set: over {v < 4} by [[lem:iii-g-4-1]] (b), as\n'
            'η ≠ 0 on 𝒞′ (there ξ̃ ∈ [−2 + δ′, −δ′], while ξ̃ ∈ {−2, 0} where η = 0); over the cone region by\n'
            '[[lem:iii-g-4-1]] (e), as −ξ_cħ = −ξ̃/(1 + 2R) ≥ δ′/(1 + 2R) and ξ̃ + 2 ≥ δ′, so 𝖧ξ̃ ≥ 2δ′²/(1 + 2R). By\n'
            'continuity H_pξ̃ > 0 on a neighbourhood O′ of 𝒞′. The compact set\n'
            '(supp ψ ∩ supp f_1′(ξ̃) ∩ supp f_2(|η|²) ∩ {v ≥ −½}) ∖ O′ does not meet Σ, so on a neighbourhood of Σ ∩ {v > −½}\n'
            'the first term is ≤ 0.\n')
        # the same words as the referee's, apart from the first sentence
        import re as _re
        norm = lambda x: _re.sub(r'\s+', ' ', x).strip()
        ref_words = norm(p['new']).replace('Only Σ over {v > −½} matters,', 'Its sign is needed only near Σ over {v > −½},')
        assert norm(q['new']) == ref_words, (norm(q['new']), ref_words)
    final.append(q)
final.append({
    'id': 'RR22-r2-1', 'file': F,
    'old': '*The face F_K.* At R = 0, |η|² = 0, and on a neighbourhood of Σ ∩ F_K, ψ = 1, so\n',
    'new': ('*The face F_K.* At R = 0, |η|² = 0, and on a neighbourhood of Σ ∩ F_K, Φ = f_1(ξ̃), as ψ = 1 near the points\n'
            'of 𝒞 and f_1(ξ̃) = 0 near the others; so\n')})

# ---- per-patch checks against the unpatched file
sys.dont_write_bytecode = True
import importlib.util
lcopy = os.path.join(S, 'R2-K', 'checks', 'lint_copy_for_regexes.py')
shutil.copy2(os.path.join(P, 'lint.py'), lcopy)
spec = importlib.util.spec_from_file_location('lintmod', lcopy)
lintmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(lintmod)
defs = set()
for fn in os.listdir(os.path.join(P, 'chapters')):
    if fn.endswith('.md'):
        defs |= set(m.group(1) + ':' + m.group(2) for m in lintmod.DEF_RX.finditer(open(os.path.join(P, 'chapters', fn),
                                                                                        encoding='utf-8').read()))
bad = 0
for p in final:
    n = src.count(p['old'])
    i = src.index(p['old']) if n == 1 else -1
    a = src.rfind('\n', 0, i) + 1; j = i + len(p['old']); b = src.find('\n', j); b = len(src) if b < 0 else b
    seg = src[a:i] + p['new'] + src[j:b]
    old_lines = set(src[a:b].split('\n'))
    long = [len(l) for l in seg.split('\n') if len(l) > 120 and l not in old_lines]
    forb = sorted({why for l in p['new'].split('\n') for rx, why in lintmod.RX if rx.search(l)
                   and not any(rx.search(o) for o in old_lines)})
    refs = [m.group(1) + ':' + m.group(2) for m in lintmod.REF_RX.finditer(p['new'])]
    unres = [r for r in refs if r not in defs]
    ok = n == 1 and not long and not forb and not unres
    bad += not ok
    print('%-10s occ=%d long=%s forbidden=%s refs=%d unresolved=%s %s' % (p['id'], n, long, forb, len(refs), unres,
                                                                         'OK' if ok else 'BAD'))
# ---- sequential application (each old still occurs exactly once when its turn comes)
t = src
for p in final:
    c = t.count(p['old'])
    assert c == 1, (p['id'], c)
    t = t.replace(p['old'], p['new'])
print('sequential application: all %d olds occur once at their turn' % len(final))
# no other line of the file changed: the diff is confined to the patched blocks
import difflib
d = [l for l in difflib.unified_diff(src.split('\n'), t.split('\n'), lineterm='', n=0) if l.startswith(('+', '-'))
     and not l.startswith(('+++', '---'))]
print('changed lines: %d removed, %d added' % (sum(l.startswith('-') for l in d), sum(l.startswith('+') for l in d)))
mx = max(len(l) for l in t.split('\n'))
print('longest line of the patched file: %d characters' % mx)

out = os.path.join(S, 'RR22', 'patches.final.json')
json.dump(final, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(final), 'patches,', bad, 'bad')

# ---- temp copies and the paper's own tools
root = os.path.join(S, 'R2-K', 'tmpP')
for name, patched in (('base', False), ('patched', True)):
    d = os.path.join(root, name)
    if os.path.isdir(d):
        shutil.rmtree(d)
    shutil.copytree(os.path.join(P, 'chapters'), os.path.join(d, 'chapters'))
    for fn in ('assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md'):
        shutil.copy2(os.path.join(P, fn), os.path.join(d, fn))
    if patched:
        open(os.path.join(d, 'chapters', F), 'w', encoding='utf-8').write(t)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    for args in (['assemble.py', '--check'], ['lint.py', '--chapters']):
        r = subprocess.run([sys.executable, '-I', '-B', os.path.join(d, args[0])] + args[1:], cwd=d,
                           capture_output=True, text=True, env=env)
        lines = (r.stdout + r.stderr).strip().split('\n')
        print('[%s] %s -> exit %d; %s' % (name, ' '.join(args), r.returncode, ' | '.join(lines[-3:])))
    assert not os.path.exists(os.path.join(d, 'PAPER.md'))
