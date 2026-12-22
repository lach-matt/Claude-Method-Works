"""Transcribe the generated right-hand side into the display of P-APPC2 (eq:appc-rhs), and check the transcription by
evaluating both in the arithmetic of the rule on random inputs (bit for bit)."""
import re, sys, random
from fractions import Fraction as Fr
sys.path.insert(0, '.')
from rulefns import B, ONE, fl, mul

SRC = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/rhs_gen.h'
src = open(SRC).read()
KN = [int(q) for q in re.search(r'RHS_KNUM\[\] = \{([^}]*)\}', src).group(1).split(',')]
KD = [int(q) for q in re.search(r'RHS_KDEN\[\] = \{([^}]*)\}', src).group(1).split(',')]
JETS = re.search(r'RHS_JET\[\] = \{([^}]*)\}', src).group(1).replace('"', '').replace(' ', '').split(',')
body = src[src.index('{', src.index('rhs_eval')) + 1:]
stmts = re.findall(r'const auto (\w+) = (.*?);', body, re.S)
outs = re.search(r'out\[0\] = (\w+); out\[1\] = (\w+); out\[2\] = (\w+); out\[3\] = (\w+); out\[4\] = (\w+);', body).groups()

# ---------------------------------------------------------------- a parser of the C-like expressions
def tokenize(s):
    return re.findall(r'K\[\d+\]|[A-Za-z_]\w*|\d+|[()+\-*]', s)

def parse(tokens):
    pos = [0]
    def peek(): return tokens[pos[0]] if pos[0] < len(tokens) else None
    def take(): pos[0] += 1; return tokens[pos[0] - 1]
    def atom():
        t = take()
        if t == '(':
            e = expr(); assert take() == ')'; return e
        if t == '-':
            return ('neg', atom())
        if t.startswith('K['):
            return ('K', int(t[2:-1]))
        return ('var', t)
    def term():
        e = atom()
        while peek() == '*':
            take(); e = ('mul', e, atom())
        return e
    def expr():
        e = term()
        while peek() in ('+', '-'):
            op = take(); e = ('add' if op == '+' else 'sub', e, term())
        return e
    e = expr(); assert pos[0] == len(tokens), (tokens[pos[0]:])
    return e

ast = [(name, parse(tokenize(e))) for name, e in stmts]

# ---------------------------------------------------------------- names in the display
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
JNAME = {'R': 'R', 'iR': 'R⁻¹', 'ES': 'e^S', 'iES': 'e^(−S)', 'OM2': 'Ω²', 'iOM2': 'Ω⁻²'}
def vname(v):
    if v in JNAME: return JNAME[v]
    if re.fullmatch(r't\d+', v): return 't' + v[1:].translate(SUB)
    if re.fullmatch(r'r\d', v): return 'r' + v[1:].translate(SUB)
    if v in ('Xm', 'Xn', 'XR', 'XW'): return 'X_' + v[1:]
    if v == 'Svv': return 'X_s'
    return v                                  # R_u, m_vx, x, ...
def kname(i):
    q = Fr(KN[i], KD[i])
    return str(q.numerator) if q.denominator == 1 else '(%d/%d)' % (q.numerator, q.denominator)
def show(e, top=True):
    k = e[0]
    if k == 'var': return vname(e[1])
    if k == 'K': return kname(e[1])
    if k == 'neg':
        return '−' + (show(e[1], False) if e[1][0] in ('var', 'K') else '(' + show(e[1]) + ')')
    if k == 'mul':
        return '%s ⊙ %s' % (show(e[1], False) if e[1][0] in ('mul', 'var', 'K') else '(' + show(e[1]) + ')',
                            show(e[2], False) if e[2][0] in ('var', 'K') else '(' + show(e[2]) + ')')
    if k in ('add', 'sub'):
        s = '%s %s %s' % (show(e[1], e[1][0] in ('add', 'sub')), '+' if k == 'add' else '−',
                          show(e[2], False) if e[2][0] not in ('add', 'sub') else '(' + show(e[2]) + ')')
        return s if top else '(' + s + ')'
    raise ValueError(k)

# ---------------------------------------------------------------- evaluation in the rule's arithmetic
def ev(e, env):
    k = e[0]
    if k == 'var': return env[e[1]]
    if k == 'K': return fl(Fr(KN[e[1]], KD[e[1]]))
    if k == 'neg': return -ev(e[1], env)
    if k == 'mul': return mul(ev(e[1], env), ev(e[2], env))
    if k == 'add': return ev(e[1], env) + ev(e[2], env)
    if k == 'sub': return ev(e[1], env) - ev(e[2], env)

def run(asts, inputs):
    env = dict(inputs)
    for name, e in asts: env[name] = ev(e, env)
    return [env[o] for o in outs]

