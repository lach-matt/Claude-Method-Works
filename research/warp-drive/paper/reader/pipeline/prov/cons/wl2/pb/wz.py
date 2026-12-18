"""WP-Z: log R for the weights z, zb of def:tl5-hf-current.  The author's ruling of 2026-12-12 makes z, zb functions of
(u, v) only; they are built on the seed radius R_s(u, v) of lem:tl5-seed, enclosed over the cell as a TMK by seedr.seed_tmk
(prodbg's, copied verbatim) from the cell's own u and v.  WPZ_WEIGHTS=approx restores PORT-B's weights on the approximant's
R (x-dependent), kept only for the identity check against the unfixed code."""
import os
import seedr as SR

WEIGHTS = os.environ.get('WPZ_WEIGHTS', 'seed')


def logR(Rr, Ut, Vt):
    """log of the radius the weights use: R_s(u, v) over the cell (WP-Z), or the approximant's Rr (WEIGHTS = 'approx')"""
    if WEIGHTS == 'seed':
        return SR.seed_tmk(Ut, Vt)[0].log()
    if WEIGHTS == 'approx':
        return Rr.log()
    raise ValueError('WPZ_WEIGHTS must be seed or approx')
