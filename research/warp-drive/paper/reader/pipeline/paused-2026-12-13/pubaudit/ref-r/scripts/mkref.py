import sys
src, dst = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8').read().split('\n')

def rep(old, new):
    hits = [i for i, l in enumerate(lines) if l == old]
    assert len(hits) == 1, (old, hits)
    i = hits[0]
    lines[i:i + 1] = new if isinstance(new, list) else [new]

# CTG23: title as printed on arXiv (only version v1)
rep('  characteristic Cauchy problem in higher dimensions*, preprint (2023). arXiv:2305.07306v1',
    '  characteristic Cauchy problem in higher dimension*, preprint (2023). arXiv:2305.07306v1')
# Hin21: version pinned (v1 is the only version)
rep('  (2021), 71–126. doi:10.2140/pmp.2021.2.71 arXiv:1811.07843',
    '  (2021), 71–126. doi:10.2140/pmp.2021.2.71 arXiv:1811.07843v1')
# Hin24a
rep('  preprint (2024). arXiv:2408.06712',
    '  preprint (2024). arXiv:2408.06712v1')
# HL19: volume and pages
rep('  Sci. Éc. Norm. Supér. (4) (2024). doi:10.24033/asens.2577 arXiv:1907.10743v2',
    '  Sci. Éc. Norm. Supér. (4) 57 (2024), 385–472. doi:10.24033/asens.2577 arXiv:1907.10743v2')
# HV24
rep('  conformal boundary*, preprint (2024). arXiv:2409.15460',
    '  conformal boundary*, preprint (2024). arXiv:2409.15460v1')
# Shu92: title as published ("non-compact"); the line stays within 120 characters, so no rewrap
rep('- [Shu92] M. A. Shubin, *Spectral theory of elliptic operators on noncompact manifolds*, in: Méthodes semi-classiques,',
    '- [Shu92] M. A. Shubin, *Spectral theory of elliptic operators on non-compact manifolds*, in: Méthodes semi-classiques,')

# remove IEEE19 and NIST15 entries (entry line plus indented continuation lines)
def drop(key):
    hits = [i for i, l in enumerate(lines) if l.startswith('- [%s] ' % key)]
    assert len(hits) == 1, (key, hits)
    i = hits[0]
    j = i + 1
    while j < len(lines) and lines[j].startswith('  '):
        j += 1
    print('dropping', key, 'lines', i + 1, 'to', j, ':', j - i, 'lines')
    del lines[i:j]

drop('IEEE19')
drop('NIST15')

out = '\n'.join(lines)
open(dst, 'w', encoding='utf-8').write(out)
over = [(n + 1, len(l)) for n, l in enumerate(out.split('\n')) if len(l) > 120]
print('lines over 120:', over)
print('entries:', sum(1 for l in out.split('\n') if l.startswith('- [')))