# ---------------------------------------------------------------- the display text
def wrap_sum(lhs, text, width=117, indent='    '):
    """a long sum, broken only before a sign at parenthesis depth 0; continuation lines indented further"""
    terms, depth, cur = [], 0, ''
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if depth == 0 and text[i:i + 3] in (' + ', ' − '):
            terms.append(cur); cur = text[i + 1:i + 2]; i += 2; continue
        cur += ch; i += 1
    terms.append(cur)
    lines, line = [], indent + lhs + ' := ' + terms[0]
    for t in terms[1:]:
        t = t.strip()
        piece = t[0] + ' ' + t[1:].strip()
        if len(line) + 1 + len(piece) > width:
            lines.append(line); line = indent + '        ' + piece
        else:
            line += ' ' + piece
    lines.append(line)
    assert max(len(l) for l in lines) <= 121, lhs
    return lines

disp = []
for name, e in ast:
    txt = show(e)
    lhs = vname(name)
    if len('    ' + lhs + ' := ' + txt) <= 117:
        disp.append('    %s := %s' % (lhs, txt))
    else:
        disp += wrap_sum(lhs, txt)

# ---------------------------------------------------------------- the round trip: parse the display back
def parse_math(lines):
    stm = []; cur = None
    for ln in lines:
        m = re.match(r'\s+(\S+) := (.*)$', ln)
        if m:
            if cur: stm.append(cur)
            cur = [m.group(1), m.group(2)]
        else:
            cur[1] += ' ' + ln.strip()
    stm.append(cur)
    inv = {vname(v): v for v in JETS + ['x']}
    def tok(s):
        s = s.replace('⊙', ' * ').replace('−', ' - ').replace('(', ' ( ').replace(')', ' ) ').replace('+', ' + ')
        out = []
        for t in s.split():
            out.append(t)
        return out
    res = []
    for lhs, rhs in stm:
        # restore names with parentheses inside (e^(−S)) and fractions before tokenizing
        r = rhs.replace('e^(−S)', 'iES').replace('e^S', 'ES').replace('R⁻¹', 'iR').replace('Ω⁻²', 'iOM2').replace('Ω²', 'OM2')
        r = re.sub(r'\((\d+)/(\d+)\)', lambda m: ' FRAC_%s_%s ' % (m.group(1), m.group(2)), r)
        r = re.sub(r't([₀-₉]+)', lambda m: 't' + m.group(1).translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')), r)
        r = re.sub(r'r([₁-₅])', lambda m: 'r' + m.group(1).translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')), r)
        r = r.replace('X_m', 'Xm').replace('X_n', 'Xn').replace('X_R', 'XR').replace('X_W', 'XW')
        toks = tok(r)
        # map integer literals and fractions to K-like nodes
        res.append((lhs, toks))
    return res

def parse_toks(toks):
    pos = [0]
    def peek(): return toks[pos[0]] if pos[0] < len(toks) else None
    def take(): pos[0] += 1; return toks[pos[0] - 1]
    def atom():
        t = take()
        if t == '(':
            e = expr(); assert take() == ')'; return e
        if t == '-': return ('neg', atom())
        if t.startswith('FRAC_'):
            _, a, b = t.split('_'); return ('Q', Fr(int(a), int(b)))
        if t.isdigit(): return ('Q', Fr(int(t)))
        return ('var', t)
    def term():
        e = atom()
        while peek() == '*': take(); e = ('mul', e, atom())
        return e
    def expr():
        e = term()
        while peek() in ('+', '-'):
            op = take(); e = ('add' if op == '+' else 'sub', e, term())
        return e
    e = expr(); assert pos[0] == len(toks), toks[pos[0]:]
    return e

def ev2(e, env):
    k = e[0]
    if k == 'var': return env[e[1]]
    if k == 'Q': return fl(e[1])
    if k == 'neg': return -ev2(e[1], env)
    if k == 'mul': return mul(ev2(e[1], env), ev2(e[2], env))
    if k == 'add': return ev2(e[1], env) + ev2(e[2], env)
    if k == 'sub': return ev2(e[1], env) - ev2(e[2], env)

back = [(lhs, parse_toks(t)) for lhs, t in parse_math(disp)]
name_back = {vname(n): n for n, _ in ast}
rng = random.Random(5)
for trial in range(200):
    inp = {j: rng.randrange(-ONE, ONE) * rng.choice([1, 3, 1 << 20]) >> rng.randrange(0, 60) for j in JETS}
    inp['x'] = rng.randrange(-ONE, ONE)
    inp['R'] = rng.randrange(1, 20) * ONE + rng.randrange(ONE)
    o1 = run(ast, inp)
    env = dict(inp)
    for lhs, e in back:
        env[name_back[lhs]] = ev2(e, env)
    o2 = [env[o] for o in outs]
    assert o1 == o2, trial
print('round trip: 200 random inputs, all five outputs identical bit for bit')
print('statements', len(ast), 'display lines', len(disp), 'longest', max(len(l) for l in disp))
open('rhs_display.txt', 'w').write('\n'.join(disp) + '\n')
print('outputs order', outs)
