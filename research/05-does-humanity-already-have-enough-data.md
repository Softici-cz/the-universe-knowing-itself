# Does Humanity Already Have Enough Data?

*The Universe Knowing Itself · Research note 05 · 14 December 2026 · Interim study*

In the [missing-bit experiment](04-the-mathematics-of-the-missing-bit.md), the answer depends on what the archive kept. Could a scientific archive contain a similarly overlooked clue about a law of nature?

We tried three tests. We asked whether changing the calculation could improve predictions, whether some questions require intervening in the system, and whether a different way of combining astronomical measurements could help distinguish two accounts of cosmic expansion.

**We found a clear benefit from changing the calculation in a constructed problem. We did not find evidence of a new physical law or a new constant in the astronomical data.**

## 1. When the relationship is in the pairing

Draw two independent uniform values $u,v$ between zero and one. Give the observer a separate monotone transformation of each, possibly reversing one scale. The goal is to predict whether $|u-v|<d$, with the threshold and transformations hidden. Think of two instruments that rank the same scale differently. A single instrument rarely gives enough information to tell whether two readings are close.

For each of 100 instances, the methods received 500 labelled training rows and 1,000 test inputs. Accuracy is the mean fraction of correct binary predictions across instances.

| Method | Accuracy |
| --- | ---: |
| Fit each source separately and add the log odds | 57.291% |
| Fit a single gradient-boosted model to both sources | 95.585% |
| Give the joint model four times as many iterations | 95.514% |
| Transform the features using a rule proposed by an AI agent, then fit logistic regression | 97.216% |
| Search 32 candidate expressions | 97.083% |
| Disrupt pairings within each outcome class as a control | 58.272% |

The difference between the first two methods was 38.294 percentage points. Part of that gap comes from the particular way we combined the separate predictions. It would be misleading to attribute the entire gap to a general advantage of joint processing.

The agent's advantage over the expression search was just 0.133 percentage points. A paired bootstrap over instances with 10,000 resamples gave a 95% interval from −0.167 to +0.450 points. There was no human comparison arm.

### What changed once we knew the shape of the problem?

After seeing the construction, we ranked each column across all 1,500 inputs, including the unlabelled test inputs. We tested both possible relative orientations and fitted a distance threshold using only the training labels. This reached **98.165%** on the same test rows. Knowing to search for a band is valuable prior information. This score measures how well that idea works once supplied.

## 2. Predicting an outcome and identifying its cause

A second synthetic experiment used two mechanisms with the same observational distribution. In one, changing the second input directly influences the outcome. In the other, the second input is a consequence of the outcome and the first input. We constructed the two mechanisms to match the joint distribution of the observed variables.

With equal prior odds, observational data alone give a 50% average chance of identifying the mechanism. In our finite sample the two mechanisms occurred 34 and 66 times. Always guessing the majority mechanism would therefore have scored 66% in hindsight.

An intervention on 20 units per instance helped a model selector identify the mechanism in **97 of 100 instances**. Its accuracy on individual outcomes rose much less, from 71.140% to 73.644%. A researcher trying to forecast the next observation might make a different investment from one trying to establish what causes it.

### Could we tell in advance which problem we faced?

This was our weakest result. A pilot tried to distinguish missing data, limited processing, a poorly framed question and chance. It used 100 synthetic cases of each kind. The original method scored 62.5% overall and detected just 2 of the 100 processing limitations. A revised version scored 65% overall and detected 10 of those 100. Both fell short of the planned 80% overall target.

The difficulty is practical. In a real scientific problem we usually lack an answer key telling us which ingredient is missing.

## 3. A retrospective check on cosmic expansion

