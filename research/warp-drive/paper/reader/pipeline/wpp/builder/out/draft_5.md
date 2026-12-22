## 5. Costs

CPU seconds are the process's (user + system, from `getrusage` of the child in `ev/cpurun.py`, or `time.process_time`
inside a job). Peak RSS is `ru_maxrss` of the child, and for the evaluator runs also the VmHWM that `ev/memguard.sh`
read every 15 s. Every job ran alone among my jobs, at nice 19 with one thread, beside the production run, the reference
solve and other builders (four cores, load about 7), so wall time is about twice CPU time and is given only for the
evaluator runs.

### 5.1 The evaluator runs (validation input, not part of the proved run)

| case | CPU (user + sys) | wall | peak RSS | nodes |
|---|---|---|---|---|
| (1, D_A) | 173.4 + 12.1 s | 1,023 s | 1,056 MB | 13,320 |
| (2, D_A) | 200.7 + 12.9 s | 1,118 s | 1,056 MB | 13,320 |
| (1, D*) | 216.4 + 3.4 s | 1,124 s | 1,846 MB (VmHWM 1,845) | 26,640 |
| (2, D*) | [[j4]] | | | |

### 5.2 The assembly at the evaluator's nodes (the validation jobs)

[[assembly table: per case, P1 CPU, products CPU, per node µs, job CPU and peak RSS]]

### 5.3 The provider, per cell and per build

[[store fit lean / full per case; per-request path per cell]]

### 5.4 The proved run's cost (S_F with WPP in the loop)

[[e2e pilot; projection = refinements × (a + 4b)]]
