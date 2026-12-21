"""Round 6, principle 1: Moore's closure axioms. A closure operator is extensive, monotone and idempotent.

The binding's true rests on extensivity and its false on monotonicity, for all five languages. This
asks each property of each operator on random nested sets, in two boxes. Idempotence is measured, not
required: the binding never relies on it."""
import itertools, json, random, collections
from common6 import B, spec
rng = random.Random(601)
out = {}
for name, order, trials in (("3_coords_4_values", {c: [0, 1, 2, 3] for c in "abc"}, 150),
                            ("4_coords_3_values", {c: [0, 1, 2] for c in "abcd"}, 100)):
    box = list(itertools.product(*order.values()))
    parsed = B.validate_binding(spec(tuple(order), order, box, [box[0]]))
    broken = collections.defaultdict(list)
    idem = collections.Counter()
    for trial in range(trials):
        X = rng.sample(box, rng.randint(1, len(box) // 3))
        rest = [c for c in box if c not in X]
        Y = X + rng.sample(rest, rng.randint(1, min(8, len(rest))))
        cX, cY = B.closures(parsed, X), B.closures(parsed, Y)
        for lang in B.LANGUAGES:
            if not set(X) <= cX[lang]:
                broken[f"{lang}: not extensive"].append(sorted(X))
            if not cX[lang] <= cY[lang]:
                broken[f"{lang}: not monotone"].append([sorted(X), sorted(set(Y) - set(X))])
            if trial % 3 == 0:
                idem[f"{lang} idempotent={B.closures(parsed, sorted(cX[lang]))[lang] == cX[lang]}"] += 1
    out[name] = {"trials": trials, "broken": {k: len(v) for k, v in broken.items()},
                 "examples": {k: v[:1] for k, v in broken.items()}, "idempotence_sample": dict(sorted(idem.items()))}
print(json.dumps(out, indent=1, default=str))
