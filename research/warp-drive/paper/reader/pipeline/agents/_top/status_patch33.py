import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
W=lambda s,**k: '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False,**k))
def para(t,start,pairs):
    i=t.index(start); j=t.index('\n\n',i)
    s=' '.join(t[i:j].split())
    for a,b in pairs:
        assert s.count(a)==1, a
        s=s.replace(a,b)
    return t[:i]+W(s)+t[j:]
def bullet(t,start,pairs):
    i=t.index(start); j=t.find('\n- ',i+1); k=t.find('\n\n',i)
    j=min(x for x in (j,k) if x!=-1)
    s=' '.join(t[i+2:j].split())
    for a,b in pairs:
        assert s.count(a)==1, a
        s=s.replace(a,b)
    return t[:i]+W(s,initial_indent='- ',subsequent_indent='  ')+t[j:]
t=para(t,"**Resumed (author's request, 2026-12-11).**",[
 ('(the end of column 15, 420 cells, RESUME confirmed in its log)','(the end of its fourteenth column, 420 cells, RESUME confirmed in its log)'),
 ('Columns of the reference done between the checkpoint and the stop are recomputed, about 2 hours.',
  'The part of its fifteenth column done between the checkpoint and the stop is recomputed, about 2 hours.')])
old='**Running (2026-12-11, 10:20 UTC).**'
assert t.count(old)==1; t=t.replace(old,'**Running (2026-12-11, 11:50 UTC).**')
t=bullet(t,'- The reference rerun s1C_r',[
 ('16 of 30 columns done (the sixteenth at 10:12 UTC, with its checkpoint), about 4.7 h per column.',
  '15 of 30 columns done (the fifteenth at 09:34 UTC, with its checkpoint; the figure of 16 given here at 10:20 UTC was one too many), 3.7 to 6.5 h per column over the last four, with the load.')])
t=bullet(t,'- Production of (1, D_A).',[
 ('and segment 1 (columns 16 to 23) has run since 03:17 UTC.',
  'and so is segment 1 (columns 16 to 23; a87b093: the hand-off, its checks, and the element file, 0.52 GB, in 95 MB parts). All three of its checks pass, the cell criterion among them: its worst cell is at 2.6 × 10⁻⁷⁰ against 10⁻⁵⁷, the gain per outer step between 3.1 and 12.9 decades (median 9.4), so the counts (9, 50) cured column 15\'s shortfall. Segment 2 has run since 11:09 UTC.'),
 ('Segment 1 had 223 of its 240 cells at 10:12 UTC.','')])
open(p,'w').write(t)
