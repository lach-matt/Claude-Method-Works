"""Apply a patch list to a chapters directory in place, as the merge does, and check the house rules on new lines.

Usage: python3 apply_patches.py CHAPTERS_DIR PATCHES.json [--rules-only TEXTFILE]
Each patch is applied in list order; its "old" must occur exactly once in the file at its turn, else it is reported
as CONFLICT and not applied. After applying, every line of a patched file that did not occur in the file before is
checked: at most 120 characters, and (if it is not the first line of a paragraph) it may not begin with "|", "=", "-",
"+", "*", ">" or a number and a full stop. Exit status: number of conflicts plus rule hits (0 means clean).
"""
import json, os, re, sys

BAD_START = re.compile(r'^(\||=|-|\+|\*|>|[0-9]+\.)')
CODE_HINT = re.compile(r'\.py\b|\.json\b|\.tsv\b|```|\bpython3?\b|\bdef \w+\(')


def rule_hits(before_lines, after_lines):
    """New lines (not present before) breaking a house rule; a paragraph's first line may start with '*' etc."""
    seen = set(before_lines)
    hits = []
    for i, l in enumerate(after_lines):
        if l in seen:
            continue
        if len(l) > 120:
            hits.append((i + 1, 'LONG %d' % len(l), l))
        prev = after_lines[i - 1] if i > 0 else ''
        wrapped = prev.strip() != '' and not prev.startswith('    ')
        if wrapped and BAD_START.match(l):
            hits.append((i + 1, 'START', l))
        if CODE_HINT.search(l):
            hits.append((i + 1, 'CODE', l))
    return hits


def main():
    a = sys.argv[1:]
    if a and a[0] == '--rules-only':
        # check a plain text (one paragraph per blank-line block) as if every line were new
        lines = open(a[1], encoding='utf-8').read().split('\n')
        hits = rule_hits([], lines)
        for h in hits:
            print('RULE\t%d\t%s\t%s' % (h[0], h[1], h[2][:80]))
        print('# rule hits: %d' % len(hits))
        sys.exit(len(hits))
    d, pj = a[0], a[1]
    patches = json.load(open(pj, encoding='utf-8'))
    before = {}
    nconf = 0
    for p in patches:
        f = os.path.join(d, os.path.basename(p['file']))
        t = open(f, encoding='utf-8').read()
        before.setdefault(f, t.split('\n'))
        n = t.count(p['old'])
        if n != 1:
            nconf += 1
            print('CONFLICT\t%s\t%s\tocc=%d' % (p['id'], os.path.basename(f), n))
            continue
        open(f, 'w', encoding='utf-8').write(t.replace(p['old'], p['new']))
        print('APPLIED\t%s\t%s' % (p['id'], os.path.basename(f)))
    nhits = 0
    for f, bl in before.items():
        al = open(f, encoding='utf-8').read().split('\n')
        for h in rule_hits(bl, al):
            nhits += 1
            print('RULE\t%s:%d\t%s\t%s' % (os.path.basename(f), h[0], h[1], h[2][:80]))
    print('# %d patches, %d conflicts, %d rule hits' % (len(patches), nconf, nhits))
    sys.exit(nconf + nhits)


if __name__ == '__main__':
    main()
