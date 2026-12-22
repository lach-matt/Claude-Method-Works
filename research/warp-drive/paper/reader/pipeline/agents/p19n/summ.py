import sys, json
for f in sys.argv[1:]:
    print('==', f)
    J = json.load(open(f))
    for k, d in J.items():
        if 'max' in d and 'mn' in d: print('%-30s max %+.3f med %+.3f mn %+.3f mx %+.3f' % (k, d['max'], d['med'], d['mn'], d['mx']))
        else: print(k, json.dumps(d)[:220])
