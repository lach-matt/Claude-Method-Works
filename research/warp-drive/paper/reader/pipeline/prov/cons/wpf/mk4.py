"""WPF: the numeric tables of the report's §4 and §5 for one case, from out/*.json (Markdown to stdout).
usage: mk4.py SEED DOM.  Ratios are text / evaluator at the evaluator's nodes (FLOAT stub)."""
import sys, os, json, math, glob

HERE = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(HERE, 'out')
NAME = {'A': 'D_A', 'S': 'D*'}

ROWS = [  # key, label, attribution when the ratio is not 1 to rounding
    ('F3_varpi1', 'ϖ₁ (5794)', ''),
    ('F3_varpip', 'ϖ′ (6523–6524)', ''),
    ('F4_alpha_plain', 'α^(N−1,μ) (5644)', ''),
    ('F4_alpha_aleph_text_vs_evrow0_formula', 'α^ℵ (11891), a_∅ = 0, against the evaluator\'s row-0 formula', ''),
    ('F4_alpha_aleph_evaluator_row0', 'α^ℵ against alk_ev (derived by subtraction)', 'evaluator: alk_ev is K1M minus the rest; the column is the cancellation'),
    ('F4_aA_B1_text', '𝔞_𝔄(B), |B| = 1 (11912–11916)', ''),
    ('F4_aA_W7_text', '𝔞_𝔄(𝔚), n = 7 (11912–11916)', ''),
    ('F4_aA_V2_text', '𝔞_𝔄(𝔙), j = 2 (11912–11916)', ''),
    ('F5_ksharp', '𝔨_♯ (6627)', ''),
    ('F5_ktr2', '𝔨_tr² (8473)', ''),
    ('F5_Krec_r', 'K_rec^r (8486–8487)', ''),
    ('F5_rsharp_vs_RS_FH', '𝔯_♯ (6627)', ''),
    ('F5_k1p_mu_N-1', 'k₁^(N−1,μ,p) (6865)', ''),
    ('F5_k1p_mu_N-1_textalpha', 'k₁^(N−1,μ,p) with the text\'s α^ℵ', ''),
    ('F5_k1p_nu_N-1', 'k₁^(N−1,ν,p)', ''),
    ('F5_k1r_mu_N-1', 'k₁^(N−1,μ,r) (8544)', ''),
    ('F6_lD_Theta_n1', '𝔩_D^Θ, n = 1 (10890)', ''),
    ('F6_lJ_Theta_n1', '𝔩_J^Θ, n = 1 (10891–10892)', ''),
    ('F6_lD_Theta_n7', '𝔩_D^Θ, n = 7', ''),
    ('F6_lJ_Theta_n7', '𝔩_J^Θ, n = 7', ''),
    ('F6_lD_Pi_n1', '𝔩_D^Π, n = 1 (10834)', 'evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text\'s 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger'),
    ('F6_lD_Pi_n7', '𝔩_D^Π, n = 7', 'as n = 1'),
    ('F6_lJdprime_Pi_n1', '𝔩_J^(∂′), n = 1 (10835, 10875)', 'evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term'),
    ('F6_lJdprime_Pi_n7', '𝔩_J^(∂′), n = 7', 'as n = 1'),
    ('F6_l_Omega_V2', '𝔩^Ω(𝔙) (11227–11229)', ''),
    ('F7_bracket_n1', 'C₁^Π bracket, n = 1 (10882–10884)', ''),
    ('F7_bracket_n7', 'C₁^Π bracket, n = 7', ''),
    ('F8_krec_vs_r18obj', '𝔨_rec^r (8683) against r18_obj', ''),
    ('F8_krec_vs_xkrec', '𝔨_rec^r against x_krec', ''),
    ('F9_entry', 'entry (6415, 9566–9568)', ''),
    ('G6_ao', '𝔞_o (5832 → 11966)', ''),
    ('G6_ai', '𝔞_i', ''),
    ('G6_aoL_vs_f0_entry', '𝔣₀·C_P^v term of 𝔞_o', ''),
    ('G6_K_same_in_ai', '𝔎 read back from 𝔞_i equals 𝔞_o\'s', ''),
]


def fr(x):
    return '%.3g' % x


def ratio_cell(d):
    if not isinstance(d, dict) or 'min' not in d:
        return None
    lo, hi = d['min'] - 1, d['max'] - 1
    if max(abs(lo), abs(hi)) < 1e-13:
        s = 'to %.0e' % max(abs(lo), abs(hi), 1e-16)
    else:
        s = '%+.3e … %+.3e' % (lo, hi)
    return s, d.get('n'), d.get('outside')


