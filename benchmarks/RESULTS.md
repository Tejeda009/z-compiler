# Z benchmark results

Generated on `2026-12-07T14:47:29Z` from commit `c23886b` (`Merge pull request #250 from the-big-zed/dependabot/maven/maven-minor-and-patch-71cfcb2172`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.293x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.342x |
| Z faster | 11 |
| C faster | 7 |
| Ties | 0 |
| Total C best | 3275.984 ms |
| Total Z best | 3003.355 ms |
| Highest C RSD | 29.13% (alloc_churn) |
| Highest Z RSD | 23.00% (concat_chain) |

Run-to-run variance above 5%: `hash`, `alias`, `alloc_churn`, `concat_chain`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 1.000x | 1.000x |
| allocation | 1 | 2.084x | 4.141x |
| calls | 1 | 1.000x | 1.000x |
| compute | 7 | 1.327x | 1.325x |
| float | 1 | 1.000x | 1.000x |
| integer | 4 | 1.000x | 1.000x |
| memory | 1 | 2.569x | 2.561x |
| pointers | 1 | 1.305x | 1.305x |
| strings | 1 | 2.024x | 2.012x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 164.333 | 164.246 | +0.1% | 164.405 | 164.417 | 0.02% | 0.04% |
| collatz | compute | 214.414 | 214.431 | -0.0% | 214.478 | 214.514 | 0.02% | 0.08% |
| pi | compute | 113.922 | 15.739 | +86.2% | 114.151 | 15.905 | 0.11% | 0.59% |
| primes | compute | 214.367 | 214.355 | +0.0% | 214.393 | 214.415 | 0.02% | 0.15% |
| ackermann | compute | 114.193 | 114.178 | +0.0% | 114.230 | 114.238 | 0.02% | 0.06% |
| mandelbrot | compute | 114.232 | 114.189 | +0.0% | 114.276 | 114.260 | 0.03% | 0.03% |
| hash | compute | 164.310 | 164.311 | -0.0% | 164.368 | 164.372 | 9.37% | 0.03% |
| alias | alias | 64.030 | 64.056 | -0.0% | 64.082 | 64.098 | 0.05% | 22.95% |
| alloc_churn | allocation | 15.514 | 7.445 | +52.0% | 31.639 | 7.640 | 29.13% | 1.55% |
| string_concat | strings | 31.701 | 15.659 | +50.6% | 31.801 | 15.805 | 0.26% | 0.51% |
| fib | calls | 364.722 | 364.749 | -0.0% | 364.816 | 364.802 | 0.01% | 0.02% |
| collatz | integer | 214.365 | 214.311 | +0.0% | 214.482 | 214.498 | 0.02% | 0.04% |
| gcd_sum | integer | 314.464 | 314.495 | -0.0% | 314.721 | 314.717 | 0.06% | 0.03% |
| primes | integer | 214.357 | 214.352 | +0.0% | 214.471 | 214.466 | 0.03% | 0.02% |
| digit_sum | integer | 314.400 | 314.412 | -0.0% | 314.540 | 314.522 | 0.03% | 0.03% |
| monte_carlo | float | 264.344 | 264.355 | -0.0% | 264.441 | 264.459 | 0.02% | 0.02% |
| concat_chain | memory | 163.914 | 63.799 | +61.1% | 164.195 | 64.116 | 0.11% | 23.00% |
| ptr_accum | pointers | 214.401 | 164.275 | +23.4% | 214.464 | 164.364 | 0.03% | 0.03% |

`best` is the fastest timed run and is the headline comparison. `median` and RSD show how stable the sample is.

## Method

- C flags: `-O3 -march=native -flto -funroll-loops -mtune=native -std=c17 -fno-builtin`.
- Z pipeline: `opt -O3 -mcpu=native; clang -O3 -flto -march=native -funroll-loops -mtune=native`.
- Warmup runs per binary: 2.
- Timed runs per binary: 10.
- Pinning: CPU 1.
- Statistics: best-of-N and median wall-clock time, plus relative standard deviation; interleaved execution.
- Correctness: both binaries must exit successfully and print the same result before timing.

## Environment

| Field | Value |
| --- | --- |
| OS | Ubuntu 26.04.1 LTS |
| Kernel | 7.0.0-1020-azure |
| CPU | AMD EPYC 9V45 96-Core Processor |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | unavailable |
| Load average | [0.85, 0.39, 0.14] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
