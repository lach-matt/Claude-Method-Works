"""The arithmetic model and the elementary functions of P-APPC2 (sec:appc-arith, sec:appc-functions), exactly as the
text states them, in Python integers.  A number x of F = 2^-B Z is held as the integer X = 2^B x."""
from fractions import Fraction as Fr

B = 320
ONE = 1 << B

def fl(q):                      # floor_B of a rational (Fraction or int)
    q = Fr(q)
    return (q.numerator << B) // q.denominator

def mul(x, y):                  # x (.) y = floor(x y)_B
    return (x * y) >> B          # Python >> on negative ints is floor

def div(x, y):                  # x (/) y = floor(x / y)_B, y in F, y != 0
    return (x << B) // y

def divi(x, n):                 # x (/) n for an integer n != 0
    return x // n

def sqrtB(x):                   # floor of sqrt(x), x >= 0
    import math
    return math.isqrt(x << B)

def dot(a, b):                  # exact sum of exact products, floored once
    return sum(p * q for p, q in zip(a, b)) >> B

def k_of(y, shift):             # least k >= 0 with |y| <= 2^(k - shift)
    k = 0
    while abs(y) > (ONE << k >> shift) if k >= 0 else True:
        k += 1
    return k

def expB(y, N=45):
    k = 0
    while abs(y) * 8 > (ONE << k):    # |y| <= 2^(k-3)  <=>  8|y| <= 2^k
        k += 1
    z = y >> k                        # floor(y / 2^k)_B
    E = ONE
    for n in range(N, 0, -1):
        E = ONE + divi(mul(z, E), n)
    for _ in range(k):
        E = mul(E, E)
    return E

def sincosB(y, N=45):
    k = 0
    while abs(y) * 8 > (ONE << k):
        k += 1
    z = y >> k
    zz = mul(z, z)
    # sin z = z (1 - z^2/(2.3) (1 - z^2/(4.5) (...))), Horner over odd degrees up to N (N odd); cos up to N - 1
    S = ONE
    for j in range((N - 1) // 2, 0, -1):          # degrees 2j+1 down to 3
        S = ONE - divi(mul(zz, S), (2 * j) * (2 * j + 1))
    S = mul(z, S)
    C = ONE
    for j in range((N - 1) // 2, 0, -1):          # degrees 2j down to 2
        C = ONE - divi(mul(zz, C), (2 * j - 1) * (2 * j))
    for _ in range(k):
        S, C = 2 * mul(S, C), mul(C, C) - mul(S, S)
    return S, C

def piB():
    def A(n, J):
        return sum((-1) ** j * fl(Fr(1, (2 * j + 1) * n ** (2 * j + 1))) for j in range(J + 1))
    return 16 * A(5, 70) - 4 * A(239, 20)

L2 = 2 * sum(fl(Fr(1, (2 * j + 1) * 3 ** (2 * j + 1))) for j in range(111))

def logB(y, J=70):
    assert y > 0
    m = y.bit_length() - 1 - B                    # 2^m <= y < 2^(m+1)
    w = (y << -m) if m < 0 else (y >> m)          # y / 2^m: exact for m <= 0, floored for m > 0
    if 2 * w >= 3 * ONE:                          # w >= 3/2
        w = w >> 1; m += 1
    t = div(w - ONE, w + ONE)
    u = mul(t, t)
    Q = fl(Fr(1, 2 * J + 1))
    for j in range(J - 1, -1, -1):
        Q = fl(Fr(1, 2 * j + 1)) + mul(u, Q)
    return m * L2 + 2 * mul(t, Q)

PI = piB()

def chat(j, n):                                   # c(j, n): cos(pi j / n) on 0 <= j < 2n
    j %= 2 * n
    if j > n: j = 2 * n - j
    if j == 0: return ONE
    if j == n: return -ONE
    return sincosB(divi(j * PI, n))[1]

def sinhcosh(xi):
    e, f = expB(xi), expB(-xi)
    return divi(e - f, 2), divi(e + f, 2)

A_CH = fl(Fr(1, 500))
XI0 = -logB(fl(4500) + sqrtB(fl(4500 ** 2 + 1)))
LAM2 = sqrtB(fl(Fr(1, 10)))

def seed(xi, v):
    sh, ch = sinhcosh(xi)
    u1 = mul(A_CH, sh); u = u1 - ONE
    H = v - 2 * u + logB(div(u1, u1 - 2 * ONE))
    G = lambda r: 2 * r + logB(div(r - ONE, r + ONE))
    r0 = ONE + (ONE >> 32); r1 = divi(max(H, 0), 2) + 3 * ONE
    for _ in range(80):
        mid = divi(r0 + r1, 2)
        if G(mid) < H: r0 = mid
        else: r1 = mid
    R = r0
    for _ in range(6):
        R = R - div(G(R) - H, 2 * ONE + div(2 * ONE, mul(R, R) - ONE))
    f = ONE - div(ONE, mul(R, R)); g = ONE - div(ONE, mul(u, u))
    return dict(R=R, Rv=divi(f, 2), Ru=-div(f, g), OM2=div(f, 2 * g), Wv=div(ONE, 2 * mul(mul(R, R), R)),
                du=mul(A_CH, ch), u=u, H=H)
