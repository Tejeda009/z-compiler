# Z benchmark results

Generated on `2026-11-30T15:12:28Z` from commit `d016c82` (`Merge pull request #249 from the-big-zed/benchmarks/results`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.109x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.092x |
| Z faster | 9 |
| C faster | 9 |
| Ties | 0 |
| Total C best | 3629.330 ms |
| Total Z best | 3555.404 ms |
| Highest C RSD | 30.65% (pi) |
| Highest Z RSD | 7.57% (hash) |

Run-to-run variance above 5%: `pi`, `hash`, `alloc_churn`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 0.999x | 1.000x |
| allocation | 1 | 2.090x | 2.058x |
| calls | 1 | 1.000x | 1.000x |
| compute | 7 | 1.039x | 1.000x |
| float | 1 | 1.000x | 1.000x |
| integer | 4 | 1.000x | 1.000x |
| memory | 1 | 1.438x | 1.437x |
| pointers | 1 | 0.811x | 0.811x |
| strings | 1 | 2.022x | 2.018x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 164.494 | 164.414 | +0.0% | 164.628 | 164.546 | 0.09% | 0.07% |
| collatz | compute | 264.733 | 264.861 | -0.0% | 264.999 | 264.980 | 0.04% | 0.03% |
| pi | compute | 63.918 | 63.936 | -0.0% | 64.130 | 64.089 | 30.65% | 0.23% |
| primes | compute | 214.424 | 214.258 | +0.1% | 214.540 | 214.531 | 0.06% | 0.08% |
| ackermann | compute | 64.109 | 64.119 | -0.0% | 64.292 | 64.293 | 0.14% | 0.15% |
| mandelbrot | compute | 114.285 | 114.203 | +0.1% | 114.428 | 114.467 | 0.09% | 0.11% |
| hash | compute | 214.421 | 164.409 | +23.3% | 214.531 | 214.485 | 0.04% | 7.57% |
| alias | alias | 214.250 | 214.447 | -0.1% | 214.478 | 214.579 | 0.06% | 0.07% |
| alloc_churn | allocation | 15.551 | 7.441 | +52.2% | 15.600 | 7.578 | 29.48% | 1.51% |
| string_concat | strings | 31.719 | 15.684 | +50.6% | 31.966 | 15.841 | 0.50% | 1.14% |
| fib | calls | 364.603 | 364.698 | -0.0% | 364.975 | 364.971 | 0.08% | 0.06% |
| collatz | integer | 264.829 | 264.889 | -0.0% | 265.001 | 264.964 | 0.04% | 0.04% |
| gcd_sum | integer | 365.163 | 365.226 | -0.0% | 365.280 | 365.296 | 0.02% | 0.03% |
| primes | integer | 214.696 | 214.704 | -0.0% | 214.815 | 214.813 | 0.04% | 0.04% |
| digit_sum | integer | 364.964 | 364.902 | +0.0% | 365.070 | 365.059 | 0.02% | 0.04% |
| monte_carlo | float | 314.488 | 314.468 | +0.0% | 314.716 | 314.642 | 0.07% | 0.06% |
| concat_chain | memory | 164.281 | 114.240 | +30.5% | 164.474 | 114.425 | 0.07% | 0.09% |
| ptr_accum | pointers | 214.403 | 264.504 | -23.4% | 214.564 | 264.638 | 0.06% | 0.04% |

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
| Kernel | 7.0.0-1018-aws |
| CPU | Intel(R) Xeon(R) 6975P-C |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | unavailable |
| Load average | [0.73, 0.46, 0.2] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
