# The extended fluid

The expansion history follows [the same separately conserved smooth component X](../THEORY.md). Its homogeneous density obeys

$$
E^2(a)=E_{\rm std}^2(a)+\Omega_{X0}\,[g(a)-1],\quad
g(a)=\left(\frac{1+a_c^q}{a^q+a_c^q}\right)^{p/q},\quad
1+w_X(a)=\frac{p}{3[1+(a_c/a)^q]} .
$$

Here $a_c=1/(1+z_c)$ and $F$ denotes the maximum fractional density of X. The table supplied to CAMB combines X with the reduced cosmological constant. Thus $1+w=(1+w_X)\rho_X/(\rho_X+\rho_\Lambda)$ for the evolved fluid. The cosmological constant carries no independent perturbations. Its constant density leaves $c_a^2=p'/\rho'$ unchanged. In what follows $c=1$, $k$ is comoving in inverse Mpc, a prime denotes conformal time differentiation and $\mathcal H=a'/a$.

## Pressure and shear

Define a time transition $T$ near $a_s=r a_c$ and a scale transition $K$,

$$
T=\frac{1}{1+(a_s/a)^m},\quad K=\frac{k^2}{k^2+k_t^2},\qquad
s_i(a)=(1-T)u_i+T v_i,\quad i=L,H.
$$

We assign $(u_L,v_L,u_H,v_H)=(s_1,s_2,s_3,s_4)$, written as cs2, s2, s3, s4 in the tables. The rest-frame pressure closure and the source of scalar shear are

$$
s(a,k)=(c_s/c)^2=(1-K)s_L(a)+K s_H(a),\qquad
A(a,k)=\epsilon\,s(1-s).
$$

Equal endpoint pairs recover the time-only sound speed. Setting $\epsilon=0$ switches off shear. With all four endpoints in $[0,1]$ and $|\epsilon|\le 1$, $s^2\le s-A\le 2s-s^2$ and $0\le s+A/2\le 1$. These bounds follow from the directional parametrization in [Sabla and Caldwell, Eqs. 10–12](https://arxiv.org/abs/2202.08291). The coefficient $A$ controls the response. It is distinct from the dynamical shear $\sigma$. A scale-dependent closure can be nonlocal in space. The bounds on coefficients alone imply neither microscopic causality nor stability of every solution. In particular this interpolation and its sign-changing prior are our phenomenological assumptions.

In the CDM synchronous gauge, with trace $h_s$, curvature variable $\eta_s$, $\alpha=(h_s'+6\eta_s')/(2k^2)$ and velocity divergence $\theta$, evolve

$$
\begin{aligned}
c_a^2 &= w-\frac{w'}{3\mathcal H(1+w)},\\
\delta' &= -(1+w)(\theta+h_s'/2)-3\mathcal H(s-w)\delta
-9\mathcal H^2(1+w)(s-c_a^2)\theta/k^2,\\
\theta'&=-\mathcal H(1-3s)\theta
+k^2\left(\frac{s\delta}{1+w}-\sigma\right),\\
\sigma'&=-3\mathcal H(s-c_a^2)\sigma-A(\theta+k^2\alpha).
\end{aligned}
$$

The last equation generalizes shear model II with instantaneous coefficients. A different constitutive law could add memory or derivative terms and would require another fit. The metric term keeps the shear source gauge invariant. Substituting $Q=(1+w)\sigma$ cancels $w'$ identically,

$$
Q'=-3\mathcal H(s-w)Q-A(1+w)k(v+\sigma_{\rm metric}),\quad
v=\theta/k,\quad \sigma_{\rm metric}=k\alpha.
$$

## CAMB conventions and independent checks

The [patch](prepare_solver.py) evolves Q with zero initial shear alongside the usual adiabatic initial conditions. The Euler equation acquires $-kQ/(1+w)$ in the velocity variable. The original CAMB velocity cutoff near $|1+w|\le 10^{-6}$ remains in force. The metric shear is available in the main scalar derivative routine. In CAMB's conventions the extra stress source is $\frac32(8\pi G a^2\rho)Q$. The derivative of the unscaled stress includes both $Q'$ and $-3\mathcal H(1+w)Q$. The implementation adds both terms to the integrated Sachs–Wolfe calculation, includes shear in tight coupling and updates the Weyl source for lensing and transfer output. Only flat, scalar calculations as used here were tested. The optional symbolic CAMB variable for a constant dark energy sound speed still denotes the original input field. All reported $s(a,k)$ values are evaluated from the interpolation.

- [repeat.csv](repeat.csv) recalculates the four previous solutions after disabling both extensions. [switch.csv](switch.csv) changes the perturbation law at fixed background. The BAO vector and drag scale remain invariant.
- [gravity.csv](gravity.csv) compares the time derivative of the Weyl potential used by CAMB with the derivative of a cubic spline through the potential itself. The test spans conformal times 12–510 Mpc with 601 or 1201 samples, dropping five points at each end. It covers $k=0.005,0.02,0.08,0.2,0.4$ and both signs of shear. The largest relative L2 error is below 0.00074. This checks internal consistency of two calculation paths, not agreement with an independent Boltzmann code.
- At fixed background neither the sound speed of the photon–baryon fluid nor $r_d$ changes. In a refit, changes to the homogeneous parameters can move $r_d$ and $H_0$ together. We compute $S_8=\sigma_8\sqrt{\Omega_m/0.3}$ from linear transfer functions at each point. A smaller density factor need not imply weaker matter perturbations.
