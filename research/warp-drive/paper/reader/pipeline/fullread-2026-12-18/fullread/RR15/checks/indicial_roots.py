"""RR15 check: type-wise indicial determinants of the b-normal operator of the Minkowski wave operator
on functions, 1-forms and symmetric 2-tensors (chapter 30, Lemma iii-a1-2-1, eq iii-a1-2-11, Lemma iii-a1-2-3).

The type-wise matrix I(iota) is built directly from the chapter's B1, B2 (general-nu replacements as stated after
eq iii-a1-2-8) and the identities of Lemma iii-a1-1-5; its determinant is compared with
prod_{d in D} ( -(iota+d)(iota-d-nu+1) ) for the lists D of Lemma iii-a1-2-3.  Exact arithmetic (sympy)."""
import sympy as sp

i, l, nu = sp.symbols('iota l nu')

def scal(nu_):
    return -i**2 + (nu_ - 1)*i

def target(D, nu_):
    return sp.expand(sp.prod([-(i + d)*(i - d - nu_ + 1) for d in D]))

def check(name, M, D, nu_, subs=None):
    det = sp.expand(sp.factor(M.det()))
    tgt = target(D, nu_)
    diff = sp.simplify(det - tgt)
    ok = diff == 0
    print(f"{name:40s} {'OK' if ok else 'FAIL'}", '' if ok else sp.factor(det))
    return ok

def one_forms(nu_, lv):
    k2 = lv*(lv + nu_ - 1)
    h = sp.Rational(1, 1)*nu_/2
    res = []
    # s0: (aS, bS, 0), S constant
    M = sp.Matrix([[scal(nu_) + h, -h], [-h, scal(nu_) + h]])
    res.append(check(f'1-forms s0 nu={nu_}', M, [0, 1], nu_))
    if lv >= 1:
        # sl: (aS, bS, c dS); rows a,b: +-(nu/2) a, -+(nu/2) b, -+ delta(c dS) = -+ c k2 S
        # row c: -2 d(aS) + 2 d(bS) + c dS ; Laplacian on dS is (k2 - nu + 1)
        M = sp.Matrix([[scal(nu_) + k2 + h, -h, -k2],
                       [-h, scal(nu_) + k2 + h, k2],
                       [-2, 2, scal(nu_) + (k2 - nu_ + 1) + 1]])
        res.append(check(f'1-forms sl l={lv} nu={nu_}', M, [lv - 1, lv, lv + 1], nu_))
        # vl: (0,0,cV): Laplacian (k2 - 1)
        M = sp.Matrix([[scal(nu_) + (k2 - 1) + 1]])
        res.append(check(f'1-forms vl l={lv} nu={nu_}', M, [lv], nu_))
    return res

def two_tensors_scalar(nu_, lv):
    """columns/rows (a, b, c, e, f, p, q) for (aS, bS, c dS, eS, f dS, pS g + q delta0* dS)."""
    k2 = lv*(lv + nu_ - 1)
    A = sp.Rational(1, 1)*nu_          # entry 3 -> nu
    Bh = -sp.Rational(1, 1)*nu_/2      # entry -3/2 -> -nu/2
    C7 = (nu_ + 4)/sp.Integer(2)       # 7/2
    C5 = -(nu_ + 2)/sp.Integer(2)      # -5/2
    s = scal(nu_)
    dd = sp.Rational(nu_ - 1, nu_)*(k2 - nu_)   # delta(delta0* dS) = dd dS
    # action of B2 on the type, collected as coefficient rows (output coefficient of S, S, dS, S, dS, gS, delta0*dS)
    # tr Q = nu p S ; delta Q = (-p + dd q) dS ; delta*(c dS) = c delta0* dS - c (k2/nu) g S
    rows = {
        'a': {'a': A, 'b': -A, 'c': -2*k2, 'p': -sp.Rational(1, 2)*nu_},
        'b': {'a': Bh, 'b': A, 'c': k2, 'e': Bh, 'f': -k2, 'p': sp.Rational(1, 2)*nu_},
        'c': {'a': -2, 'b': 2, 'c': C7, 'f': C5, 'p': 1, 'q': -dd},
        'e': {'b': -A, 'e': A, 'f': 2*k2, 'p': -sp.Rational(1, 2)*nu_},
        'f': {'b': -2, 'c': C5, 'e': 2, 'f': C7, 'p': -1, 'q': dd},
        # Q row: -2 g a + 4 g b - 4 delta*(c dS) - 2 g e + 4 delta*(f dS) + 2 Q, split into g S and delta0* dS parts
        'p': {'a': -2, 'b': 4, 'c': 4*k2/sp.Integer(nu_), 'e': -2, 'f': -4*k2/sp.Integer(nu_), 'p': 2},
        'q': {'c': -4, 'f': 4, 'q': 2},
    }
    lap = {'a': k2, 'b': k2, 'c': k2 - nu_ + 1, 'e': k2, 'f': k2 - nu_ + 1, 'p': k2, 'q': k2 - 2*nu_}
    if lv == 0:
        keys = ['a', 'b', 'e', 'p']; D = [0, 0, 1, 2]
    elif lv == 1:
        keys = ['a', 'b', 'c', 'e', 'f', 'p']; D = [0, 1, 1, 1, 2, 3]
    else:
        keys = ['a', 'b', 'c', 'e', 'f', 'p', 'q']; D = [lv - 2, lv - 1, lv, lv, lv, lv + 1, lv + 2]
    n = len(keys)
    M = sp.zeros(n, n)
    for r, kr in enumerate(keys):
        for c_, kc in enumerate(keys):
            M[r, c_] = rows[kr].get(kc, 0)
        M[r, r] += s + lap[kr]
    return check(f'2-tensors s{lv} nu={nu_}', M, D, nu_)

