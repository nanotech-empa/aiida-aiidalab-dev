# Sampling exercise checks

Use these checks to review the proposed method and prepare code for the student to execute. Static syntax checking does not establish convergence.

## Monte Carlo

Identify the sampled distribution, state variables, proposal and acceptance rule. For a Metropolis example, make the energy units and inverse temperature compatible and include the proposal ratio when the proposal is asymmetric. Separate equilibration from production and state what an average estimates. A fixed seed makes an example reproducible; it does not make a biased estimator valid.

Check limiting cases, acceptance statistics, normalization and sensitivity to step size. Account for correlated samples when reporting uncertainty; the number of stored trajectory points is not generally the number of independent observations. For a teaching comparison, keep the model and observable identical between analytic/reference and sampled estimates. Do not fabricate a sample mean, uncertainty or convergence plot before execution.

## Umbrella sampling

Define the collective variable, physical units, window centres, bias form and force constants. Keep the convention for factors such as one-half explicit. Inspect overlap, equilibration and correlation within windows before discussing a combined free-energy profile. A biased histogram is not directly the unbiased probability distribution.

Use the course's selected reweighting procedure (for example WHAM or MBAR), library and conventions. State temperature, the additive free-energy reference and the range actually supported by sampled data. Do not infer barrier accuracy from a smooth plot or hide empty/non-overlapping windows by interpolation. Keep independent-window uncertainties and sensitivity checks distinct from aesthetic smoothing.

Changing the physical model, ensemble, bias, potential or analysis estimator can change the exercise's scientific meaning. Explain such a change and resolve it with the instructor/student; do not introduce it as a cosmetic notebook correction.
