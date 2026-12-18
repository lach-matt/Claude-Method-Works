import hashlib, re
P = 'proofs/P-APPC2.md'
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == '0f22e34f8da9356bf1f3d9d10be66419'
oldT = open(S + 'pres2/old_target.txt', encoding='utf-8').read()
oldO = open(S + 'pres2/old_outcomes.txt', encoding='utf-8').read()
newT = open(S + 'rpres2/appc_target.new.txt', encoding='utf-8').read()
newO = open(S + 'rpres2/appc_outcomes.new.txt', encoding='utf-8').read()
assert hashlib.md5(newT.encode()).hexdigest() == 'e8bb698581abfd0454f9be4270a23682'
assert hashlib.md5(newO.encode()).hexdigest() == '6a00494c4cfd8c77027f9b4dbae1f19e'
for o in (oldT, oldO):
    assert src.count(o) == 1
assert oldT.endswith('\n') and newT.endswith('\n') and oldO.endswith('\n') and newO.endswith('\n')
src = src.replace(oldT, newT, 1).replace(oldO, newO, 1)
# the pending entry for the targets (Placement notes, not chapter text)
oldP = ("  coordinator decides whether the targets of a certificate may rest on it or the constants are bounded first.\n")
newP = ("  coordinator decides whether the targets of a certificate may rest on it or the constants are bounded first. By the\n"
        "  author's decision of 2026-12-04 the constants are bounded first (proved, not sampled; sec:tl5-hfxi). With\n"
        "  sec:tl5-hfphi (P-RES2) the values of f are re-formed with the numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]] (b),\n"
        "  and the numbers 𝒢^ϱ_ij are entered with the certificates.\n")
assert src.count(oldP) == 1
src = src.replace(oldP, newP, 1)
lines = src.split('\n')
ci = lines.index('### Crosswalk rows'); pi = lines.index('### Placement')
# crosswalk rows: recompute the PENDING line of every row from its label's position
out = []
for k, l in enumerate(lines):
    if k > ci and l.startswith('    ') and '\t' in l and 'P-APPC2.md@PENDING:' in l:
        parts = l.split('\t')
        lab = parts[0].strip()
        hits = [j + 1 for j, x in enumerate(lines[:pi]) if ('{#%s}' % lab) in x]
        assert len(hits) == 1, (lab, hits)
        parts[1] = re.sub(r'@PENDING:\d+', '@PENDING:%d' % hits[0], parts[1])
        if lab == 'eq:appc-target':
            parts[3] = ('the element targets f_ij = f e^(phi_ij/2) and rho_ij = rho_t/(2 G^rho_ij); phi_ij the minimum of '
                        'phi over the points of U_ij in the tilted domain; G^rho_ij = max_(|J|<=3) G^Phi_J (mu = 1) on the '
                        'interior of U_ij')
        if lab == 'sec:appc-outcomes':
            parts[3] = ('targets rho_t (bound of rho / 10) and f (2f S_0[G] = bound of S[s_4] / 10) per case (G0w rule '
                        'targets / 10, thm:tl5-hfpsi4); B^Xi_ij against f_ij, B^rho_ij against rho_ij; f to be re-formed '
                        'with G^Phi_(j\'); outcomes pending')
        l = '\t'.join(parts)
    out.append(l)
src = '\n'.join(out)
open(P, 'w', encoding='utf-8').write(src)
print('ok', len(src.split('\n')), hashlib.md5(src.encode()).hexdigest())
