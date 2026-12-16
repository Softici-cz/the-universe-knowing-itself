# A candidate scale ratio for a delayed observation

16 December 2026 · [First plan](PLAN.md) · [First simulation](trials.json) · [Flight tests](flight.json)

This is a follow-up prompted by the calculation for three equally spaced observations of exponential relaxation. The initial experiments tested exponential signals with Gaussian and Laplace noise. The next calculation asks specifically whether a delay selects the same relative time scale in other models. We record the prediction before running the new numerical checks. It is an asymptotic statement about **detectability**, with the time scale varied between systems.

## Proposed relationship

For a fixed waiting time $w>0$, observe $Y(t)=\mu+A F(t/\tau)+\epsilon(t)$ at $w,w+\Delta,w+2\Delta$. Define $\tau$ by $F(0)=1$ and $F'(0)=-1$. The observer sees just the three values and takes the end with the larger absolute change as earlier. Neither $w$ nor $\tau$ is an input to the observer.

Let $U=\epsilon_0-\epsilon_2$ and $V=\epsilon_0-2\epsilon_1+\epsilon_2$. For a noise law unchanged by time reversal and simultaneous sign inversion, the joint density of $(U,V)$ is even separately in both coordinates. Write $a,b$ for the noiseless endpoint difference and second difference. The predicted advantage over guessing is half the probability mass of $[-|a|,|a|]\times[-|b|,|b|]$ with the sign of $ab$. Assume continuous noise, a finite positive density at the origin and the same noise law for every candidate $\tau$.

For $\Delta/w$ tending to zero with fixed nonzero signal and noise, the leading term depends on $z=w/\tau$ through $z^3[-F'(z)]F''(z)$. The expected unique maximizer for $F(z)=\exp(-z)$ and $F_p(z)=(1+z/p)^{-p}$ with $p>0$ is $z=3/2$, or $\tau/w=2/3$. Longer waiting can erase the signal in a fast system. A slow system can look locally linear. This calculation does not predict that observed biological time constants must equal two thirds of a wait.

## Checks fixed for the extension

- Use the exponential and $p=0.5,1,2,5$. Compare against the equal mixture of exponentials with rates 0.2 and 1.8, also normalized to unit initial slope. Test whether this last example breaks the ratio.
- Vary $\Delta/w$ over 1, 0.25, 0.1, 0.01, 0.001 at $|A|/\sigma=4$. Compare independent Gaussian, independent Laplace, independent uniform and stationary Gaussian noise with correlation $0.6^{|i-j|}$. Hold the discrete noise law fixed as $\Delta/w$ changes. Maximize the exact or numerically integrated excess probability and check convergence against the analytic leading term. Include actual gains as they approach zero. Use a numerical search on $0<z\le 20$.
- Independently check the rectangle identity by direct simulation with at least 100,000 clips per setting where gains are measurable. Include an asymmetric noise control. Use direct probability calculations for the small gains below Monte Carlo resolution.
- Report the effect of replacing initial-slope time by the time to fall to $1/e$ of the initial departure. A ratio that depends on the clock definition has limited universality.

## Diagnostics prompted by the astronaut results

The 19 previously selected RNA series all oriented the four in-flight visits correctly but only six did so after return. Compare the order effect with whole-column permutations, removal of a shared shift and contrasts against other features of similar abundance. Check the effect of unequal gaps with the nominal calendar as a separate, clock-informed sensitivity analysis. The initial results will remain unchanged. No data will be used to adjust the rule.
