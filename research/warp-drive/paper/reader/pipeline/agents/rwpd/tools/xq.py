"""R-WP-D: a trivial extra for addq tests: the cell's t-width (not an enclosure of anything)"""
import numpy as np
def tw(bg, boxes, elems, jets):
    return {'tw': boxes[:, 0, 1] - boxes[:, 0, 0]}
