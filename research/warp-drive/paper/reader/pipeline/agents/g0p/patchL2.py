"""G0p, after patchL.py (and the G0P_CSS line added by hand): switches that isolate the two new face-weight searches, defaults unchanged.
G0P_REOM=0: no per-mu search with the new C_1^(U,l)(Gamma) as objective (G0o's two weight choices only).
G0P_CSNEW=0: C_S^l with the old weights only (no search with the new face function). Also records the share of faces where the new C_S search wins."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0p/levelL_tail.py').read()
def rep(old, new):
    global src
    assert src.count(old) == 1, old[:80]
    src = src.replace(old, new)
rep("""        if LON and REOPT:
            for mu_ in MUS:""", """        if LON and REOPT and os.environ.get('G0P_REOM', '1') == '1':
            for mu_ in MUS:""")
rep("""                m_ = CA_.max(axis=2) <= CB_.max(axis=2)
                CSl = np.where(m_[:, :, None], CA_, CB_).ravel() * FR[2]""", """                m_ = (CA_.max(axis=2) <= CB_.max(axis=2)) | (os.environ.get('G0P_CSNEW', '1') == '0')
                CSl = np.where(m_[:, :, None], CA_, CB_).ravel() * FR[2]""")
rep("""u0_med=float(np.median(U0W)), u0_min=float(U0W.min()), u0_max=float(U0W.max()))""",
    """u0_med=float(np.median(U0W)), u0_min=float(U0W.min()), u0_max=float(U0W.max()), new_frac=float((~m_).mean()))""")
open(B + 'g0p/levelL_tail.py', 'w').write(src)
print('patched')
