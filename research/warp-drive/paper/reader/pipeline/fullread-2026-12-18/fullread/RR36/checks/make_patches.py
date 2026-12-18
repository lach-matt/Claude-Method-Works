# Builds patches.json for unit RR36 and checks: each old occurs exactly once, new lines <= 120 characters.
import json, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
patches = []
f45 = '64-rw-gauge.md'
patches.append({'id': 'RR36-m1', 'file': 'chapters/' + f45,
  'old': ("(1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (V/f)dr < ∞, so the Picard bound of Step 2 gives\n"
          "sup|T^aΦ| < ∞ on the strip."),
  'new': ("(1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (V/f)dr < ∞. The bound of Step 2 grows with 𝒱 and\n"
          "does not apply on the strip; there the Picard iteration, with the data of T^aΦ on both null lines, has n-th\n"
          "increment at most C(∫∫|𝔠| d𝒰 d𝒱)^n/n!, C fixed by the supremum of the data (the iterated integrals run\n"
          "over chains ordered in both 𝒰 and 𝒱), so sup|T^aΦ| < ∞ on the strip.")})
f46 = '65-harmonic-structure.md'
patches.append({'id': 'RR36-n1', 'file': 'chapters/' + f46,
  'old': "    W* := r⁻²dv − dr/(r(r + r_h)) = r⁻²dt + r_hr⁻³f⁻¹dr\n",
  'new': "    W* := r⁻²dv − dr/(r(r + r_h)) = r⁻²dt_s + r_hr⁻³f⁻¹dr\n"})
patches.append({'id': 'RR36-n1', 'file': 'chapters/' + f46,
  'old': ("the stationary solutions on {r > r_h} are A dt + B dr with A = a_0 + a_2r⁻² and\n"
          "B = b_3r⁻³f⁻¹ + b_1rf⁻¹. Boundedness forces b_1 = 0. In the ingoing chart, dt = dv − f⁻¹dr, so the form is"),
  'new': ("the stationary solutions on {r > r_h} are A dt_s + B dr with A = a_0 + a_2r⁻² and\n"
          "B = b_3r⁻³f⁻¹ + b_1rf⁻¹. Boundedness forces b_1 = 0. In the ingoing chart, dt_s = dv − f⁻¹dr, so the form is")})
patches.append({'id': 'RR36-n1', 'file': 'chapters/' + f46,
  'old': ("a_0 = 1, a_2 = 0 gives dt + r_h³r⁻³f⁻¹dr, which equals m₀W* − (∂_v)^♭ as "
          "(∂_v)^♭ = (∂_t)^♭ = −f dt = −dt + m₀r⁻²dt."),
  'new': ("a_0 = 1, a_2 = 0 gives dt_s + r_h³r⁻³f⁻¹dr, which equals m₀W* − (∂_v)^♭ as "
          "(∂_v)^♭ = −f dt_s = −dt_s + m₀r⁻²dt_s.")})
ok = True
for p in patches:
    txt = open(P + p['file'].split('/')[-1], encoding='utf-8').read()
    c = txt.count(p['old'])
    # the new text must sit in the file's line structure: measure the full resulting lines
    i = txt.find(p['old'])
    s = txt.rfind('\n', 0, i) + 1
    e = txt.find('\n', i + len(p['old']))
    full = txt[s:i] + p['new'] + txt[i + len(p['old']):e]
    lens = [len(l) for l in full.split('\n')]
    print(p['id'], p['file'], 'occurrences:', c, 'resulting line lengths:', lens)
    ok = ok and c == 1 and max(lens) <= 120
print('all patches valid:', ok)
out = '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR36/patches.json'
json.dump(patches, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', out)
