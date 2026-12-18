import sys
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
ch=sys.argv[1]; sec=open(sys.argv[2]).read().rstrip('\n').split('\n')
L=open(ch).read().split('\n')
assert L[-1]=='' and len(L)==11714
assert L[11712].endswith('hypotheses of [[thm:tl5-hflambda4]] and [[thm:tl5-hflambda]] are established in this paper for no background at 10 l5.')
ptr='[[sec:tl5-hfaleph]] sharpens the products and the couplings of one level ([[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]).'
out=L[:11713]+[ptr,'']+sec+['']
open(ch,'w').write('\n'.join(out))
print('pointer len', len(ptr), 'section lines', len(sec), 'total', len(out)-1)
