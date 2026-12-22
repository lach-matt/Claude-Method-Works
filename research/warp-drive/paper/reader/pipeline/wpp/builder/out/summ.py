import json, sys
for f in sys.argv[1:]:
    d=json.load(open(f)); print('=====',d['case'], d['dump'], 'errors',d['dump_errors'], 'KD_is_KDn',d['KD_is_KDn'],'ao_check',d['ao_check'])
    print('scalars',d['scalars'])
    s=d['summary_E']; print('E: n',s['quantities'],'all_agree',s['all_agree'],'notagree',s['not_agreeing'],'worst',s['worst'],'contained',s['contained_all'],'maxwidth',s['max_width'],'sup_all_in',s['sup_all_in'])
    for k,v in d['mode_T'].items():
        print('  %-8s rel[%+.3e %+.3e %+.3e] sup_dec %+.5f'%(k,v['rel_min'],v['rel_med'],v['rel_max'],v['sup_dec']))
    print('R22',d['R22_rec'])
    for k,v in d.get('mode_R',{}).items():
        print('  %-8s rel[%+.3e %+.3e %+.3e] sup_dec %+.5f'%(k,v['rel_min'],v['rel_med'],v['rel_max'],v['sup_dec']))
    print('fx_bound_dec',d['fx_bound_dec'],'P3',d['P3_sup'],'cpu',d['cpu'])
