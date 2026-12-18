"""wrap.py: reflow a paragraph (stdin) to lines <= 121 characters, no line starting with a list/heading/table marker."""
import sys
BAD = ('+ ', '- ', '* ', '> ', '#', '=', '|')
def wrap(text, width=121):
    words = text.split(); lines = []; cur = ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w) if cur else w
    lines.append(cur)
    # repair a line that starts with a marker: pull one word back from the previous line
    for i in range(1, len(lines)):
        while lines[i].startswith(BAD):
            prev = lines[i - 1].rsplit(' ', 1)
            lines[i - 1] = prev[0]; lines[i] = prev[1] + ' ' + lines[i]
    assert all(len(l) <= width for l in lines), [l for l in lines if len(l) > width]
    return '\n'.join(lines)
if __name__ == '__main__':
    print(wrap(sys.stdin.read()))
