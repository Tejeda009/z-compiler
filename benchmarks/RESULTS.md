# Z benchmark results

Generated on `2026-12-07T15:01:18Z` from commit `c23886b` (`Merge pull request #250 from the-big-zed/dependabot/maven/maven-minor-and-patch-71cfcb2172`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.101x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.101x |
| Z faster | 10 |
| C faster | 8 |
| Ties | 0 |
| Total C best | 3377.697 ms |
| Total Z best | 3303.395 ms |
| Highest C RSD | 13.51% (hash) |
| Highest Z RSD | 13.52% (hash) |

Run-to-run variance above 5%: `collatz`, `hash`, `collatz`, `digit_sum`, `monte_carlo`, `ptr_accum`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 1.000x | 1.000x |
| allocation | 1 | 2.065x | 2.063x |
| calls | 1 | 1.000x | 0.999x |
| compute | 7 | 1.000x | 1.000x |
| float | 1 | 1.001x | 1.000x |
| integer | 4 | 1.038x | 1.038x |
| memory | 1 | 1.440x | 1.437x |
| pointers | 1 | 0.810x | 0.811x |
| strings | 1 | 2.028x | 2.015x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 164.237 | 164.320 | -0.1% | 164.352 | 164.395 | 0.08% | 0.07% |
| collatz | compute | 214.257 | 214.365 | -0.1% | 214.536 | 214.683 | 10.56% | 11.00% |
| pi | compute | 63.889 | 63.901 | -0.0% | 63.966 | 63.957 | 0.09% | 0.08% |
| primes | compute | 214.322 | 214.375 | -0.0% | 214.536 | 214.635 | 0.06% | 0.07% |
| ackermann | compute | 64.048 | 64.088 | -0.1% | 64.142 | 64.174 | 0.09% | 0.11% |
| mandelbrot | compute | 114.202 | 114.188 | +0.0% | 114.299 | 114.286 | 0.09% | 0.06% |
| hash | compute | 164.316 | 164.188 | +0.1% | 164.472 | 164.450 | 13.51% | 13.52% |
| alias | alias | 214.477 | 214.454 | +0.0% | 214.629 | 214.661 | 0.05% | 0.06% |
| alloc_churn | allocation | 15.595 | 7.553 | +51.6% | 15.630 | 7.577 | 0.16% | 0.32% |
| string_concat | strings | 31.750 | 15.656 | +50.7% | 31.833 | 15.796 | 0.20% | 0.48% |
| fib | calls | 364.574 | 364.667 | -0.0% | 364.915 | 365.154 | 0.08% | 4.25% |
| collatz | integer | 214.459 | 214.470 | -0.0% | 214.792 | 214.712 | 10.53% | 9.40% |
| gcd_sum | integer | 364.682 | 314.618 | +13.7% | 365.188 | 315.015 | 4.30% | 4.98% |
| primes | integer | 214.552 | 214.458 | +0.0% | 214.696 | 214.675 | 0.05% | 0.06% |
| digit_sum | integer | 314.791 | 314.772 | +0.0% | 314.983 | 314.998 | 6.53% | 4.98% |
| monte_carlo | float | 264.677 | 264.538 | +0.1% | 264.812 | 264.834 | 0.04% | 5.87% |
| concat_chain | memory | 164.430 | 114.191 | +30.6% | 164.506 | 114.450 | 0.07% | 0.15% |
| ptr_accum | pointers | 214.440 | 264.594 | -23.4% | 214.830 | 264.793 | 9.42% | 0.07% |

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
| CPU | Intel(R) Xeon(R) 6973P-C |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | schedutil |
| Load average | [0.86, 0.39, 0.15] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
