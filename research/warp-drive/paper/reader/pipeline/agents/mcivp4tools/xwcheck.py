import re, sys, os
base = sys.argv[1]
DEF = re.compile(r"\{#(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):([a-z0-9][a-z0-9\-]*)\}")
for stem in sys.argv[2:]:
    text = open(os.path.join(base, 'chapters', stem + '.md'), encoding='utf-8').read()
    labels = [m.group(1) + ':' + m.group(2) for m in DEF.finditer(text)]
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(base, 'crosswalk', stem + '.tsv'), encoding='utf-8')]
    hdr, rows = rows[0], rows[1:]
    bad = [i for i, r in enumerate(rows, 2) if len(r) != 4]
    xl = [r[0] for r in rows]
    long_ = [(i, len(l)) for i, l in enumerate(text.split('\n'), 1) if len(l) > 121]
    upper = [k for k in labels if k != k.lower()]
    print(stem, 'labels', len(labels), 'rows', len(xl), 'equal-in-order', labels == xl, 'bad-field-rows', bad,
          'dups', len(set(labels)) != len(labels), 'long lines', long_, 'upper', upper)
    if labels != xl:
        import difflib
        for d in difflib.unified_diff(labels, xl, lineterm='', n=1):
            print('  ', d)
