#!/usr/bin/env python3
"""Assemble the final report WPH_final.md from the template WPH.md and the section drafts (summary.md, sec3.md,
sec4.md, sec48.md, findings.md, sec5.md), with the tables formatted by mkreport.py and the figures read from the logs
and JSON outputs. No computation of results; formatting only. (Not the repository's assemble.py.)"""
import hashlib, json, os, re, subprocess, sys

W = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(W, f)).read()
NAME = {'1DA': '(1, D_A)', '2Ds': '(2, D*)', '1Ds': '(1, D*)', '2DA': '(2, D_A)'}


def sci(x):
    m, e = ('%.1e' % x).split('e')
    sup = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
    return '%s·10%s' % (m, str(int(e)).translate(sup))


def cpu_of(log, key):
    v = None
    for ln in open(os.path.join(W, log)):
        if key in ln:
            v = ln
    return v


def main():
    sel = rd('selftest.log')
    nok = len(re.findall(r'^ok ', sel, re.M)); nfail = len(re.findall(r'^FAIL ', sel, re.M))
    assert nfail == 0 and 'all checks pass' in sel, 'selftest not clean'
    cq = lambda k: re.search(r'cpu_s ([0-9.]+)', cpu_of('cpu_quick.log', k)).group(1)
    st_cpu, va_cpu, v5_cpu = cq('h_selftest.py'), cq('validate.py rc'), cq('validate_t5.py')
    V = json.load(open(os.path.join(W, 'validate_out.json')))
    T = json.load(open(os.path.join(W, 'validate_t5_out.json')))
    tabs = subprocess.run([sys.executable, os.path.join(W, 'mkreport.py')], capture_output=True, text=True, check=True).stdout
    i = tabs.index('\n#### T5 formed')
    tabs_main, tabs_t5 = tabs[:i], tabs[i:]
    # T5 prose
    cases = list(T)
    ident = all(T[t]['rows_identical'] and T[t]['rule_identical'] for t in cases)
    same = all(T[t][cr]['pins_rule'] == T[t][cr]['rec_pins_rule'] and T[t][cr]['pins_sf'] == T[t][cr]['rec_pins_sf']
               and T[t][cr]['rule'] == V[t][cr]['rule_row'] and T[t][cr]['same_floor'] == V[t][cr]['same_floor_row']
               for t in cases for cr in ('cr1', 'cr0.1'))
    w_eta = max(T[t][cr]['worst']['f4_eta0'][0] for t in cases for cr in ('cr1', 'cr0.1'))
    w_all = max(T[t][cr]['worst'][k][0] for t in cases for cr in ('cr1', 'cr0.1') for k in T[t][cr]['worst']
                if k not in ('eta0_by', 'f3_by', 'f21_xa'))
    mism = sum(T[t][cr]['worst'][k][0] for t in cases for cr in ('cr1', 'cr0.1') for k in ('eta0_by', 'f3_by'))
    by = sorted(set(T[t][cr]['eta0_by_rule'] for t in cases for cr in ('cr1', 'cr0.1')))
    byname = ['𝔰₁/2', '(r/2)/(R₀ + r_M0)', '𝔰₁/L_η']
    t5 = ('**Result (computed).** %s: in %s the instrumented rows equal the XSC record\'s %s. With T5 formed from R₀, '
          'r_M0 and L_η, H reproduces the record\'s η₀ (f4) within %s decades and every other logarithmic field within '
          '%s, with %d mismatches of the binding term of ϱ or of η₀. The binding term of η₀ at every rule row is %s. '
          'The rule row, the same-floor row and all pins equal the record\'s %s, at both c_r.'
          % ('All four cases' if len(cases) == 4 else 'Three cases' if len(cases) == 3 else '%d cases' % len(cases), ', '.join(NAME[t] for t in cases),
             'field for field' if ident else 'NOT field for field (see the table)', sci(w_eta), sci(w_all), mism,
             ' and '.join(byname[b] for b in by), 'in every case' if same else 'NOT in every case (see the table)'))
    if len(cases) < 4:
        t5 += ' ' + ', '.join(NAME[t] for t in NAME if t not in cases) + ' was not run (§6).'
    t5sum = ('With T5 formed from its coefficients (an instrumented copy of the evaluator, all four cases), H also '
             'reproduces η₀ and the same rows and pins.' if len(cases) == 4 and ident and same and mism == 0 else
             'T5 formed: %d of four cases reproduced (§4.6).' % len(cases))
    # costs of the instrumented 2DA run
    l2 = cpu_of('ev/cpu.log', '2 4 -2.0 3e-05 rc')
    m = re.search(r'cpu_s ([0-9.]+) \(user ([0-9.]+) sys ([0-9.]+)\) VmHWM_MB ([0-9]+) maxrss_MB ([0-9]+) wall_s ([0-9]+)', l2 or '')
    e2 = ('%s (%s + %s)' % m.group(1, 2, 3)) if m else 'not run'
    m2 = (('{:,} MB (VmHWM and ru_maxrss)'.format(int(m.group(4)))) if m.group(4) == m.group(5) else
          '{:,} MB VmHWM, {:,} MB ru_maxrss'.format(int(m.group(4)), int(m.group(5)))) if m else '–'
    w2 = ('{:,} s'.format(int(m.group(6)))) if m else '–'
    # sections
    summ = rd('summary.md').replace('⟨NCHK⟩', str(nok)).replace('⟨T5SUM⟩', t5sum)
    s3 = rd('sec3.md').replace('⟨NCHK⟩', str(nok)).replace('⟨ST_CPU⟩', st_cpu)
    s4 = rd('sec4.md').replace('⟨TABLES⟩', tabs_main.strip('\n')).replace('⟨T5⟩', t5 + '\n' + tabs_t5.rstrip('\n'))
    s4 = s4.replace('### 4.8 Differences and findings', rd('sec48.md').rstrip('\n') + '\n\n### 4.8 Differences and findings')
    s4 = s4.replace('⟨FINDINGS⟩', rd('findings.md').rstrip('\n'))
    s5 = rd('sec5.md').replace('⟨ST_CPU⟩', st_cpu).replace('⟨VA_CPU⟩', va_cpu).replace('⟨V5_CPU⟩', v5_cpu)
    s5 = s5.replace('⟨E2DA⟩', e2).replace('⟨M2DA⟩', m2).replace('⟨W2DA⟩', w2)
    files = ['h.py', 'h_selftest.py', 'conv.py', 'validate.py', 'validate_t5.py', 'wnorm.py', 'cost.py', 'mkreport.py',
             'mkfinal.py', 'quick.sh', 'ev/levelM_wph.py', 'ev/chainH3.sh', 'ev/chainH2.sh', 'ev/cpu.py', 'ev/cpu2.py',
             'selftest.log', 'validate.log', 'validate_out.json', 'validate_t5.log', 'validate_t5_out.json', 'wnorm.log',
             'wnorm_out.json', 'cost.log', 'cpu_quick.log', 'ev/cpu.log', 'ev/runs.log',
             'levelV_s1_4_-2.0_vq_dDK_WPH.json', 'levelV_s2_4_-1.1_vq_dDK_WPH.json', 'levelV_s1_4_-1.1_vq_dDK_WPH.json',
             'levelV_s2_4_-2.0_vq_dDK_WPH.json', 'src/levelM_dz.py',
             'rec/levelV_s1_4_-2.0_vq_dDK_XSC.json', 'rec/levelV_s2_4_-2.0_vq_dDK_XSC.json',
             'rec/levelV_s1_4_-1.1_vq_dDK_XSC.json', 'rec/levelV_s2_4_-1.1_vq_dDK_XSC.json', 'NOTES.md']
    what = {'h.py': 'H: arithmetic, schema, chain, A1, rule, same-floor, pins, element targets, s1_choice, run_blocked',
            'h_selftest.py': 'the selftests (§3)', 'conv.py': 'records → WPH/1 cases (T5 given)',
            'validate.py': 'validation against the records (§4.2–4.5)', 'validate_t5.py': 'validation with T5 formed (§4.6)',
            'wnorm.py': 'W\'s normalisation, and WPF\'s W at the (1, D_A) rule row (§4.7)', 'cost.py': 'per-row cost (§5)', 'mkreport.py': '§4 tables',
            'mkfinal.py': 'this report\'s assembly', 'quick.sh': 'the short runs in order',
            'ev/levelM_wph.py': 'levelM_dz.py with one read-out statement after line 2593',
            'ev/chainH3.sh': 'the instrumented runs of 2026-12-11', 'ev/chainH2.sh': 'the instrumented runs of 2026-12-06',
            'ev/cpu.py': 'CPU and ru_maxrss of a child', 'ev/cpu2.py': 'the same, with VmHWM polled and a 2.5 GB cap',
            'src/levelM_dz.py': 'copy of COMB27\'s evaluator', 'NOTES.md': 'working notes'}
    rows = ['| file | md5 | what |', '|---|---|---|']
    for f in files:
        p = os.path.join(W, f)
        if not os.path.exists(p):
            rows.append('| `%s` | – | not present |' % f)
            continue
        rows.append('| `%s` | %s | %s |' % (f, hashlib.md5(open(p, 'rb').read()).hexdigest()[:8],
                                           what.get(f, "COMB27's record, copied" if f.startswith('rec/') else 'instrumented record (§4.6)' if f.endswith('_WPH.json') else 'output' if f.endswith(('.log', '.json')) else '')))
    rows.append('\nThe case files are in `S/wph/cases/` (`<tag>_cr<c>.json`, T5 given; `<tag>_form_cr<c>.json`, T5 '
                'formed). The 2026-12-06 logs, and the files changed on 2026-12-11 as they were before, are in `S/wph/run1/`.')
    tpl = rd('WPH.md')
    out = (tpl.replace('⟨SUMMARY⟩', summ.rstrip('\n')).replace('⟨SELFTESTS⟩', s3.rstrip('\n'))
           .replace('⟨VALIDATION⟩', s4.rstrip('\n'))
           .replace('⟨COSTS⟩', s5.rstrip('\n')).replace('⟨FILES⟩', '\n'.join(rows)))
    left = re.findall(r'⟨[A-Z0-9_]+⟩', out)
    open(os.path.join(W, 'WPH_final.md'), 'w').write(out)
    print('written WPH_final.md; checks %d; placeholders left %s' % (nok, left))


if __name__ == '__main__':
    main()
