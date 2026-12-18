"""R-CX check 3: the order in which the rewritten Step 10 (with Step 6 and the statement) fixes its constants.

An edge X <- Y means "X is chosen after, and may depend on, Y", each read off the merged text of Chapter 51:
  r_1 <- (M,c)            lem:class-leaf-states: r_1, C depend only on M, c, rho1(p), r_*
  (M,c) <- u0             the ball B' of lem:class-leaf-differences around the background u0 (written ů)
  delta_B, C_L <- u0      def:class-adapted
  K_B <- u0               Step 6: the past flow of P̊_A from the points where B meets the axes
  r_B <- delta_B, K_B     Step 6: r_B in (0, delta_B], each r_B' so small that U_(r_B') misses K_B
  zeta <- r_B, K_B, u0    Step 6: zeta_A' = 0 on U_(r_B), zeta_A = 1 near T̊_A and near K_B
  L <- u0                 Step 10: Lipschitz constant of the flow of P_A, depending only on u0 for eps small
  delta1 <- u0, zeta      Step 10: "delta1 > 0 depends only on ů and the cut-offs"
  delta_* <- delta1, L, delta_B, r_1, r_B, C_L      Step 10 and Step 6 (4 delta_* e^(L(tau1-tau0)) <= delta1, ...)
  partition <- delta_*    Step 6: S_A^ax used only within delta_* of the axes
  eps <- delta_*, delta1, zeta, r_B, C_L, L         Steps 6 and 10 ("for delta_* small and then eps small")
  N_cover <- delta_*      Step 10: finitely many sets cover; enters the Gronwall constant only (no smallness)
  C_gronwall <- N_cover, (M,c)
A topological order must exist (no circular choice); negative controls: adding delta1 <- delta_*, or
zeta <- delta_*, or L <- eps used for smallness (eps <- L kept), creates a cycle and is detected.
"""
import sys
E = {
    '(M,c)': ['u0'], 'r_1': ['(M,c)'], 'delta_B': ['u0'], 'C_L': ['u0'], 'K_B': ['u0'],
    'r_B': ['delta_B', 'K_B'], 'zeta': ['r_B', 'K_B', 'u0'], 'L': ['u0'], 'delta1': ['u0', 'zeta'],
    'delta_*': ['delta1', 'L', 'delta_B', 'r_1', 'r_B', 'C_L'], 'partition': ['delta_*'],
    'eps': ['delta_*', 'delta1', 'zeta', 'r_B', 'C_L', 'L'], 'N_cover': ['delta_*'], 'C_gronwall': ['N_cover', '(M,c)'],
    'u0': [],
}
def topo(edges):
    order, state = [], {}
    def visit(n, stack):
        if state.get(n) == 1:
            raise ValueError('cycle: ' + ' <- '.join(stack + [n]))
        if state.get(n) == 2:
            return
        state[n] = 1
        for m in edges.get(n, []):
            visit(m, stack + [n])
        state[n] = 2; order.append(n)
    for n in edges:
        visit(n, [])
    return order
fails = 0
try:
    o = topo(E); print('PASS order exists: ' + ', '.join(o))
except ValueError as e:
    print('FAIL', e); fails += 1
for extra in (('delta1', 'delta_*'), ('zeta', 'delta_*'), ('L', 'eps'), ('r_B', 'eps')):
    E2 = {k: list(v) for k, v in E.items()}; E2[extra[0]].append(extra[1])
    try:
        topo(E2); print('FAIL negative control not detected: %s <- %s' % extra); fails += 1
    except ValueError as e:
        print('PASS negative control %s <- %s detected (%s)' % (extra[0], extra[1], e))
print('%d checks failed' % fails)
sys.exit(1 if fails else 0)
