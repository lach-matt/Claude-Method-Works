# Check the derivative counts of prop:fwd-calculus (from eq:fwd-expansion, eq:fwd-ecount, eq:fwd-local), the
# parameters of lem:fwd-box, the tame losses of lem:fwd-tame and the sum of thm:fwd-loss. Integers only.
import math
n = 5

def ee(x):  # least even integer strictly above the integer x
    return x + 1 if x % 2 else x + 2

def K_local(A, B):
    J1 = 2*A + 2*B + 1
    return J1 + 6 + ee(n + 1 + J1 + A + B)

def expansion(T, r, S):
    R = S + r*T
    B = n + 1 + max((r + 1)*T, S + (r - 1)*T)
    JR = T + R + 1
    JC = r*T + R + 1
    twoK = T + R + 1 if (T + R + 1) % 2 == 0 else T + R + 2
    counts = [2*JR + B + ee(n + 1 + JR + T), twoK + B, B + 2*(JR - 1)]
    if r >= 2:
        counts += [(JC + B) + (r - 2)*(JC - 1) + 2*(JR - 1), JC + B + ee(n + 1 + JC + (r - 1)*T) + 2*(JR - 1)]
    main_extra = (r - 1)*(JC - 1) + 2*(JR - 1)
    return dict(R=R, B=B, JR=JR, JC=JC, twoK=twoK, counts=counts, main_extra=main_extra)