def main(seed, dom):
    V = json.load(open(os.path.join(O, 'val_s%d_%s.json' % (seed, dom))))
    print('Dump: `%s`, %d nodes, μ = %s, x = %s.\n' % (V['dump'], V['n_nodes'], V['mu'], V['x']))
    print('| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |')
    print('|---|---|---|---|---|')
    for k, lab, att in ROWS:
        if k not in V:
            continue
        c = ratio_cell(V[k])
        if c is None:
            continue
        s, n, out = c
        print('| %s | %s | %s | %s | %s |' % (lab, n, s, '—' if out is None else out, att or 'none (rounding)'))
    print()
    print('- υ at the nodes (least over UGR): median %.4g, range %.4g … %.4g.' % (V['F8_upsilon']['med'], V['F8_upsilon']['min'], V['F8_upsilon']['max']))
    print('- 𝔟_Π ≤ 𝔟_o at the fraction %.4g (n = 1) and %.4g (n = 7) of the nodes.' % (V['F7_bPi_le_bo_frac_n1'], V['F7_bPi_le_bo_frac_n7']))
    print('- 𝔵^ψ = %.6g, 𝔵^ψ_q = %.6g, 𝔰₁ in the comparison = HMAX = %.6g.' % (V['F9_x_psi'], V['F9_x_psi_q'], V['s1_stub']))
    lw = V['F9_logW_nodes']
    print('- max over the nodes of ln(μ⁻²e^(φ/2)E): text %.15g, evaluator %.15g, difference %.3g; log10 W at the nodes %.15g.' % (lw['mine'], lw['evaluator'], lw['diff'], lw['log10W']))
    lf = V['F9_lead_frac']; t = V['F9_terms_at_W']
    print('- lead fractions at the nodes: C_P⁰ %.3f, C₁ %.3f, 𝔨_rec %.3f; at the node of W the lead is %s (C_P⁰ %.4g, C₁ %.4g, 𝔨_rec %.4g).' % (lf[0], lf[1], lf[2], V['F9_lead_at_W'], t['CP0'], t['C1'], t['krec']))
    for k in ('G6_f2o_text_over_ev', 'G6_f2i_text_over_ev'):
        d = V[k]
        print('- %s: %.4g … %.4g (median %.4g); text ≤ 𝔣₂ everywhere: %s.' % (k, d['min'], d['max'], d['med'], V[k.replace('text_over_ev', 'le_f2').replace('G6_f2o', 'G6_f2o').replace('G6_f2i', 'G6_f2i')]))
    print('- validate CPU %.2f s.' % V['cpu_s'])
    print()
    # bnbw
    print('| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for f in sorted(glob.glob(os.path.join(O, 'bnbw_s%d_%s_*_argmin.json' % (seed, dom)))):
        B = json.load(open(f))
        b = os.path.basename(f)
        if '_L0_' in b or ('_L4_' in b):
            continue
        lv = B['levels']
        tol = b.split('_tol')[1].split('_L')[0]; ml = b.split('_L')[1].split('_')[0]
        ln = B['lower_node']
        print('| %s | %s | %s, %s | [%.6f, %.6f] | %.3g | %d (%d) | %s | %s (%.5f, %.5f) | %.2f / %s | %s |' % (
            b, B['mode'], tol, ml, B['log10L'], B['log10U'], B['slack'], B['cells'], lv[0]['cells'], B['stop'], ln[0], ln[1], ln[2],
            B['cpu_s'], ('%.2f' % B['cpu_total_s']) if B.get('cpu_total_s') else '—', ('%.0f' % B['maxrss_MB']) if B.get('maxrss_MB') else '—'))
        last = B
    print()
    if 'ev_nodes' in last:
        print('- evaluator nodes: log10 max over all nodes %.6f, over the nodes inside D^κ %.6f; cells in the clamped band: %d; υ in use: %d.' % (
            last['ev_nodes']['log10_all'], last['ev_nodes']['log10_in_Dkappa'], last['cells_in_clamped_band'], last['n_upsilon']))
    print()
    s = os.path.join(O, 'selftest_s%d_%s.json' % (seed, dom))
    if os.path.exists(s):
        T = json.load(open(s))
        t7 = T.get('T7')
        if t7:
            print('T7 at this case (U in units of the reference run\'s L*):')
            print()
            print('| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |')
            print('|---|---|---|---|---|')
            Ls = t7['ref']['L']
            print('| ref (tol 1e-4) | %d | %.6f | — | — |' % (t7['ref']['cells'], t7['ref']['U'] / Ls))
            for k in ('levels0', 'levels2', 'cells900', 'cpu0', 'tol1e2'):
                x = t7[k]
                print('| %s (%s) | %d | %.6f | %s | %s |' % (k, x['stop'], x['cells'], x['U'] / Ls, x['U_ge_Lstar'], x['U_ge_Uref']))
            c = t7['control_phi_lowest_corner']
            print('| control: φ at the lowest corner | — | %.6f | caught: %s | — |' % (c['U'] / Ls, c['caught']))
            print()
        t6 = T.get('T6', {})
        dev = ['%s %.2g' % (k.split(' ')[0], x['deviation_l10']) for k, x in t6.items() if isinstance(x, dict) and 'caught' in x]
        caught = sum(1 for x in t6.values() if isinstance(x, dict) and x.get('caught'))
        print('Selftest T1–T5: %s; T6 %d of %d mutants caught (log10 deviations %s).' % (
            'all true' if all((all(v.values()) if isinstance(v, dict) else v) for v in T['T1_T2'].values()) else 'NOT all true', caught,
            sum(1 for x in t6.values() if isinstance(x, dict) and 'caught' in x), ', '.join(dev)))
    w = os.path.join(O, 'wpfrun_s%d_%s.json' % (seed, dom))
    if os.path.exists(w):
        W = json.load(open(w))
        print()
        print('wpfrun (proved letter-free parts, FLOAT letters): cover %d cells, 𝔰₁ %.6g, query levels %d, final cells %d, CPU %.0f s, wall %.0f s.' % (
            W['cover_cells'], W['s1'], len(W['query_levels']), W['query_levels'][-1]['cells'], W['cpu_s'], W['wall_s']))
        print()
        print('| entry | log10 W |')
        print('|---|---|')
        for k, v in W['log10W'].items():
            print('| %s | %.6f |' % (k, v))
        print()
        print('- at W: ' + ', '.join('%s %.4g' % kv for kv in W['at_W'].items()) + '; box ' + str([[round(a, 5) for a in r] for r in W['at_W_box']]))
        print('- lead fractions over the query cells: ' + ', '.join('%s %.3f' % kv for kv in W['lead_frac'].items()))
        for k, d in W['cell_over_evaluator_nodes'].items():
            print('- cell / evaluator node max, %s: %d cells, %.4g … %.4g (median %.4g), below 1: %d' % (k, d['cells'], d['min'], d['max'], d['med'], d['below_1']))
        if W.get('VmHWM_MB'):
            print('- peak RSS (VmHWM) %.0f MB.' % W['VmHWM_MB'])
    for nm in ('wpfrun', 'wpfnodes'):
        w = os.path.join(O, '%s_s%d_%s.json' % (nm, seed, dom))
        if os.path.exists(w) and 'nodes' in json.load(open(w)):
            Nd = json.load(open(w))['nodes']
            print()
            print('Node stage (`%s`): %d evaluator nodes sampled of %d provably inside D^κ; CPU %.0f s.' % (nm, Nd['nodes'], Nd['nodes_inside'], Nd['cpu_s']))
            print()
            print('| proved-parts quantity / evaluator array | nodes | log10 ratio min | median | max | share above 1 |')
            print('|---|---|---|---|---|---|')
            for k, d in Nd.items():
                if isinstance(d, dict) and 'l10_med' in d:
                    print('| %s | %d | %+.4f | %+.4f | %+.4f | %.3f |' % (k, d['n'], d['l10_min'], d['l10_med'], d['l10_max'], d['above_1']))
            for k, d in Nd.items():
                if k.startswith('evaluator_CP0'):
                    print()
                    print('- %s: log10 %.2e … %.2e.' % (k, d['l10_min'], d['l10_max']))
    # costs: every RUSAGE line of this case
    print()
    print('| step | CPU s | wall s | peak RSS MB |')
    print('|---|---|---|---|')
    import re
    U = {'A': '-2.0', 'S': '-1.1'}[dom]
    files = [os.path.join(HERE, 'ev', 'jw_s%d_%s.log' % (seed, U))] + sorted(glob.glob(os.path.join(O, '*_s%d_%s*.out' % (seed, dom)))) + sorted(glob.glob(os.path.join(O, '*_s%d_%s_*.log' % (seed, dom))))
    for f in files:
        if not os.path.exists(f):
            continue
        for ln in open(f, errors='replace'):
            m = re.search(r'RUSAGE (?:(\S+) )?cpu ([\d.]+) s wall ([\d.]+) s maxrss (\d+) MB', ln)
            if m:
                print('| %s (%s) | %s | %s | %s |' % (os.path.basename(m.group(1) or '—'), os.path.basename(f), m.group(2), m.group(3), m.group(4)))


if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
