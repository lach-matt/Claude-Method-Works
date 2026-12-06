import sys
f = sys.argv[1]; s = open(f).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
rep('''PF_SLABM = int(os.environ.get('PF_SLABM', '4'))
''', '''PF_SLABM = int(os.environ.get('PF_SLABM', '4'))
PF_CELLF = float(os.environ.get('PF_CELLF', '1'))    # PREFLIGHT (item 7): a per-cell over-estimate of every face integral and of W
''')
rep('''                        lStot = logadd(lSF, lSM) if lSM is not None else lSF
                        lsupW = LSUP[xl] + math.log(qm_)
                        Rrho = tidx(Rrho0, tb_); R0 = t0b_ * R00
''', '''                        if PF_CELLF != 1.0:                                              # PREFLIGHT (item 7)
                            lSF += math.log(PF_CELLF); lSM = (lSM + math.log(PF_CELLF)) if lSM is not None else None
                            rMr *= PF_CELLF; rM0 *= PF_CELLF; eMc *= PF_CELLF
                        lStot = logadd(lSF, lSM) if lSM is not None else lSF
                        lsupW = LSUP[xl] + math.log(qm_)
                        Rrho = tidx(Rrho0, tb_); R0 = t0b_ * R00
                        if PF_CELLF != 1.0:
                            Rrho *= PF_CELLF; R0 *= PF_CELLF; lsupW += math.log(PF_CELLF)
''')
open(f, 'w').write(s); print('ok')