bad = []
for T in range(1, 401):
    # (a)
    a = K_local(T, T)
    if a != 10*T + 15: bad.append(('a', T, a))
    # (b)
    e1 = expansion(T, 2, 3*T + 1)
    mainb = K_local(T, 2*T + 1) + e1['main_extra']
    e2 = expansion(2*T, 1, 3*T + 1)   # T replaced by 2T for Op(a1 a2)
    mainb2 = K_local(T, 2*T + 1) + e2['main_extra']
    b = max(e1['counts'] + [mainb] + e2['counts'] + [mainb2])
    if b > 34*T + 24: bad.append(('b', T, b))
    if T == 100:
        print('(b) T=100', e1, mainb, e2, mainb2, 'max', b)
    # stated sub-bounds for (b)
    assert e1['R'] == 5*T + 1 and e1['B'] == 4*T + 7 and e1['JR'] == 6*T + 2 and e1['twoK'] == 6*T + 2 and e1['JC'] == 7*T + 2
    assert e1['counts'][0] <= 23*T + 21 and e1['counts'][1] == 10*T + 9 and e1['counts'][2] == 16*T + 9
    assert e1['counts'][4] <= 31*T + 21 and mainb <= 34*T + 24
    assert e2['R'] == 5*T + 1 and e2['B'] == 4*T + 6 and e2['JR'] == 7*T + 2
    assert e2['counts'][0] <= 27*T + 20 and e2['counts'][1] <= 11*T + 9 and e2['counts'][2] <= 18*T + 8 and mainb2 <= 29*T + 23
    # (c)
    e3 = expansion(T, 1, 2*T + 1)
    mainc = K_local(T, T + 1) + e3['main_extra']
    c = max(e3['counts'] + [mainc])
    assert e3['R'] == 3*T + 1 and e3['B'] == 2*T + 7 and e3['JR'] == 4*T + 2
    assert e3['counts'][0] <= 15*T + 21 and e3['counts'][1] <= 6*T + 9 and e3['counts'][2] <= 10*T + 9
    assert mainc == 18*T + 23 and K_local(T, T + 1) == 10*T + 21, (T, mainc)
    if c > 18*T + 23: bad.append(('c', T, c))
    # (d)
    e4 = expansion(T, 2, 3*T + 2)
    maind = K_local(T, 2*T + 2) + e4['main_extra']
    e5 = expansion(2*T + 1, 1, 3*T + 2)
    maind2 = K_local(T, 2*T + 2) + e5['main_extra']
    d_counts = e4['counts'] + [maind] + [x + 1 for x in e5['counts']] + [maind2 + 1]
    d = max(d_counts)
    assert e4['R'] == 5*T + 2 and e4['B'] == 4*T + 8 and e4['JR'] == 6*T + 3 and e4['twoK'] <= 6*T + 4 and e4['JC'] == 7*T + 3
    assert e4['counts'][0] <= 23*T + 25 and e4['counts'][1] <= 10*T + 12 and e4['counts'][2] <= 16*T + 12 and e4['counts'][4] <= 31*T + 25
    assert maind <= 34*T + 32
    assert e5['R'] == 5*T + 3 and e5['B'] == 4*T + 8 and e5['JR'] == 7*T + 5
    assert e5['counts'][0] + 1 <= 27*T + 33 and e5['counts'][1] + 1 <= 11*T + 15 and e5['counts'][2] + 1 <= 18*T + 17 and maind2 + 1 <= 29*T + 35
    if d > 34*T + 32: bad.append(('d', T, d))
    if T == 100: print('(d) T=100 main exact', maind)
    # (e)
    e6 = expansion(T, 6, 2*T)
    ee_ = max(e6['counts'])
    assert e6['R'] == 8*T and e6['B'] == 7*T + 6 and e6['JR'] == 9*T + 1 and e6['twoK'] <= 9*T + 2 and e6['JC'] == 14*T + 1
    assert e6['counts'] [0] == 35*T + 16 and e6['counts'][1] <= 16*T + 8 and e6['counts'][2] == 25*T + 6
    assert e6['counts'][3] == 95*T + 7 and e6['counts'][4] <= 58*T + 16
    if ee_ > 95*T + 7: bad.append(('e', T, ee_))
    # all r <= 6, S <= 2T for (e)
    for r in range(1, 7):
        for S in range(0, 2*T + 1, max(1, T // 7)):
            if max(expansion(T, r, S)['counts']) > 95*T + 7: bad.append(('e-r', T, r, S))
    # (f)
    e7 = expansion(T, 6, 7*T + 3)
    mainf = K_local(T, 6*T + 3) + e7['main_extra']
    f = max(e7['counts'] + [mainf])
    assert e7['R'] == 13*T + 3 and e7['B'] == 12*T + 9 and e7['JR'] == 14*T + 4 and e7['twoK'] == 14*T + 4 and e7['JC'] == 19*T + 4
    assert e7['counts'][0] <= 55*T + 29 and e7['counts'][1] == 26*T + 13 and e7['counts'][2] == 40*T + 15
    assert e7['counts'][3] == 135*T + 31 and e7['counts'][4] <= 83*T + 31 and mainf <= 158*T + 52
    for r in range(1, 7):
        ex = expansion(T, r, 7*T + 3)
        m_ = K_local(T, 6*T + 3) + ex['main_extra']
        if max(ex['counts'] + [m_]) > 158*T + 52: bad.append(('f-r', T, r))
    if f > 158*T + 52: bad.append(('f', T, f))
    # lem:ii-a-8-5 (b)
    e8 = expansion(T, 3, 2*T)
    assert e8['R'] == 5*T and e8['B'] == 4*T + 6 and e8['JR'] == 6*T + 1 and e8['JC'] == 8*T + 1
    c8 = e8['counts']
    assert c8[0] <= 23*T + 17 and c8[1] <= 10*T + 8 and c8[2] == 16*T + 6 and c8[3] == 32*T + 7 and c8[4] <= 34*T + 15
    assert 158*T + 52 <= 200*T + 100 - 2
    if T == 100:
        print('T=100: (a)', a, '(b)', b, '(c)', c, '(d)', d, '(e)', ee_, '(f)', f, 'a85b', max(c8))
print('violations:', bad[:10], len(bad))

# lem:fwd-box parameters
def D5(m, sp, sm, N):
    tau = max(1, sp + N)
    sig = max(abs(sm - tau), abs(sp))
    Kp = math.ceil(sig) + m + 2
    return dict(tau=tau, sig=sig, Kp=Kp, symb=(-2*sig - m - 1, 2*sig + m + 1), sob=(-sig - N - m - 2, Kp),
                Ne=sp + N + sig + m + 2)
cases = {
 '(2,s+1,13)': (2, 12, -9, 13), '(2,s,13)': (2, 11, -10, 13),
 'Sv s Step2': (2, 11, -10, 11), 'Sv s Step4': (2, 11, -10, 12), 'Sv s Step3': (2, 13, 13, 0),
 'Sv(i) s=-13': (2, 2, 2, 13), 'Sv s+2 Step2': (2, 13, -8, 9), 'Sv s+2 Step4': (2, 13, -8, 10), 'Sv s+2 Step3': (2, 11, 11, 0),
}
for k, v in cases.items():
    print(k, D5(*v))
print('D4 N bound', 12 + 13 + 2 + 1, 'D4 lowest Sobolev', -9 - 12 - 13 - 2 - 2)
# (R) at constant s: tau = s - s0
for s, s0 in [(12, 8), (-10, -13), (13, 0), (2, -13)]:
    tau = s - s0; sig = max(abs(s - tau), abs(s)); print('(R)', s, s0, 'sigma*', sig)

# lem:fwd-tame
def dt(sup_t, inf_t, inf_t0):
    sb = max(0, math.ceil(sup_t)); sl = max(0, math.ceil(-inf_t)); sl0 = max(0, math.ceil(-inf_t0))
    return sb + 2*max(sl, sl0) + 6
S = (11, -10)
print('(i)', dt(9, -12, -12))
print('(ii) s+1', dt(12, -9, -9), 's-1', dt(10, -11, -11), 's+3', dt(14, -7, -7))
print('(B) (13,8)', dt(13, 13, 8), '(6,6)', dt(6, 6, 6), '(-9,-13)', dt(-9, -9, -13), '(-15,-15)', dt(-15, -15, -15))
print('a-9-9 s+1', dt(11, -10, -15) + 2, 'a-9-9 s', dt(10, -11, -15) + 2, 'a-9-8', dt(10, -11, -15) + 1)
print('thm:fwd-loss', 200*100 + 100 + 4 + 49 + 10 + 11 + 1 + 5, ' sharp', 15852 + 2 + 4, 15852 + 2 + 4 + 76)
