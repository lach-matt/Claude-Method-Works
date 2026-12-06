"""RIG-S1: the headline of each levelS/levelG run (rule optimum at c_r = 1): min(f, rho), f, rho, the binding pieces"""
import sys, json, glob
for fn in sys.argv[1:]:
    J = json.load(open(fn))
    for us, row in J.items():
        r = row.get('rule', {}).get('1|-')
        if r is None:
            continue
        extra = {k: row[k] for k in ('rig_z', 'rig_n', 'rig_thr') if k in row}
        lam = row.get('rig_lam', {}).get('4')
        adm = row.get('rig_adm')
        print('%-48s u* %s: target %.4f  f %.4f  rho %.4f | th %g t1 %g t2 %g sb %g mu %g split %g gap %.3f s1 %.3e x %s' % (
            fn.split('/')[-1], us, r[0], r[1], r[2], r[5], r[6], r[7], r[9], r[10], r[11], r[12], r[13], r[21] if len(r) > 21 else '-'))
        if extra: print('     ', extra)
        agg = r[-1].get('agg') if isinstance(r[-1], dict) else None
        if agg: print('      agg (log10): W %.4f  S_tot %.4f  S_F %.4f  S_M %s  C_f %.4f  close %.4f  eps_* %.4f  k3 %.4g  s1 %.4g  x %s' % (agg['lsupW'], agg['lStot'], agg['lSF'], ('%.4f' % agg['lSM']) if agg['lSM'] is not None else '-', agg['conv'], agg['lclose'], agg['leps_s'], r[-1].get('k3', float('nan')), r[13], r[21] if len(r) > 21 else '-'))
        gr = row.get('rig_gres')
        if gr:
            for mu, d in gr.items(): print('      residual (mu %s): C_f %.3f (program %.3f), rho_t = rho/10 - %.3f decades -> rho_t %.4f; 2G_j/program med %s max %s' % (mu, d['conv'], d['conv_prog'], d['rho_t_factor'], r[2] - 1 - d['rho_t_factor'], [round(z, 2) for z in d['G_over_prog_med']], [round(z, 2) for z in d['G_over_prog_max']]))
        if lam: print('      Lam exact/model sup ratio (k=1..4):', [round(a / b, 3) for a, b in zip(lam['Lk_exact_max'][1:], lam['Lk_model_max'][1:])], ' LR:', [round(a / b, 3) for a, b in zip(lam['LR_exact_max'], lam['LR_model_max'])])
        if adm:
            for mu, d in adm.items():
                k = '%g|%g' % (r[6], r[7])
                print('      adm (mu %s) at the optimum pair %s: %s; max over pairs nodes %.5f%s' % (mu, k, d.get(k), max(v['nodes'] for v in d.values()),
                      (' tilt %.5f' % max(v.get('tilt', 0) for v in d.values())) if any('tilt' in v for v in d.values()) else ''))
