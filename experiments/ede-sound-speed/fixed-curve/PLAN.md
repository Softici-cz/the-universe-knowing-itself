# Fixed transition, a direct test of the amplitude

The supplied study tabulates four rounded parameter vectors. Its original source archive was not attached. This experiment builds a separate private CLASS 3.4.5.0 from the public source distribution and reuses the repository's verified public Planck and DESI data files. Run it independently of the adjacent CAMB studies. No earlier fitted coefficient other than the specified curve enters the X model.

1. Recompute the four vectors in [inputs.csv](inputs.csv) and swap the sound speed for a constant at fixed X parameters. Compare the distance-scale and density outputs as well as the likelihoods. Investigate rounding and lensing precision.
2. Hold the nonadiabatic background fixed in form. Profile the amplitude of the sound-speed change jointly with the X abundance and seven standard and nuisance parameters. Compare α = 0 with α = 1 and with a freely varying α, separately for D and D plus SH0ES (2022). Include both signs and the whole physical interval where both endpoints of the squared speed are between zero and one.
3. Examine the degeneracy of the peak fraction with α. Check whether the sign of the change can be identified, how much of the apparent gain survives refitting and whether the endpoint comparisons are numerically stable.
4. Interpret the difference in minima upon adding the local constraint as a tension diagnostic. Do not equate it with evidence of a discovery. The barotropic fluid, the nonadiabatic ansatz and the previous scale and stress extension are different models.

## Where the four coefficients occurred before

The [earlier time-only profile](../profiles.csv), row v_pair, is evaluated at H₀ = 73.50 and S₈ = 0.790. Its long-wavelength squared-speed formula has s₁ = 0.8706158780, s₁ − s₂ = 0.4266164305, a_s = 2.3212304489 / 20001 = 0.0001160557197 and m = 4.1972607281. All four round to the coefficients of the supplied curve. The previous density law used p = 5.70190, q = 0.600 and z_c = 20000. Here p = 4.332, q = 4.20 and z_c = 1/0.000116 − 1. This numerical match documents a prior appearance of the parameters. It does not establish how the other calculation chose them. Treat all comparisons involving overlapping Planck and DESI data as exploratory.
