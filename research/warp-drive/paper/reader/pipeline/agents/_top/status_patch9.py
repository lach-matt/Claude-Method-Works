import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a))
    t=t.replace(a,b)
def bullet(s):
    l=textwrap.wrap(s,width=118,break_long_words=False,break_on_hyphens=False)
    return '- '+l[0]+'\n'+''.join('  '+x+'\n' for x in l[1:])
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
rep('## Work in progress (2026-12-06, 06:10 UTC)','## Work in progress (2026-12-06, 07:40 UTC)')
i=t.index('- PORT-B (work package B), since 06:05 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('R-PORT-B, since 07:35 UTC: the independent reader of PORT-B (below), re-running its selftests and checking '
 'each enclosure against the line it cites.')+t[j:]
rep('- The reference rerun s1C_r (layout B, M = 184): 11 of 30 columns done, about 5 h per column.',
    '- The reference rerun s1C_r (layout B, M = 184): 11 of 30 columns done, the 12th running, about 4.5 h per column.')
done=('**Done since 13:35.** PORT-B (notes/reports/PORT-B.md): the letter-free ports from index Π to ℵ, enclosed per cell '
 'in Ball arithmetic, each with a selftest and a negative control, and with no cell bound below the evaluator\'s float at '
 'its nodes. 𝔨_dir^Λ is 0.86 to 0.98 of 𝔨_dir; in C₁ it moves W by at most 0.1 %. The counts by kind and 𝔎^ℵ are '
 'enclosed, containing the evaluator\'s round 27 block to 1.4 × 10⁻¹⁵. The evaluator\'s minimum of ways is the text\'s '
 'minimum of three; the third way wins on every cover cell and lowers C_P⁰ by 13 to 24 %, but the recovery entry sets '
 'the first-order entry everywhere, so W barely moves. ϰ₀ is enclosed per cell through a bound by |T| and |D̂T| that the '
 'text does not state. The transport pairs are enclosed per 𝔲; seed 1\'s order-2 table is built. Two places where the '
 'evaluator departs from the text (way 3\'s second derivative term, and a triangle bound in the transport pairs) were '
 'followed by the text. ')
rep('**Done since 13:35.** ',done)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
