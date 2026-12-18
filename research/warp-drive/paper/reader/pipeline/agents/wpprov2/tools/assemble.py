"""WP-PROV2: put the report together from the drafts in S/wpprov2 (draft_*.md) and refuse if a placeholder is left.
usage: assemble.py OUT.md"""
import sys, os, re
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2'
ORDER = ['draft_head.md', 'draft_item2.md', 'draft_item3.md', 'draft_item4.md', 'draft_item5.md', 'draft_item6.md',
         'draft_item7.md', 'draft_item8.md', 'draft_item9.md', 'draft_plan.md', 'draft_files.md', 'draft_left.md']


def main(out):
    parts = []
    for f in ORDER:
        parts.append(open(os.path.join(W, f)).read().strip('\n'))
    s = '\n\n'.join(parts) + '\n'
    left = sorted(set(re.findall(r'[A-Z0-9][A-Z0-9-]*-PLACEHOLDER|[A-Z0-9]+-ROWS|[A-Z0-9]+-SUMMARY', s)))
    if left:
        print('REFUSED: placeholders left: %s' % ', '.join(left)); return 1
    open(out, 'w').write(s)
    print('wrote %s: %d lines' % (out, s.count('\n')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
