"""Round 7, principle 2: Ohm's law, V = I R, with some rows measured rather than exact.

The binding's rule for uncertain rows: they never support a true, and they cannot change a false. Here
the lawful states of V = I R are rows; a random third of them are declared uncertain, and every cell of
the box is asked with and without the uncertain rows. A true must already follow from the exact rows
alone, and a false must not depend on the uncertain rows."""
import itertools, json, collections, random
from common7 import B, SRC
I = list(range(0, 4)); Rv = list(range(1, 4)); V = list(range(0, 10))
order = {"I": I, "R": Rv, "V": V}
box = list(itertools.product(I, Rv, V))
lawful = [c for c in box if c[2] == c[0] * c[1]]
def spec(exact, uncertain):
    return {"schema": B.SCHEMA, "name": "ohm", "predicate": B.PREDICATE, "coordinates": list(order),
            "value_order": order, "population": {"cells": [list(c) for c in box], "source": "p"},
            "rows": [{"cell": list(c), "source": "e"} for c in exact]
                    + [{"cell": list(c), "source": "u"} for c in uncertain],
            "roster": "33.1", "options": {"statistics_order": 2},
            "sources": {"p": dict(SRC), "e": dict(SRC), "u": dict(SRC, coding="uncertain")}}
rng = random.Random(1827)
out = {"box": len(box), "lawful": len(lawful)}
broken = collections.Counter(); seen = collections.Counter()
for trial in range(3):
    unc = rng.sample(lawful, len(lawful) // 3)
    exact = [c for c in lawful if c not in unc]
    for c in box:
        with_u = B.evaluate(spec(exact, unc), list(c))
        alone = B.evaluate(spec(exact, []), list(c))
        seen[(with_u["decision"], with_u["binary"])] += 1
        if with_u["binary"] is True and alone["binary"] is not True:
            broken["true supported by an uncertain row"] += 1
        if (alone["binary"] is False) != (with_u["binary"] is False):
            broken["false changed by uncertain rows"] += 1
        if with_u["binary"] is True and c[2] != c[0] * c[1]:
            broken["true on a violator"] += 1
out["decisions"] = {str(k): v for k, v in seen.items()}
out["broken"] = dict(broken)
print(json.dumps(out, indent=1, default=str))
