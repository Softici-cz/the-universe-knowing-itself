# Two arrows, one expansion history

*The Universe Knowing Itself · Companion to [research note 26](26-arrow-of-time.md) · 16 December 2026*

Two branches of a time-symmetric model can give identical temperature and distance measurements at the same age since a bounce. Can we tell there were two? The calculations below separate an entropy measurement, a proposed geometry and a retrospective check of that geometry. Only the last uses astronomical data.

A [separate calculation of the remaining evidence](arrow-of-time-limits.md#3-a-finite-supply-of-future-evidence) asks whether an observer starting late in an expanding patch can still identify a directed current. It distinguishes a positive rate of entropy production from the information accessible to a future observer.

## Which part of the arrow was assumed?

In a flat FLRW metric take $a(-t)=a(t)$, $a_b=a(0)>0$, $\dot a(t)>0$ for $t>0$. Use $u=|t|$, $N=\ln(a/a_b)$, $h=dN/du$, $H=dN/dt$. A dot refers to the signed coordinate $t$ and a prime to $u$. In the two-gas model of note 26, put the same temperatures and the same outward heat law on both branches. Then $H$ and $\dot S$ are odd, and $H\dot S\ge0$. If there is no exchange, the entropy of the gases in a comoving volume stays constant even during expansion.

In a single increasing coordinate $t$, the exchange coefficient is $\mathrm{sgn}(t)\gamma(|t|)$. Ordinary forward relaxation imposed on the entire signed axis would give a different model. There is no continuous future-pointing timelike direction pointing outwards on both sides through the minimum. Equal gas temperatures alone do not explain a low gravitational entropy or the psychological arrow. The [open quantum system calculation by Guff, Shastry and Rocco](https://doi.org/10.1038/s41598-025-87323-x) and [two-sided statistical models](https://arxiv.org/abs/1602.05601) motivate the question. Neither establishes this cosmology.

Assume $a$ is smooth and $\alpha=\dot H(0)>0$. Then $h=\alpha u+O(u^3)$ and $N=\alpha u^2/2+O(u^4)$. From the temperature equations, $(T_1-T_2)/T_b=\alpha u^2/2+O(u^3)$. Integrating the heat source gives

| Outward conductance divided by one heat capacity | Leading term of $\Delta S/C_V$ |
| --- | --- |
| $\gamma=\gamma_0+O(u)$, $\gamma_0>0$ | $\gamma_0\alpha^2 u^5/20$ |
| $\gamma=\beta h$, $\beta>0$ | $\beta\alpha^3 u^6/24$ |

The first continuation is generally nonanalytic at zero. The second permits a smooth signed coefficient $\beta H$. Time symmetry alone selects neither exponent.

For $\gamma=\beta h$ with constant $\beta\ge0$, let $d=\sqrt{1+4\beta^2}$ and $y=dN/2$. Integrating $dq/dN=(1-q^2)/2-2\beta q$ gives

$$
q=\frac{\tanh y}{d+2\beta\tanh y},\qquad
\frac{\Delta S}{C_V}=2\ln\left(\cosh y+\frac{2\beta}{d}\sinh y\right)-2\beta N+\ln(1-q^2).
$$

At fixed $\beta$ the entire comparison law at a specified $N$ is independent of how fast the expansion occurred. An observer needs an independent clock to infer a rate. Where $P>1/2$ and $H\ne0$, the model predicts $d\ln[P/(1-P)]/dN\le1$. A reliable violation would falsify this heat law or its measurement assumptions.

### Unequal heat capacities

For constant $C_1,C_2$ put $c=C_1/(C_1+C_2)$ and $r=C_1T_1/(C_1T_1+C_2T_2)=cP/[cP+(1-c)(1-P)]$. Add the energy equations to obtain $d\ln(U_1+U_2)/dN=-(2-r)$. Substituting into the entropy change gives, for initially equal temperatures,

$$
\frac{\Delta S}{C_1+C_2}
=\int_0^L(r-c)\,dN-
\left[c\ln\frac{c}{r_L}+(1-c)\ln\frac{1-c}{1-r_L}\right].
$$

The bracket is a Bernoulli relative entropy. It is also the extra entropy per total heat capacity that final equilibration at fixed volume and energy would produce. The waiting-time score in [note 26](26-arrow-of-time.md) uses equal capacities.

## A geometry with a solvable limit

Start with $a(t)=a_b(1+t^2/t_b^2)^p$ for $p,t_b>0$. It gives $H=2pt/(t_b^2+t^2)$ and $\alpha=2p/t_b^2$. To include late acceleration compare this trial curve with a known effective solution for dust, vacuum and a negative stiff component ([Chavanis, equations 55 and 59](https://arxiv.org/pdf/1412.0743#page=7), [Stachowiak and Szydłowski](https://arxiv.org/abs/gr-qc/0610121)). Use $a_0=1$, positive $\Omega_m,\Omega_\Lambda$ and neglect radiation and the energy of the two test gases.

$$
\frac{H^2}{H_0^2}=\Omega_\Lambda+\Omega_m a^{-3}-B a^{-6},
\qquad \Omega_\Lambda=1-\Omega_m+B,\qquad B>0.
$$

In ordinary flat general relativity a smooth bounce requires $\dot H_b=-4\pi G(\rho+p)_b>0$ in units with light speed one. This violates the null energy condition. Here the negative density has pressure equal to its density. The model supplies no stable microscopic origin or perturbation analysis. See [Battefeld and Peter](https://arxiv.org/abs/1406.2790). Dropping the vacuum term gives $a^3=B/\Omega_m+(9/4)\Omega_m H_0^2t^2$, precisely the trial curve at $p=1/3$.

Set $H_\Lambda=H_0\sqrt{\Omega_\Lambda}$, $x=\Omega_\Lambda a^3/\Omega_m$, $\epsilon=B\Omega_\Lambda/\Omega_m^2$ and $d_b=\sqrt{1+4\epsilon}$. Then $\dot x^2=9 H_\Lambda^2(x^2+x-\epsilon)$ and

$$
x(t)=\frac{d_b\cosh(3H_\Lambda t)-1}{2},\qquad x_b=\frac{d_b-1}{2}.
$$

In the limit $\epsilon=0$ we recover [the two ages in note 05](05-does-humanity-already-have-enough-data.md#two-times-in-the-flat-model). That limit has $a_b=0$, so a thermal protocol starting at finite $a_b$ requires $\epsilon>0$.

### When does acceleration return?

$$
\frac{\ddot a}{aH_\Lambda^2}=1-\frac{1}{2x}+\frac{2\epsilon}{x^2},
\qquad x_\pm=\frac{1\pm\sqrt{1-32\epsilon}}4 .
$$

For $0<\epsilon<1/32$ the early accelerated phase ends at $x_-$, followed by deceleration until $x_+$. At equality with $1/32$ the roots coalesce without a sign change. Larger values eliminate deceleration. Matter and vacuum densities coincide at $x=1$ when reachable. With ages measured from the bounce,

$$
H_\Lambda u(x)=\frac13\,\mathrm{arcosh}\frac{1+2x}{d_b},
\qquad R=\frac{u(x_+)}{u(1)} .
$$

| Illustrative $\epsilon$ | $H_\Lambda u_{\mathrm{acc}}$ | $H_\Lambda u_{\mathrm{eq}}$ | $R$ |
| ---: | ---: | ---: | ---: |
| 0 | 0.438986 | 0.587582 | 0.747105 |
| 0.001 | 0.436660 | 0.586877 | 0.744041 |
| 0.01 | 0.413896 | 0.580640 | 0.712827 |
| 0.03 | 0.324318 | 0.567474 | 0.571512 |

We chose these values to illustrate the effect. At zero the waiting-game identities are $H_\Lambda u_{\mathrm{acc}}=2\sqrt3(\tau-\pi/4)/3$ and $H_\Lambda u_{\mathrm{eq}}=2\sqrt2(13-8\sigma)/45$. These ages change with $\epsilon$ while the games stay fixed. The same logarithms provide no independent prediction of $B$.

### Let the gases gravitate

Write $\rho_i=C_VT_i/V$ for their thermal energy densities, include rest masses in the dust and denote the positive magnitude of the negative contribution by $\rho_B\propto a^{-6}$. The closed equations for the outward rate are

$$
h^2=\frac{8\pi G}{3}(\rho_\Lambda+\rho_m-\rho_B+\rho_1+\rho_2),
\qquad
h'=-4\pi G\left(\rho_m-2\rho_B+\frac43\rho_1+\frac53\rho_2\right).
$$

Imposing $h_b=0$ gives $h'_b=4\pi G(2\rho_\Lambda+\rho_m+2\rho_1/3+\rho_2/3)_b>0$. Internal transfer changes the relative pressures and feeds back into the expansion. The entropy identity survives. The simple hyperbolic solution and the common fixed expansion for both histories need no longer hold.

[heat.py](../experiments/round-13/heat.py) integrates the two temperatures and the entropy source independently of the closed formula. Across 20 examples the maximum discrepancy from reconstruction using population probabilities was $1.38\times10^{-12}$. It also checks four capacity ratios. In the feedback example $8\pi G/3=a_b=T_b=1$, the initial densities $(\rho_\Lambda,\rho_m,\rho_B,\rho_1,\rho_2)$ are $(0.08,0.8,1,0.06,0.06)$ and $\beta=0.4$. The largest absolute Friedmann residual at 501 sampled times through $u=2$ was about $2.1\times10^{-13}$. These are numerical consistency checks.

## Where the background fails

We reused the 13 [DESI DR2 BAO measurements](https://arxiv.org/abs/2503.14738) and covariance from [note 05](05-does-humanity-already-have-enough-data.md). Here $h$ in $h r_d$ has its conventional meaning $H_0$ in units of 100 km/s/Mpc. These retrospective fits use no supernovae or CMB. They float the ruler scale, assuming flat geometry and negligible radiation over the measured range. No bit experiment was conducted on these data.

For $E=H/H_0$ on the expanding branch use $F_H=1/E(z)$, $F_M=\int_0^z dz'/E(z')$ and $F_V=(zF_M^2F_H)^{1/3}$. Select the corresponding component for each row. The predicted vector is $A F$, where $A=2997.92458/(h r_d/\mathrm{Mpc})$. Given the observed vector $y$ and inverse covariance $W$, minimize analytically over $A=(F^\mathsf{T}Wy)/(F^\mathsf{T}WF)$ clipped to the scale bounds, then numerically over shape.

| Background | Best shape found | $h r_d$ (Mpc) | $\chi^2$ |
| --- | --- | ---: | ---: |
| Flat dust and vacuum | $\Omega_m=0.297462$ | 101.540 | 10.2710 |
| Trial power curve | $p=0.456248$, $b\to0$ | 88.262 | 96.9655 |
| Dust, vacuum and bounce | $\Omega_m=0.303346$, $B=0.00015504$ | 101.243 | 10.1014 |

The trial has $n=1/p$, $b=a_b^n$ and $E^2=(1+z)^n[1-b(1+z)^n]/(1-b)$. Its logarithmic slope falls with redshift for $b>0$. For flat dust and positive vacuum that slope rises. The fit runs to the power-law boundary. After seeing the result we tried [the numerically close switching constant](constants/D.md) $p=\sigma$ at $b=0$. It still gives $\chi^2=96.9678$.

Adding a free bounce parameter reduces $\chi^2$ by just 0.1697. The fitted value also has a serious consequence.

$$
a_b^3=\frac{2B}{\Omega_m+\sqrt{\Omega_m^2+4B\Omega_\Lambda}},
\qquad z_b=a_b^{-1}-1\simeq11.51 .
$$

This branch cannot reach the usual last-scattering epoch near [redshift 1090](https://arxiv.org/pdf/1807.06209#page=16). A viable model must also produce its acoustic ruler. Add illustrative radiation $\Omega_r=9\times10^{-5}$ and preserve $E(0)=1$. Keeping $\Omega_m=0.297462$, just requiring $E^2\ge0$ at $v=1+z=1091$ gives

$$
B\le\frac{1+\Omega_m(v^3-1)+\Omega_r(v^4-1)}{v^6-1}
\simeq3.05\times10^{-10}.
$$

This caps the direct fractional shift in $H(2.33)$ relative to $B=0$ at $1.78\times10^{-8}$ with other inputs fixed and the closure relation enforced. It is a necessary algebraic condition for this extrapolation. We have not fitted recombination, nucleosynthesis or perturbations, calculated $r_d$, or resolved the Hubble tension.

**A calibration-free check.** For exact radial distances in the radiation-free model, put $X=(1+z)^3$, $Y=(D_H/r_d)^{-2}$. Then $Y=c_0+c_1X+c_2X^2$ with coefficients proportional to $(\Omega_\Lambda,\Omega_m,-B)$. Hence $\epsilon=-c_0c_2/c_1^2$. Three exact radial points fix the coefficients. A fourth can test the proposed shape. Inverting noisy distances can bias the answer, so the fits used the original ratios and covariance.

**Reproduction.** [background.py](../experiments/round-13/background.py) imports the original file checks from [bao_fit.py](../experiments/bao_fit.py). The search uses $0.01\le\Omega_m\le0.99$, $10\le h r_d/\mathrm{Mpc}\le1000$, $0.01\le n\le12$, and $b$ or $B$ from zero to 0.999999 times the positivity boundary at the largest redshift, 2.33. The output calls this last fraction $q$. Multiple starts were used for each extended model. A separate quadrature checks the distances at each solution. This exercise leaves the [frozen forecast in note 08](08-which-measurement-would-separate-the-models.md) unchanged.

Even exact distances on one branch cannot identify another branch if the two explanations agree on all observations available here. As in [note 16](16-memory-or-a-common-source.md), a causal claim would require a separately observable trace. We have identified no such trace.

[Note 26](26-arrow-of-time.md) · [Instructions and reference outputs](../experiments/README.md#round-13) · [Research index](README.md) · [CC BY-SA 4.0](../LICENSE)
