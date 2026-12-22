import re
BAD = re.compile(r'^([-+*>#]|\d+[.)])$')
def wrap(par, width=120, first='', rest=''):
    words = par.split()
    lines, cur = [], first
    started = False
    for w in words:
        cand = (cur + (' ' if started else '') + w)
        if len(cand) <= width or not started:
            cur = cand; started = True
        else:
            lines.append(cur); cur = rest + w
    lines.append(cur)
    # guard: no continuation line may begin with a list/heading marker
    for i in range(1, len(lines)):
        tok = lines[i][len(rest):].split(' ', 1)[0]
        if BAD.match(tok):
            prev = lines[i-1].rsplit(' ', 1)
            lines[i-1] = prev[0]; lines[i] = rest + prev[1] + ' ' + lines[i][len(rest):]
            if len(lines[i]) > width:
                raise SystemExit('guard overflow: ' + lines[i][:60])
    return lines
def check(lines, width=120):
    bad = [l for l in lines if len(l) > width]
    if bad: raise SystemExit('too long: %r' % bad)

OPS = {"=", ":=", "<", ">", "≤", "≥", "×", "+", "−", "∪", "∩", "⊂", "∈", "→", "↦", "·", "/", "|", "–"}
def _depth_delta(w):
    d = 0
    for ch in w:
        if ch in '([{': d += 1
        elif ch in ')]}': d -= 1
    return d
def wrap(par, width=120, first='', rest='', minfill=70):
    words = par.split()
    # depth after each word
    depth, dep = [], 0
    for w in words:
        dep += _depth_delta(w); depth.append(dep)
    def good(i):  # break between words[i-1] and words[i]
        if depth[i-1] != 0: return False
        p, n = words[i-1], words[i]
        if p in OPS or n in OPS: return False
        if BAD.match(n): return False
        c = n[0]
        return c.isalpha() or n.startswith('[[') or c in '(*'
    lines = []
    start, prefix = 0, first
    while start < len(words):
        # greedy end
        end = start + 1
        cur = prefix + words[start]
        while end < len(words) and len(cur) + 1 + len(words[end]) <= width:
            cur += ' ' + words[end]; end += 1
        if end < len(words):
            # look back for a good break
            j = end
            while j > start + 1 and not good(j):
                j -= 1
            if j > start + 1 and len(prefix + ' '.join(words[start:j])) >= minfill:
                end = j
            else:
                # fallback: latest non-hazard break
                j = end
                while j > start + 1 and BAD.match(words[j]): j -= 1
                end = j
        lines.append(prefix + ' '.join(words[start:end]))
        start, prefix = end, rest
    return lines
