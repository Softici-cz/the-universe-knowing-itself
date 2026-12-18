# Reproducing Block Order and Hyperbolic Volume

[Research Note 27](../../../research/27-block-order.md) · [English PDF](../../../research/block-order-en.pdf) · [České PDF](../../../research/block-order-cs.pdf) · [Český návod](README.cs.md) · [Issue 17](https://github.com/Softici-cz/the-universe-knowing-itself/issues/17)

All commands below run from this directory. Keep assertions enabled. Use a standard Python 3.12 installation for the quick checks. The complete reference run used Linux x86-64, Python 3.12.16 and GCC 14.2.

![Feasible volume densities and the minimum under independent sampling](curve-en.svg)

## A one-minute check

```sh
python3 check_constants.py
python3 short.py
python3 check_curve.py 0.5
python3 predict.py 11221122
python3 predict.py 11211222
```

The first three programs are also available as `make quick`. They check the elementary inequalities, the complete graph certificate and the deductions from the archived [28-block sums](bounds.txt). Regenerate those sums with `make full`.

The last two commands return outward-rounded bounds for twice the bundle volume divided by total block length. Supply a nonempty even number of symbols `1` and `2` as an argument or on standard input. The first interval uses only the counts of each symbol and the number of cyclic switches. The second intersects it with the local estimate of §2.

| Word | Doubles | Switches | Intersection |
|:--|--:|--:|--:|
| `11221122` | 4 | 4 | [1.875126083188, 1.875126083189] |
| `11211222` | 4 | 4 | [1.871704987811, 1.871791665139] |

For the sharp bounds, [short.py](short.py) reads 512 integers in units of $2^{-42}$ from [rule4.txt](rule4.txt), installs the four reference periods and checks all 4,096 directed edges. Expect 20 and 13 relaxation rounds, with six and four critical edges respectively. The final potential inequalities are checked directly. The way the starting table was found is immaterial to their validity.

## Full integer computation

Install GNU Make and G++ with GNU++20, OpenMP and signed 128-bit integer support. Allow 4 GB available memory and 0.6 GB of temporary storage. Adjust the thread count to the host.

```sh
export OMP_NUM_THREADS=8
make full
python3 check_curve.py 0.5 bounds.tmp
```

1. [refine.cpp](refine.cpp) proposes a radius-12 rule by averaging gradients. The candidate consists of two tables of $2^{24}$ integers. It can vary slightly across platforms.
2. [coefficients.py](coefficients.py) generates fixed-point coefficients using exact fractions. [certificate.cpp](certificate.cpp) checks the angles, gradient bound and local sums over $2^{28}$ windows. The build uses `-ftrapv` and arithmetic right shifts for signed integers. Only the proposal stage uses floating point to determine its output.
3. [check_curve.py](check_curve.py) processes the fresh sums using rational arithmetic. It checks all Bernstein second-difference bounds, endpoint signs, the minimum, the second crossing and the interval at $1/2$. For another probability pass a decimal or fraction, for example `python3 check_curve.py 7/8`.

In `bounds.txt` and `bounds.tmp` each row gives the number of doubles, number of windows, total layer count, sum of approximate volumes in units of $2^{-60}$ and upper sum of squared gradient components in units of $2^{-120}$. The postprocessor allows 60,000 units per layer in each direction and checks all multiplicities. [check_constants.py](check_constants.py) uses rational sine and cosine bounds to verify the auxiliary estimates.

| File | Reference SHA-256 |
|:--|:--|
| `rule4.txt` | `f77da2bf2e001f16dddfefb9f4bd692aa0a53944096bb0776839d9ff149cfc65` |
| `rule12.tmp` | `37cc562bbd6c411565cc9dbf41108f586e7f44815944ea6a0fd5deeb36503f4a` |
| `bounds.txt` | `22a2afa0830ca78a8b5c0c44bebfae407d79195f552637a598b593e1c44c9db5` |

The exact calculation encloses $D_\ast(1/2)$ between 1.857783175667 and 1.857783175674, fixing 11 decimal places on rounding. A different proposed table is acceptable if the fresh integer and rational checks pass.

## Numerical cross-checks

These require GCC with libquadmath and Python with mpmath 1.3.0. Use `make numeric` for a new run. To analyze the archived periodic data without compiling, use `python3 numeric.py` followed by `python3 inverse.py`.

| Files | Role |
|:--|:--|
| [check_small.py](check_small.py) · [small.txt](small.txt) | An independent dense Newton method with polylogarithms at 55-digit precision checks eight periods. The `make small` target also tests the compiled solver on all 4,096 words of length 12. |
| [volumes.cpp](volumes.cpp) · [cycles.txt](cycles.txt) | Optimize layer parameters in double precision and evaluate the objective in binary128. Periodic rows give length, double count and total volume with multiplicities. For odd lengths use half the doubled volume. |
| [numeric.py](numeric.py) · [results.txt](results.txt) | Apply Wynn acceleration, check the endpoints and recompute [curve.csv](curve.csv). All 1,001 estimates must lie within the rational enclosures. The interior grid uses length 24 and order 3. |
| [insertion.py](insertion.py) · [pencil.cpp](pencil.cpp) · [insertion.txt](insertion.txt) | Solve open chains at two boundary values for radii 6 through 9. Each archived row gives boundary, radius, probability, final pivot index, pivot magnitude and density. |

At $p=1/2$ the code checks agreement after rounding to 26 decimal places for the periodic pairs $(n,r)=(24,5),(25,5),(25,6)$ and the four open-chain runs at radii 8 and 9. Extrapolation order and compiler arithmetic can affect the final digits. Both procedures use the same layer solver. These tests are empirical.

## Inverse searches

The [22-digit OEIS query](https://oeis.org/search?q=1%2C8%2C5%2C7%2C7%2C8%2C3%2C1%2C7%2C5%2C6%2C6%2C8%2C9%2C4%2C6%2C6%2C1%2C4%2C0%2C9%2C2) returned no match on 18 December 2026. For [RIES](https://github.com/clsn/ries/blob/master/ries.c), obtain the external source and verify that its Git blob ID is `b49c86ac4cb80c8471acf0c426531fbdeac84479`.

```sh
git hash-object ries.c
gcc -O3 -DRIES_WANT_LDBL -o ries ries.c -lm
./ries -l5 1.85778317566894661409216933469
```

The run displayed 1.85778317566894661 and reported 21,512,381,526,174 equations. This is a limited search at machine precision. The last candidate differs from the numerical estimate by about $9.46\cdot10^{-14}$, inside the certified interval. [inverse.py](inverse.py) recalculates the discrepancy and runs bounded PSLQ tests with tolerance $10^{-21}$ and coefficient bound 500. The control recovers twice Catalan’s constant. The searches leave the arithmetic status open.

## Rebuilding the preprints

Use `make paper` in a complete checkout. [plot.py](plot.py) draws both figures from the grid using NumPy and Matplotlib. [typeset.py](typeset.py) converts the [English](../../../research/27-block-order.md) and [Czech](studie.md) manuscripts with Pandoc and XeLaTeX using [note.tex](note.tex). Install Noto Serif, Noto Sans and DejaVu Sans Mono. The target refreshes the SVG and PDF files. `make clean` removes only local builds and temporary files.