Baryon acoustic oscillations (BAO) give us a characteristic scale with which to compare cosmic distances. We used the [DESI DR2 BAO measurements](https://arxiv.org/abs/2503.14738) and, in a second analysis, the [Pantheon+ supernova compilation](https://github.com/PantheonPlusSH0ES/DataRelease). We did not include cosmic microwave background data.

For a fixed dimensionless expansion history $E(z)=H(z)/H_0$ in a spatially flat model, the radial and transverse ratios are

$$
\frac{D_H(z)}{r_d}=\frac{c}{H_0r_d E(z)},\qquad
\frac{D_M(z)}{r_d}=\frac{c}{H_0r_d}\int_0^z\frac{dt}{E(t)}.
$$

Here $r_d$ is the sound horizon at the baryon drag epoch. Multiply $H_0$ by a positive factor and divide $r_d$ by that same factor. Both ratios stay the same. With this fixed shape and a free ruler length, the ratios alone cannot tell us the two scales separately. An external calibration adds information.

### Could we predict the distant measurements?

A check using all 13 BAO values and their covariance gave a flat ΛCDM best fit of $\Omega_m=0.29746$, $h r_d=101.540$ Mpc and $\chi^2=10.271$, where $h=H_0/(100\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$. We neglected radiation for this low-redshift calculation. The [baseline script](../experiments/bao_fit.py) repeats the fit from the pinned public files.

For a separate prediction test we set aside the two Lyman-alpha measurements at $z=2.33$ and fitted the other 11 BAO values. We repeated the procedure including 1,590 supernova entries with $z_{\mathrm{HD}}>0.01$. The score below is the difference in natural log predictive density for the two correlated measurements together, relative to flat ΛCDM. Higher is better.

| Alternative | BAO training data | BAO and supernova training data |
| --- | ---: | ---: |
| Evolving equation of state $w(a)=w_0+w_a(1-a)$ | −0.883 | −0.920 |
| Constant free $w$ | −1.796 | −0.605 |
| Smooth expansion model | −2.219 | −0.869 |

For each score we averaged the joint Gaussian measurement density over 4,000 stored model predictions before taking the logarithm. The evolving model fell short of our chosen absolute difference of 1 in both runs. The result depends on which observations are set aside and on the priors. Some participants already knew the two measured values. This was a **retrospective check**, and the two values give little power to distinguish models.

The fits used uniform priors on $\Omega_m$ from 0.01 to 0.99 and $h r_d$ from 10 to 1,000 Mpc. Where free, $w$ or $w_0$ ranged from −3 to 1. For the evolving model $w_a$ ranged from −3 to 2 with $w_0+w_a<0$. The smooth model used $E^2=1+[\Omega_m+\beta z/(1+z)][(1+z)^3-1]$ with $\beta$ between −1 and 1 and positive $E^2$ through $z=3$.

The original DESI paper also studies combinations with other observations, including the cosmic microwave background. Its results on those combinations address a different question from our two-value prediction check.

## 4. Which combination would be worth measuring?

After the retrospective check, we used **all** the BAO measurements together with Pantheon+ to compare predictions of the flat ΛCDM and evolving models. We considered four dimensionless quantities in this order.

| Quantity | Flat ΛCDM mean | Evolving model mean |
| --- | ---: | ---: |
| $D_H/r_d$ at 0.51 | 22.47769 | 22.35628 |
| $D_M/r_d$ at 0.51 | 13.29493 | 13.28983 |
| $D_H/r_d$ at 2.33 | 8.59127 | 8.67556 |
| $D_M/r_d$ at 2.33 | 38.81356 | 38.85005 |

Let $d$ be the difference between the two mean vectors and $C$ the sum of their forecast covariance matrices. For any linear combination with weights $w$, consider the distance between its predicted means divided by the combined width of the predictions. By Cauchy–Schwarz,

$$
\max_{w\ne0}\frac{\lvert w^\mathsf{T}d\rvert}{\sqrt{w^\mathsf{T}Cw}}
=\sqrt{d^\mathsf{T}C^{-1}d}.
$$

With zero additional measurement error the best individual ratio scores **1.131**. A combination proportional to $C^{-1}d$ scores **2.054**. Scaling its first coefficient to one gives weights $(1,-0.3563,0.3356,-0.5282)$. Correlations matter because some of the uncertainty cancels in a difference.

| Assumed independent error per future measurement | Best linear separation after reoptimizing |
| ---: | ---: |
| 0% | 2.054 |
| 0.1% | 1.680 |
| 0.5% | 0.952 |
| 1% | 0.643 |

We added the same diagonal measurement covariance to each model, using the indicated fraction of each ΛCDM mean as its standard error. These are illustrative assumptions. The score is a design criterion, **not an observed statistical significance**. The weights were chosen after seeing the model predictions. No independent measurement has tested them.

For a prospective test, choose the survey and its measurement covariance in advance, account for overlap with existing observations, freeze the weights and predictions, then evaluate the entire new vector. A single additional measurement could also be informative. Small expected separation does not make an extreme observation impossible.

**Follow-up.** [Note 08](08-which-measurement-would-separate-the-models.md) compares the original weights with weights chosen for each noise level and records a decision rule for new data.

## Two times in the flat model

*Analytic follow-up · 16 December 2026*

Does expansion start accelerating when matter and dark energy have equal densities? In the flat model used for the baseline fit, **acceleration starts earlier**, while the density of matter is still twice the vacuum density.

Assume pressureless matter and a positive cosmological constant, neglecting radiation. Set $a=1$ today and $t=0$ at the Big Bang. The present density parameters are positive and satisfy $\Omega_m+\Omega_\Lambda=1$. Write $H_\Lambda=H_0\sqrt{\Omega_\Lambda}$. The expanding solution of $H^2=(\dot a/a)^2=H_0^2(\Omega_m a^{-3}+\Omega_\Lambda)$ is

$$
a(t)=\left(\frac{\Omega_m}{\Omega_\Lambda}\right)^{1/3}
\sinh^{2/3}\left(\frac{3H_\Lambda t}{2}\right).
$$

Put $u=3H_\Lambda t/2$. Then $\rho_m/\rho_\Lambda=\Omega_m/(\Omega_\Lambda a^3)=1/\sinh^2 u$. Differentiating the expansion equation gives $\ddot a/a=H_\Lambda^2(1-\rho_m/(2\rho_\Lambda))$. Hence $\ddot a=0$ at $\sinh^2 u=1/2$, and the densities become equal at $\sinh u=1$. See [Adler and Overduin, equations (4)–(6)](https://arxiv.org/pdf/gr-qc/0501061#page=4).

$$
\begin{aligned}
t_{\mathrm{acc}} &=\frac{2}{3H_\Lambda}\mathrm{arsinh}(1/\sqrt2)
=\frac{\ln(2+\sqrt3)}{3H_\Lambda},\\
t_{\mathrm{eq}} &=\frac{2}{3H_\Lambda}\mathrm{arsinh}(1)
=\frac{2\ln(1+\sqrt2)}{3H_\Lambda}.
\end{aligned}
$$

The first line uses $((1+\sqrt3)/\sqrt2)^2=2+\sqrt3$. Taking the ratio cancels the time scale, giving $t_{\mathrm{acc}}/t_{\mathrm{eq}}\approx0.74710538$. Both times are ages measured from the Big Bang.

The same logarithms appear in the [waiting constant τ](constants/C.md) and the [switching constant σ](constants/D.md). Substitution gives

$$
H_\Lambda t_{\mathrm{acc}}=\frac{2\sqrt3}{3}\left(\tau-\frac{\pi}{4}\right),
\qquad H_\Lambda t_{\mathrm{eq}}=\frac{2\sqrt2}{45}(13-8\sigma).
$$

These identities follow from the assumed expansion law alone. They use no BAO measurements and supply no independent evidence for a connection between the games and cosmic expansion. [Check both ages by integrating the expansion equation](../experiments/physical_examples.py).

## What readers can reproduce

- The [forecast script](../experiments/forecast.py) recomputes every separation and weight from [the supplied means and covariances](../experiments/forecast-moments.json). These are project estimates obtained by reweighting 8,000 sampled parameter vectors per model with the two set-aside measurements.
- The [BAO fit](../experiments/bao_fit.py) uses the [public mean and covariance files](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2). The [experiment guide](../experiments/README.md) lists commands and dependencies.
- We checked the synthetic scores against the stored predictions and labels and recalculated the retrospective scores from the stored model predictions. The original agent sessions, synthetic test sets and posterior chains are outside this public set. The tables reporting those runs cannot be regenerated from this repository alone.

This study used AI agents sharing a model family. Different roles do not constitute independent scientific replication. The pilot and the post hoc calculations are exploratory. The question that remains is whether an investigator can discover a useful new observation rule **before** learning what separates the candidate models.

[Research index](README.md) · [Opening essay](../README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
