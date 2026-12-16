# Background and perturbations

We add an early fluid X to a flat cosmology with a cosmological constant. In units of today's critical density, let

$$
E^2(a)=E^2_{\rm std}(a)+\Omega_{X0}[g(a)-1],\qquad
g(a)=\left(\frac{1+a_c^q}{a^q+a_c^q}\right)^{p/q}.
$$

Here $E=H/H_0$, $a=1/(1+z)$ and $a_c=1/(1+z_c)$. The reference cosmology has the same $H_0$, ordinary densities, massive neutrinos and curvature. The subtraction conserves $E(1)=1$. Conservation yields $1+w_X=-\frac13 d\ln g/d\ln a=p/[3(1+(a_c/a)^q)]$. For $a\ll a_c$ the energy density of X is nearly constant. At late times it scales as $a^{-p}$. The fitted fraction is $F=\max_a[\Omega_{X0} g(a)/E^2(a)]$. The peak can differ from $a_c$. The Fortran fluid uses the effective background of X plus the reduced constant, so $1+w_{\rm eff}=(1+w_X)\rho_X/(\rho_X+\rho_\Lambda)$.

## Pressure closure

Define $s=(c_{s,X}/c)^2$. The sound speed is evaluated in the rest frame of the extra component. A bounded interpolation has the form

$$
s(a)=s_1+(s_2-s_1)\frac{(a/a_s)^m}{1+(a/a_s)^m},\qquad a_s=r a_c.
$$

At $a=a_s$ it is the average of the endpoints. Its slope with respect to $\ln a$ is $m(s_2-s_1)/4$ there. Equal endpoints define the nested constant-speed comparison. The model permits either direction without exceeding light speed or introducing a negative pressure-gradient coefficient. This prescription does not establish a stable microscopic Lagrangian.

Take $c=1$, conformal time, no anisotropic stress in X and synchronous gauge. For $w=w_{\rm eff}$, a prime denoting a conformal time derivative, $\mathcal H=aH$, velocity divergence $\theta$, and synchronous metric trace $h_s$, the non-adiabatic fluid equations are

$$
\begin{aligned}
c_a^2 &= w-\frac{w'}{3\mathcal H(1+w)},\\
\delta' &= -(1+w)(\theta+h_s'/2)
-3\mathcal H(s-w)\delta
-9\mathcal H^2(1+w)(s-c_a^2)\theta/k^2,\\
\theta' &=-\mathcal H(1-3s)\theta + k^2s\delta/(1+w).
\end{aligned}
$$

The CAMB equations use a velocity variable proportional to $\theta/k$ and their own metric convention. The perturbation closure is algebraic at each time. The $w'$ term belongs to the gauge transformation of the pressure perturbation. No independent $s'$ term appears. The implementation retains CAMB's handling of the $1+w\to 0$ limit. A homogeneous cosmological constant contributes neither momentum nor density perturbations.

## Why measure both scales?

The acoustic ruler is $r_d=\int_{z_d}^\infty c_{b\gamma}(z)\,dz/H(z)$ with the baryon–photon sound speed $c_{b\gamma}$. At fixed densities changing X's sound speed leaves the homogeneous ruler invariant. A larger early expansion rate can shorten it, allowing higher $H_0$ when fitting the observed angular scales. The independent pressure response changes gravitational potentials and the transfer function of the matter perturbations. It affects both CMB acoustic structure and late growth. The latter is summarized by

$$
\sigma_R^2=\int\frac{k^2dk}{2\pi^2}P_m(k,0)W^2(kR),\qquad
S_8=\sigma_{8h^{-1}{\rm Mpc}}\sqrt{\Omega_m/0.3}.
$$

Consequently a shift in $S_8$ can arise from changing the physical scale of the filter, the density factor, or the amplitude and shape of $P_m$. The solver recomputes all three. Check the columns Om and sig8 in the profile table before interpreting a lower $S_8$ as suppression of growth.

## Scope

This is a phenomenological generalization of the $p=6$ fluid discussed by [Sabla and Caldwell](https://arxiv.org/abs/2202.08291). Their paper also studies anisotropic stress, which is held at zero here. A scale-dependent sound speed, shear, couplings, and extra late-time structure physics would be different tests.
