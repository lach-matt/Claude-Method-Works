"""WP-I: the node pass of an S5 element on other rows, scaled from the (1, D_A) measurement (61.7 CPU-s per t-node,
N+1 = (125, 245, 389), block (105, 137, 185), 63 chunks) two ways, which bracket it: (A) all of the per-t-node cost
proportional to the nodes of the t-node (jets, residuals, conversions); (B) all of it proportional to the ball products
5 (6 n1 n2 n3 + 6 N2 n2 n3 + 10 N2 n3 N3) + 8 (N2^2 N3 + N2 N3^2).  N scales with the degree in each direction
(N_d+1 = (1,D_A)'s x degree ratio), times a tail factor for a lower tol3 (+6 % nodes per decade, measured on the
(2,1) scan's choose_N), applied to the node count.  Scan sums scale as n1^2 n2 n3 (row-wise re-expansion).
usage: estimate.py"""
T0, N0, n0 = 61.7, (125, 245, 389), (105, 137, 185)
SCAN0 = 500.0          # CPU-s, (2,1) scan of 20-24 candidates


def prod(n, N):
    n1, n2, n3 = n; N1, N2, N3 = N
    return 5 * (6 * n1 * n2 * n3 + 6 * N2 * n2 * n3 + 10 * N2 * n3 * N3) + 8 * (N2 * N2 * N3 + N2 * N3 * N3)


P0 = prod(n0, N0); V0 = N0[1] * N0[2]
rows = [('(2, D*) M 184', (152, 184, 184), (3, 4)), ('(1, D*) M 200', (136, 200, 200), (6, 7)), ('(1, D*) M 328', (136, 200, 328), (6, 7))]
for name, (Nt, Ns, Me), decs in rows:
    n = (Nt + 1, Ns + 1, Me + 1)
    N = tuple(int(round(N0[d] * n[d] / n0[d])) for d in range(3))
    tA = N[0] * T0 * (N[1] * N[2]) / V0
    tB = N[0] * T0 * prod(n, N) / P0
    scan = SCAN0 * (n[0] ** 2 * n[1] * n[2]) / (n0[0] ** 2 * n0[1] * n0[2])
    for d in decs:
        f = 1.06 ** d
        print('%-15s n %s N+1 %s %.1fM nodes; tol3 %d decades lower (x%.2f): node pass %.0f-%.0f CPU-s, scan ~%.0f CPU-s' % (
            name, n, N, N[0] * N[1] * N[2] / 1e6, d, f, f * min(tA, tB), f * max(tA, tB), scan))
print('(1, D_A) node pass %.0f CPU-s (125 t-nodes x %.1f)' % (125 * T0, T0))
