# Z benchmark results

Generated on `2026-11-30T14:59:20Z` from commit `d016c82` (`Merge pull request #249 from the-big-zed/benchmarks/results`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.189x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.201x |
| Z faster | 12 |
| C faster | 6 |
| Ties | 0 |
| Total C best | 4330.286 ms |
| Total Z best | 4065.075 ms |
| Highest C RSD | 6.10% (concat_chain) |
| Highest Z RSD | 73.51% (alloc_churn) |

Run-to-run variance above 5%: `alloc_churn`, `concat_chain`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 1.000x | 1.000x |
| allocation | 1 | 2.018x | 2.006x |
| calls | 1 | 1.000x | 1.000x |
| compute | 7 | 1.056x | 1.056x |
| float | 1 | 1.000x | 1.000x |
| integer | 4 | 1.000x | 1.000x |
| memory | 1 | 1.879x | 2.315x |
| pointers | 1 | 1.000x | 1.000x |
| strings | 1 | 4.041x | 3.997x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 314.714 | 214.506 | +31.8% | 314.877 | 214.646 | 0.04% | 0.06% |
| collatz | compute | 264.669 | 264.691 | -0.0% | 264.845 | 264.810 | 0.03% | 0.02% |
| pi | compute | 114.204 | 64.130 | +43.8% | 114.384 | 64.284 | 0.09% | 0.15% |
| primes | compute | 264.767 | 264.803 | -0.0% | 264.909 | 264.904 | 0.04% | 0.03% |
| ackermann | compute | 64.052 | 114.199 | -78.3% | 64.240 | 114.337 | 0.18% | 0.11% |
| mandelbrot | compute | 114.302 | 114.312 | -0.0% | 114.380 | 114.397 | 0.04% | 0.05% |
| hash | compute | 214.462 | 214.499 | -0.0% | 214.667 | 214.592 | 0.05% | 0.05% |
| alias | alias | 114.321 | 114.276 | +0.0% | 114.397 | 114.421 | 0.08% | 0.09% |
| alloc_churn | allocation | 31.876 | 15.793 | +50.5% | 31.925 | 15.912 | 0.23% | 73.51% |
| string_concat | strings | 63.977 | 15.832 | +75.3% | 64.152 | 16.049 | 0.24% | 0.91% |
| fib | calls | 514.988 | 514.923 | +0.0% | 515.280 | 515.347 | 0.03% | 0.11% |
| collatz | integer | 264.676 | 264.669 | +0.0% | 264.818 | 264.764 | 0.03% | 0.04% |
| gcd_sum | integer | 365.044 | 364.962 | +0.0% | 365.142 | 365.140 | 0.02% | 0.03% |
| primes | integer | 264.625 | 264.656 | -0.0% | 264.733 | 264.754 | 0.03% | 0.04% |
| digit_sum | integer | 465.171 | 464.990 | +0.0% | 465.332 | 465.314 | 0.02% | 4.43% |
| monte_carlo | float | 314.717 | 314.576 | +0.0% | 315.024 | 314.998 | 0.04% | 0.05% |
| concat_chain | memory | 214.785 | 114.335 | +46.8% | 264.912 | 114.446 | 6.10% | 0.07% |
| ptr_accum | pointers | 364.935 | 364.923 | +0.0% | 365.048 | 365.114 | 0.03% | 0.03% |

`best` is the fastest timed run and is the headline comparison. `median` and RSD show how stable the sample is.

## Method

- C flags: `-O3 -march=native -flto -funroll-loops -mtune=native -std=c17 -fno-builtin`.
- Z pipeline: `opt -O3 -mcpu=native; clang -O3 -flto -march=native -funroll-loops -mtune=native`.
- Warmup runs per binary: 2.
- Timed runs per binary: 10.
- Pinning: CPU 0.
- Statistics: best-of-N and median wall-clock time, plus relative standard deviation; interleaved execution.
- Correctness: both binaries must exit successfully and print the same result before timing.

## Environment

| Field | Value |
| --- | --- |
| OS | Ubuntu 26.04.1 LTS |
| Kernel | 7.0.0-1020-azure |
| CPU | AMD EPYC 7763 64-Core Processor |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | unavailable |
| Load average | [1.04, 0.65, 0.28] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
