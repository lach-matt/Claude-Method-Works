#!/usr/bin/env python3
"""R2-B: write RR34/patches.final.json and RR01/patches.final.json (the referees' patches kept as they are, plus the
second reader's own), and check each old text against the chapter files as they stand."""
import json, os
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'

own = {
 'RR34': [
  {"id": "RR34-r2-1", "file": "60-settling-proof.md",
   "old": "There are C_J and λ_1 > 0, depending on Ω′ and J, such that for 0 < λ ≤ λ_1, on",
   "new": "There are C_J and λ_J > 0, depending on Ω′ and J, such that for 0 < λ ≤ λ_J, on"},
  {"id": "RR34-r2-1", "file": "60-settling-proof.md",
   "old": "there are M and λ_1 > 0\nsuch that 𝒩_K(τ) ≤ Mλ^K on [τ0, τ′_end] for 0 < λ ≤ λ_1,",
   "new": "there are M and λ_J > 0\nsuch that 𝒩_K(τ) ≤ Mλ^K on [τ0, τ′_end] for 0 < λ ≤ λ_J,"},
 ],
 'RR01': [
  {"id": "RR01-r2-1", "file": "00-front.md",
   "old": "has one zero on each column crossing the horizon, converging\nto it at O(λ)",
   "new": "has one zero on each column that crosses the horizon by a\nfixed margin, converging to the horizon\nat O(λ)"},
  {"id": "RR01-r2-2", "file": "82-vlasov.md",
   "old": "and for λ ≤ λ1 the terms λ[h] change them by at most half.",
   "new": "and for λ small enough the terms λ[h] change them by at most half."},
 ],
}
for u in ('RR34', 'RR01'):
    ps = json.load(open(os.path.join(S, u, 'patches.json'), encoding='utf-8')) + own[u]
    for p in ps:
        t = open(os.path.join(P, p['file']), encoding='utf-8').read()
        assert t.count(p['old']) == 1, (p['id'], t.count(p['old']))
        assert all(len(l) <= 120 for l in p['new'].split('\n')), p['id']
    out = os.path.join(S, u, 'patches.final.json')
    json.dump(ps, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(u, len(ps), 'patches written to', out)
