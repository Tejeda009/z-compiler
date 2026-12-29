# Z benchmark results

Generated on `2026-12-28T12:53:01Z` from commit `e77a5b2` (`Merge pull request #262 from Tejeda009/benchmarks/results`) on branch `main`.

Positive `Z vs C` means Z is faster. The headline uses the fastest run of each binary. The target is a geometric mean of at least 1.20x across the suite.

## Summary

| Metric | Value |
| --- | ---: |
| Cases | 18 |
| Geometric mean speedup (best) | 1.141x |
| Median case speedup (best) | 1.000x |
| Geometric mean speedup (median) | 1.140x |
| Z faster | 10 |
| C faster | 8 |
| Ties | 0 |
| Total C best | 4596.236 ms |
| Total Z best | 4455.816 ms |
| Highest C RSD | 35.33% (string_concat) |
| Highest Z RSD | 29.10% (string_concat) |

Run-to-run variance above 5%: `string_concat`. Treat those speedups as indicative and rerun on an idle machine.

## Categories

| Category | Cases | Geometric mean (best) | Geometric mean (median) |
| --- | ---: | ---: | ---: |
| alias | 1 | 1.000x | 1.000x |
| allocation | 1 | 4.213x | 4.179x |
| calls | 1 | 1.000x | 1.000x |
| compute | 7 | 0.949x | 0.949x |
| float | 1 | 1.000x | 1.000x |
| integer | 4 | 1.029x | 1.029x |
| memory | 1 | 1.878x | 1.877x |
| pointers | 1 | 0.863x | 0.863x |
| strings | 1 | 2.018x | 2.017x |

## Results

| Benchmark | Category | C best (ms) | Z best (ms) | Z vs C | C median (ms) | Z median (ms) | C RSD | Z RSD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| fibonacci | compute | 214.525 | 214.536 | -0.0% | 214.611 | 214.617 | 0.05% | 0.05% |
| collatz | compute | 314.617 | 314.671 | -0.0% | 314.842 | 314.843 | 0.04% | 0.03% |
| pi | compute | 114.271 | 114.263 | +0.0% | 114.381 | 114.355 | 0.08% | 0.04% |
| primes | compute | 264.650 | 264.614 | +0.0% | 264.788 | 264.808 | 0.03% | 0.04% |
| ackermann | compute | 64.069 | 114.236 | -78.3% | 64.156 | 114.283 | 0.14% | 0.08% |
| mandelbrot | compute | 114.216 | 114.229 | -0.0% | 114.248 | 114.288 | 0.02% | 0.06% |
| hash | compute | 264.518 | 214.412 | +18.9% | 264.569 | 214.439 | 0.02% | 0.02% |
| alias | alias | 314.589 | 314.593 | -0.0% | 314.757 | 314.680 | 0.07% | 0.02% |
| alloc_churn | allocation | 31.659 | 7.514 | +76.3% | 31.713 | 7.589 | 0.19% | 0.75% |
| string_concat | strings | 31.803 | 15.763 | +50.4% | 31.943 | 15.833 | 35.33% | 29.10% |
| fib | calls | 464.859 | 464.887 | -0.0% | 465.264 | 465.219 | 3.38% | 3.38% |
| collatz | integer | 314.821 | 314.752 | +0.0% | 314.909 | 314.957 | 0.06% | 0.05% |
| gcd_sum | integer | 464.791 | 464.815 | -0.0% | 464.872 | 464.941 | 0.01% | 0.02% |
| primes | integer | 264.484 | 264.435 | +0.0% | 264.547 | 264.542 | 0.04% | 0.04% |
| digit_sum | integer | 464.736 | 414.621 | +10.8% | 464.828 | 414.748 | 0.01% | 0.01% |
| monte_carlo | float | 364.632 | 364.612 | +0.0% | 364.671 | 364.672 | 0.02% | 0.03% |
| concat_chain | memory | 214.429 | 114.197 | +46.7% | 214.496 | 114.273 | 0.05% | 0.05% |
| ptr_accum | pointers | 314.567 | 364.666 | -15.9% | 314.620 | 364.710 | 0.05% | 0.01% |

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
| Kernel | 7.0.0-1024-azure |
| CPU | INTEL(R) XEON(R) PLATINUM 8573C |
| Cores | 4 |
| Affinity | [0, 1, 2, 3] |
| CPU governor | schedutil |
| Load average | [1.18, 0.58, 0.23] |
| Clang | Ubuntu clang version 22.1.2 (1ubuntu1) |
| opt | Ubuntu LLVM version 22.1.2 |
| Java | openjdk version "21.0.13.1" 2026-11-17 LTS |
| Working tree | clean |

## Reproduce

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
```
