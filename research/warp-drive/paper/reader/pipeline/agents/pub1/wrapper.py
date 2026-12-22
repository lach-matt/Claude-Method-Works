import sys, re
def wrap(text, width=121):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        cand = (cur + ' ' + w) if cur else w
        if len(cand) <= width: cur = cand
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    # avoid wrapped lines starting with markers
    for i in range(1, len(lines)):
        if re.match(r'(\+ |- |\* |> |#|=|\|)', lines[i]): raise SystemExit('bad start: ' + lines[i][:30])
    return lines
