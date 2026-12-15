# Z benchmark results

Generated on `2026-12-14T20:30:54Z` from commit `f6a1f48` (`Merge pull request #252 from the-big-zed/dependabot/maven/maven-minor-and-patch-601db5ca44`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.211x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.210x |
| Z faster | 8 |
| C faster | 10 |
| Ties | 0 |
| Total C best | 3693.680 ms |
| Total Z best | 3503.296 ms |
| Highest C RSD | 35.19% (string_concat) |
| Highest Z RSD | 29.59% (string_concat) |

Run-to-run variance above 5%: `string_concat`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 1.000x | 1.000x |
| allocation | 1 | 4.217x | 4.158x |
| calls | 1 | 1.000x | 1.000x |
| compute | 7 | 1.086x | 1.086x |
| float | 1 | 0.841x | 0.841x |
| integer | 4 | 0.972x | 0.972x |
| memory | 1 | 1.878x | 1.877x |
| pointers | 1 | 1.467x | 1.467x |
| strings | 1 | 2.026x | 2.028x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 164.273 | 164.286 | -0.0% | 164.331 | 164.327 | 0.02% | 0.01% |
| collatz | compute | 264.469 | 264.480 | -0.0% | 264.575 | 264.562 | 0.02% | 0.01% |
| pi | compute | 114.117 | 64.028 | +43.9% | 114.159 | 64.093 | 0.03% | 0.06% |
| primes | compute | 214.363 | 214.400 | -0.0% | 214.425 | 214.476 | 0.01% | 0.02% |
| ackermann | compute | 64.030 | 64.024 | +0.0% | 64.076 | 64.060 | 0.07% | 0.07% |
| mandelbrot | compute | 114.123 | 114.127 | -0.0% | 114.177 | 114.191 | 0.02% | 0.03% |
| hash | compute | 214.352 | 214.357 | -0.0% | 214.398 | 214.394 | 0.01% | 0.02% |
| alias | alias | 63.986 | 63.997 | -0.0% | 64.009 | 64.025 | 0.02% | 0.02% |
| alloc_churn | allocation | 31.681 | 7.513 | +76.3% | 31.717 | 7.628 | 0.14% | 0.76% |
| string_concat | strings | 31.798 | 15.694 | +50.6% | 31.926 | 15.739 | 35.19% | 29.59% |
| fib | calls | 414.725 | 414.736 | -0.0% | 414.774 | 414.807 | 0.03% | 0.02% |
| collatz | integer | 264.484 | 264.493 | -0.0% | 264.577 | 264.568 | 0.02% | 0.02% |
| gcd_sum | integer | 314.646 | 314.629 | +0.0% | 314.681 | 314.676 | 0.01% | 0.02% |
| primes | integer | 214.372 | 214.358 | +0.0% | 214.443 | 214.464 | 0.02% | 0.02% |
| digit_sum | integer | 414.747 | 464.948 | -12.1% | 414.919 | 465.022 | 0.02% | 0.01% |
| monte_carlo | float | 264.521 | 314.642 | -18.9% | 264.556 | 314.679 | 0.01% | 0.01% |
| concat_chain | memory | 214.389 | 114.177 | +46.7% | 214.455 | 114.241 | 0.02% | 0.03% |
| ptr_accum | pointers | 314.604 | 214.408 | +31.8% | 314.663 | 214.436 | 0.01% | 0.01% |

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
| CPU | AMD EPYC 9V74 80-Core Processor |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | unavailable |
| Load average | [0.97, 0.43, 0.17] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
