# Second reader, batch AD: writes fullread/RR36/patches.final.json (the referee's four patches, RR36-m1 completed by
# the identification of the limit of the iteration with T^aΦ; the three RR36-n1 entries unchanged).
import json
ref = json.load(open('/tmp/claude-0/s/973586964190/scratchpad/fullread/RR36/patches.json', encoding='utf-8'))
assert [p['id'] for p in ref] == ['RR36-m1', 'RR36-n1', 'RR36-n1', 'RR36-n1']
m1 = dict(ref[0])
m1['new'] = ("(1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (V/f)dr < ∞. The bound of Step 2 grows with 𝒱 and\n"
             "does not apply on the strip; there the Picard iteration, with the data of T^aΦ on both null lines, has n-th\n"
             "increment at most C(∫∫|𝔠| d𝒰 d𝒱)^n/n!, C fixed by the supremum of the data (the iterated integrals run\n"
             "over chains ordered in both 𝒰 and 𝒱), and its limit is T^aΦ by the uniqueness argument of Step 2 on each\n"
             "rectangle; so sup|T^aΦ| < ∞ on the strip.")
final = [m1] + ref[1:]
out = '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR36/patches.final.json'
json.dump(final, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', out, len(final), 'entries')
