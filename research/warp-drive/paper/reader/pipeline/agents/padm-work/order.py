order = ["34a","34b","34c","34d","34e","35e","35a","35b","35c","35d","36a","36b","36c","36d","36e","41a","41b","42a",
         "46a","46b","46c","46d","46e","46f","46g","46h","46i","46j","46k","46l",
         "71o","71a","71b","71p","71q","71d","71e","71f","71g","71h","71i","71r","71s","71c","70a","63a",
         "00a","01a","03k","03a","90c","90a","90b",
         "33c","33d","33e","33a","33b"]
def n(k): return order.index(k) + 1
def ns(*ks):
    xs = sorted(n(k) for k in ks)
    parts = []; i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[j + 1] == xs[j] + 1: j += 1
        parts.append(str(xs[i]) if i == j else ("%d, %d" % (xs[i], xs[j]) if j == i + 1 else "%d–%d" % (xs[i], xs[j])))
        i = j + 1
    return ", ".join(parts[:-1]) + (" and " if len(parts) > 1 else "") + parts[-1]
