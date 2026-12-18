import re, sys, os
os.chdir('/home/user/Claude-Method-Works/research/warp-drive/paper/reader')
for stem in sys.argv[1:]:
    ch = open(f'chapters/{stem}.md', encoding='utf-8').read()
    labels = re.findall(r'\{#([a-z0-9:_\-\.]+)\}', ch)
    rows = open(f'crosswalk/{stem}.tsv', encoding='utf-8').read().split('\n')
    assert rows[-1] == '', 'no trailing newline'
    rows = rows[:-1]
    hdr, body = rows[0], rows[1:]
    bad = [i+2 for i, r in enumerate(body) if len(r.split('\t')) != 4]
    cl = [r.split('\t')[0] for r in body]
    print(stem, 'labels', len(labels), 'rows', len(body), 'badfields', bad[:10], 'header', hdr.split('\t'),
          'same order' if cl == labels else 'DIFFER')
    if cl != labels:
        import difflib
        for l in difflib.unified_diff(labels, cl, lineterm='', n=1):
            print('   ', l)