def two_tensors_vector(nu_, lv):
    k2 = lv*(lv + nu_ - 1)
    C7 = (nu_ + 4)/sp.Integer(2); C5 = -(nu_ + 2)/sp.Integer(2)
    s = scal(nu_)
    dv = sp.Rational(1, 2)*(k2 - nu_)   # delta delta* V
    if lv == 1:
        M = sp.Matrix([[s + k2 - 1 + C7, C5], [C5, s + k2 - 1 + C7]])
        return check(f'2-tensors v1 nu={nu_}', M, [1, 2], nu_)
    # (c V, f V, q delta* V); row c: 7/2 c - 5/2 f - delta(q delta*V) ; row f: -5/2 c + 7/2 f + delta(q delta* V)
    # Q row: -4 delta*(cV) + 4 delta*(fV) + 2Q
    M = sp.Matrix([[s + k2 - 1 + C7, C5, -dv],
                   [C5, s + k2 - 1 + C7, dv],
                   [-4, 4, s + (k2 - nu_ - 2) + 2]])
    return check(f'2-tensors v{lv} nu={nu_}', M, [lv - 1, lv, lv + 1], nu_)

def two_tensors_tensor(nu_, lv):
    k2 = lv*(lv + nu_ - 1)
    M = sp.Matrix([[scal(nu_) + (k2 - 2) + 2]])
    return check(f'2-tensors t{lv} nu={nu_}', M, [lv], nu_)

allok = []
for nu_ in (2, 3, 4):
    for lv in range(0, 6):
        allok += one_forms(nu_, lv)
        allok.append(two_tensors_scalar(nu_, lv))
        if lv >= 1:
            allok.append(two_tensors_vector(nu_, lv))
        if lv >= 2:
            allok.append(two_tensors_tensor(nu_, lv))

# eq iii-a1-2-11 with symbolic l at nu = 3, against the printed factorisation
k2 = l*(l + 2)
M = sp.Matrix([[-i**2 + 2*i + k2 + sp.Rational(3, 2), -sp.Rational(3, 2), -k2],
               [-sp.Rational(3, 2), -i**2 + 2*i + k2 + sp.Rational(3, 2), k2],
               [-2, 2, -i**2 + 2*i + k2 - 2 + 1]])
printed = -(i + l + 1)*(i + l)*(i + l - 1)*(i - l - 1)*(i - l - 2)*(i - l - 3)
ok = sp.expand(M.det() - printed) == 0
print('eq iii-a1-2-11 printed determinant (symbolic l)', 'OK' if ok else 'FAIL')
allok.append(ok)
# no indicial root in (0, 2) for nu = 3: R(D) = {-d, d+2} with d >= 0 integer
print('ALL', 'OK' if all(allok) else 'FAIL', len(allok), 'checks')
