"""Writes ../patches.json and checks each patch against the chapter as read: old occurs exactly once,
and every line of the patched file that the patch touches is at most 120 characters. Reads the chapters only."""
import json, os, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
here = os.path.dirname(os.path.abspath(__file__))
patches = [
    {"id": "RR02-m1", "file": "chapters/07-data.md",
     "old": "symmetric, with zero data at r = a. For s > 3/2 + 2 there is a unique solution, and",
     "new": "symmetric, with zero data at r = a. For an integer s > 3/2 + 2 there is a unique solution, and"},
    {"id": "RR02-m1", "file": "chapters/07-data.md",
     "old": "Fix s_1 > 3/2 + 4 and s := s_1 + 2.",
     "new": "Fix an integer s_1 > 3/2 + 4 and s := s_1 + 2."},
    {"id": "RR02-m2", "file": "chapters/09-past-construction.md",
     "old": "transported with γ = −3/2, of size C (t/t_n)^(3/2) ≤ C t^(3/2) t_n^(−3/2); so the difference tends to zero on every",
     "new": "transported with γ = −3/2 and fed by e ≤ C t_n⁻¹, of size C t/t_n; so the difference tends to zero on every"},
    {"id": "RR02-m3", "file": "chapters/09-past-construction.md",
     "old": "and φ_m, χ and ĝ_(m+1) are the transport solutions of [[lem:decay-calculus]] (d)\nthat vanish there. They "
            "vanish for v ≤ v_start, are T² × Z2 × Z2-invariant, satisfy S g = g ([[lem:quarter-turn]]),",
     "new": "and φ_m, χ and ĝ_(m+1) are the transport solutions, of (b) of [[lem:stage-system]]\n"
            "for φ_m and of [[lem:decay-calculus]] (d) for χ and ĝ_(m+1), that vanish there. They vanish for v ≤ v_start,\n"
            "are T² × Z2 × Z2-invariant, satisfy S g = g ([[lem:quarter-turn]]),"},
    {"id": "RR02-n1", "file": "chapters/07-data.md",
     "old": "(J, ρ) equals 2 G(n, ·), G := Gt(Ric)", "new": "(J, ρ) equals 2 Ein(n, ·), Ein := Gt(Ric)"},
    {"id": "RR02-n1", "file": "chapters/07-data.md",
     "old": "2 G(n, ·) = 2 Gt(E)(n, ·) + Z♭,  ", "new": "2 Ein(n, ·) = 2 Gt(E)(n, ·) + Z♭,"},
    {"id": "RR02-n1", "file": "chapters/07-data.md",
     "old": "2 G(g_app)(n, ·) = 2 Gt(E)(n, ·)", "new": "2 Ein(g_app)(n, ·) = 2 Gt(E)(n, ·)"},
    {"id": "RR02-n1", "file": "chapters/07-data.md",
     "old": "order-m mean of 2 G(g_app)(n, ·) on Σ", "new": "order-m mean of 2 Ein(g_app)(n, ·) on Σ"},
    {"id": "RR02-n2", "file": "chapters/09-past-construction.md",
     "old": "together contribute at most B/8 times the bound of each line:",
     "new": "together contribute at most one eighth of the bound of each line:"},
]
ok = True
texts = {}
for p in patches:
    f = P + p['file'].split('/', 1)[1]
    t = texts.setdefault(f, open(f, encoding='utf-8').read())
    n = t.count(p['old'])
    if n != 1:
        ok = False
        print('NOT UNIQUE (%d): %s %r' % (n, p['id'], p['old'][:60]))
for p in patches:  # apply all to the in-memory copies and measure the touched lines
    f = P + p['file'].split('/', 1)[1]
    t = texts[f]
    i = t.index(p['old'])
    texts[f] = t.replace(p['old'], p['new'], 1)
    t = texts[f]
    a = t.rfind('\n', 0, i) + 1
    b = t.find('\n', i + len(p['new']))
    for line in t[a:b].split('\n'):
        if len(line) > 120:
            ok = False
            print('TOO LONG (%d): %s %r' % (len(line), p['id'], line))
    print('%s  %s  touched lines: %s' % (p['id'], p['file'], [len(x) for x in t[a:b].split('\n')]))
json.dump(patches, open(os.path.join(here, '..', 'patches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
