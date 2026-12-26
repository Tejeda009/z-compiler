# Z benchmark results

Generated on `2026-12-26T11:01:00Z` from commit `a3ee20e` (`Merge pull request #261 from Tejeda009/changelog/update`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.211x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.210x |
| Z faster | 9 |
| C faster | 9 |
| Ties | 0 |
| Total C best | 3693.809 ms |
| Total Z best | 3503.380 ms |
| Highest C RSD | 28.99% (string_concat) |
| Highest Z RSD | 7.25% (ptr_accum) |

Run-to-run variance above 5%: `string_concat`, `ptr_accum`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 1.001x | 1.000x |
| allocation | 1 | 4.220x | 4.132x |
| calls | 1 | 1.000x | 1.000x |
| compute | 7 | 1.086x | 1.086x |
| float | 1 | 0.841x | 0.841x |
| integer | 4 | 0.972x | 0.972x |
| memory | 1 | 1.877x | 1.877x |
| pointers | 1 | 1.467x | 1.467x |
| strings | 1 | 2.033x | 2.027x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 164.257 | 164.285 | -0.0% | 164.338 | 164.314 | 0.03% | 0.04% |
| collatz | compute | 264.521 | 264.528 | -0.0% | 264.643 | 264.644 | 0.02% | 0.02% |
| pi | compute | 114.153 | 64.075 | +43.9% | 114.201 | 64.138 | 0.03% | 0.05% |
| primes | compute | 214.438 | 214.429 | +0.0% | 214.511 | 214.505 | 0.02% | 0.03% |
| ackermann | compute | 63.993 | 64.041 | -0.1% | 64.075 | 64.089 | 0.05% | 0.03% |
| mandelbrot | compute | 114.259 | 114.241 | +0.0% | 114.287 | 114.274 | 0.02% | 0.05% |
| hash | compute | 214.340 | 214.344 | -0.0% | 214.424 | 214.438 | 0.03% | 0.02% |
| alias | alias | 64.029 | 63.996 | +0.1% | 64.073 | 64.053 | 0.03% | 0.04% |
| alloc_churn | allocation | 31.686 | 7.509 | +76.3% | 31.763 | 7.688 | 0.18% | 1.24% |
| string_concat | strings | 31.714 | 15.602 | +50.8% | 31.784 | 15.682 | 28.99% | 0.27% |
| fib | calls | 414.763 | 414.728 | +0.0% | 414.867 | 414.808 | 0.04% | 0.02% |
| collatz | integer | 264.460 | 264.482 | -0.0% | 264.592 | 264.566 | 0.03% | 0.02% |
| gcd_sum | integer | 314.466 | 314.581 | -0.0% | 314.606 | 314.617 | 0.02% | 0.01% |
| primes | integer | 214.326 | 214.390 | -0.0% | 214.418 | 214.414 | 0.01% | 0.01% |
| digit_sum | integer | 414.773 | 464.831 | -12.1% | 414.801 | 464.866 | 0.02% | 3.38% |
| monte_carlo | float | 264.552 | 314.652 | -18.9% | 264.620 | 314.705 | 0.01% | 0.01% |
| concat_chain | memory | 214.422 | 114.227 | +46.7% | 214.503 | 114.299 | 0.02% | 0.03% |
| ptr_accum | pointers | 314.658 | 214.438 | +31.9% | 314.767 | 214.494 | 4.95% | 7.25% |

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
| Kernel | 7.0.0-1024-azure |
| CPU | AMD EPYC 9V74 80-Core Processor |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | unavailable |
| Load average | [1.02, 0.51, 0.2] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
