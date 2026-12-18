# Separation for eight complete parameter boxes

Every pair of rules in different boxes below gives distinct invariants. This finite, computer-assisted statement covers 81,660 parameter tuples and 961,408,028 unordered cross-family pairs. It includes unsampled cases. It makes no claim about equality within one box or about parameters beyond these ranges.

| Box | Parameter order and inclusive ranges | Count |
|---|---|---:|
| B1 | `(a,b,c,d,e)`, primitive triple in 1–7, d in 2–5, e in 1–5 | 6,140 |
| E1 | `(p,q,r)`, 1 ≤ p < q ≤ 5, r in 1–3 | 30 |
| F1 | `(q,powers,weights)`, q in 2–5, three increasing powers in 1–8, primitive weights in 1–3 | 5,600 |
| A2 | `(u,v,w)`, distinct entries in 1–5, 2w ≠ u+v and w² ≠ uv | 50 |
| B2 | `(d,a,b,c)`, d in 4–9, 2 ≤ a ≤ d−2, b = a+1, a+2 ≤ c ≤ d | 56 |
| C2 | `(R0,R1,R2,R3)`, all ordered tables with the row and column conditions below | 68,376 |
| D2 | `(k1,k2,k3,k4,k5)`, arbitrary entries in 1–4 | 1,024 |
| E2 | `(r,b,u,d)`, r,b in 1–6, u in 2–5, d in 0–3, 2r ≤ b² | 384 |

The unique smallest absolute difference is E2 `(4,6,4,0)` minus B1 `(3,2,7,4,4)`. With \(Q=10^{32}\), its certified bounds are

\[
 \frac{18187644828614401363008001}{Q}
 \le \Delta \le
 \frac{18187644828614401363008003}{Q}.
\]

Every other cross-family pair differs by at least \(37989557802111218196951665/Q\).

## Reproduction and interpretation

Run `python3 box_gaps.py` with Python 3.11+ and python-flint 0.9.0. The script reads no case lists or computed values. It enumerates the boxes directly from the definitions, uses 100 decimal digits of Arb ball precision, and writes `box_gaps.json`. Its bounds, gaps and widths are integers in units of \(1/Q\). The computed individual enclosures have width at most one unit.

Each of the 28 entries in `by_pair` encloses the smallest gap between those two boxes. Its witness attains the stated upper bound or better. The field `other_pairs_lower` bounds all pairs in that entry except the witness from below. A witness is certified as the unique minimizer when this lower bound exceeds the upper endpoint. Some boxes have ties or differences too small to resolve at this scale. The global minimizer passes the strict test.

## Enclosures

The proof uses the defining recurrences and error bounds in the corresponding formal specifications.

- **B1.** At \(N=7\) solve for the zero of \(H(k)=(d-1)z_N+e z_N^3+k\). Its derivative is at least \(d^N\), since \(z_N'\ge(d^N-1)/(d-1)\). For any trial value, \(|H|/d^N\) bounds its distance from the finite root. Add \(2^{-2^N}/(d^N-1)\) to the upper endpoint. Floating-point bisection and Newton iterations only propose the trial value. The final residual is evaluated from scratch in Arb.
- **E1.** Take eight simultaneous steps. The remaining reserve bounds the possible increase in the excess share.
- **F1.** Set \(Y=2P-3W\). For \(0\le n\le76\), compute \(L\int_0^1 Y^n\,dx\) exactly by multiplying integer polynomials and weighting the coefficient of \(x^j\) by \(L/(j+1)\), where \(L=\operatorname{lcm}(1,\ldots,609)\). Combine the moments in the binomial series in \(Y/(3W)\). The absolute remainder is at most \(1/(2\cdot3^{76})\). Neither squarefreeness nor a degree or coprimality filter on the powers is needed.
- **A2.** Sum both sectors through merger size 20. With retained numerator \(L\), denominator \(D\) and omitted mass at most \(R=2\cdot 4^{21}2^{-210}\), use \([L/(D+R),(L+R)/(D+R)]\).
- **B2.** Bisect the 50-term offspring mean equation for 120 steps. Outside \(1/2\le u\le9/10\), the first two terms or the geometric majorant already determine the sign. Subtract \(90^8(9/10)^{1326}/(1-(9/10)^{52})\) from the lower endpoint to account for the infinite tail using the slope bound from the specification.
- **C2.** For each row select 0, 2, 2, 4 diagonal tokens respectively and enough off-diagonal tokens to give eight ordered child pairs. Each row uses all four child colors. Match the first two rows with the last two so each color occurs eight times in the first coordinate in total. Order symmetry gives the second-coordinate constraint. Keep every matching table. Compute the conditional class moments through height 6 using integers scaled by \(8^{(2^h-1)t}\) at height \(h\) and moment order \(t\). This scaling cancels the factor \(8^t\) in the moment recurrences. Subtract \(1/(4^{64}-1)\) from the height-6 density for the lower bound.
- **D2.** Use sites 0 through 16. For \(z>1\) every trailing block omitting site 0 has largest eigenvalue at most \(3/4\). Thus the continued-fraction denominators are positive and \(F_0'(z)\ge1\). A Newton proposal \(z\) encloses the finite eigenvalue within \(|F_0(z)|\). Evaluate \(2(1-1/\lambda)/F'_0(\lambda)\) over that interval and allow \(30\cdot 2^{-136}\) on either side.
- **E2.** Bisect the monotone root equation for 120 steps. When \(d=0\), multiply by \(1-p^u\) and use the exact polynomial. Otherwise keep 20 terms and subtract \(q^{1+N_{21}}/((1-q)(r+b))\) from the lower endpoint, where \(q=r/(r+b)\). The truncated root is at most \(q\) and the slope is at least \(r+b\).

## Exhaustive comparison

Sort all enclosures by lower endpoint. For a current interval \([l,u]\), an earlier interval \([a,b]\) of another family must have \(b<l\), which the script checks using the largest earlier right endpoint of that family. The gap then belongs to \([l-b,u-a]\). Keeping the two largest earlier right endpoints per family suffices to find the two smallest lower bounds per family pair, with multiplicity. Indeed every omitted interval has at least two retained competitors with no larger gap lower bound. Sorting and this scan cover all pairs without materializing their Cartesian products.

The last check uses only integers to recertify both winning intervals. For E2 it tests the signs of \((10p-4)(1-p^4)+p^5\). For B1 it uses eight steps with outward integer rounding on the grid \(1/(2^{256}Q)\). The lower trial has negative terminal sign. The upper trial still has positive sign after subtracting \(2^{-256}\), which exceeds the truncation correction at depth eight.
