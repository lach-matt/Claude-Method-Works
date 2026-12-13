"""Merge the drafted section into a scratch tree's chapter 87: the pointer line after the last line, a blank line, the section."""
import sys
tree, sec = sys.argv[1], sys.argv[2]
ptr = "[[sec:tl5-hflambda]] sharpens 𝔨_dir, the products and the range of υ ([[thm:tl5-hflambda4]], [[thm:tl5-hflambda]])."
p = tree + '/research/warp-drive/paper/reader/chapters/87-ten-l5.md'
s = open(p, encoding='utf-8').read()
assert s.endswith('established in this paper for no background at 10 l5.\n'), repr(s[-80:])
body = open(sec, encoding='utf-8').read().rstrip('\n')
open(p, 'w', encoding='utf-8').write(s + ptr + '\n\n' + body + '\n')
print(len(ptr), len((s + ptr + '\n\n' + body + '\n').split('\n')) - 1)
