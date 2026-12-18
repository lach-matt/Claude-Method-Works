"""Seeley coefficients of lem:ii-e-1-3 (b) and lem:s07-extension: eps_l = 3^(-l), sin(pi s/2) = sum c_l s^l.
Checks  sum_l c_l eps_l^(-j) = (-1)^j  and  sum_l c_l (-1/eps_l)^q = 1, and finiteness of sum |c_l| eps_l^(1/2-j),
with mpmath (precision and number of terms raised with j; the series are entire in s), and the closed form
sin(pi 3^j / 2) = (-1)^((3^j - 1)/2) = (-1)^j.
"""
import mpmath as mp

mp.mp.dps = 60


def c(l):
    if l % 2 == 0:
        return mp.mpf(0)
    m = (l - 1) // 2
    return (-1) ** m * (mp.pi / 2) ** l / mp.factorial(l)


for j in range(0, 7):
    mp.mp.dps = 60 + int(1.5 * 3 ** j)
    N = 200 + 6 * 3 ** j
    s = mp.fsum(c(l) * mp.mpf(3) ** (l * j) for l in range(N))
    s2 = mp.fsum(c(l) * (-mp.mpf(3) ** l) ** j for l in range(N))
    a = mp.fsum(abs(c(l)) * mp.mpf(3) ** (l * (j - mp.mpf(1) / 2)) for l in range(N))
    print(f"j={j}: sum c_l 3^(lj) = {mp.nstr(s, 15)} (expected {(-1) ** j});"
          f"  sum c_l (-3^l)^j = {mp.nstr(s2, 15)} (expected 1);  sum |c_l| 3^(l(j-1/2)) = {mp.nstr(a, 10)}")

for j in range(0, 21):
    assert ((3 ** j - 1) // 2) % 2 == j % 2
print("closed form: (3^j - 1)/2 has the parity of j for j = 0..20")
