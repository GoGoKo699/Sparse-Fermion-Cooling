# What determines the survival of one orbital?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with M. B. Plenio and P. L. Knight, [*The quantum jump approach to dissipative dynamics in quantum optics*](https://arxiv.org/pdf/quant-ph/9702007v1), §IV A and C.

For one particle a loss jump ends the trajectory. Hence the largest surviving norm of a damped hopping propagator is the worst survival probability after squaring. A mode with nodes near all sinks can survive despite strong local loss.

The first 8 steps establish the objects needed to ask **what determines the survival of one orbital?** The remaining 22 develop the argument for **can the same sink positions damp every mode?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Label the sites between the two Dirichlet boundaries.

**M02** · Normalize the clean standing waves and compute their energies.

**M03** · Derive the single-excitation drift from vacuum loss jumps.

**M04** · Distinguish amplitude loss from probability loss.

**M05** · Express worst survival as a squared operator norm.

**M06** · Integrate the exact loss identity along a trajectory.

**M07** · Track a clean mode in its own rotating frame.

**M08** · Use simultaneous pigeonholing on all sink phases.

## Can the same sink positions damp every mode?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Find a normalized standing wave with small sink norm.

**M10** · Turn its weak overlap change into a deadline lower bound.

**M11** · Locate the longest segment containing no absorber.

**M12** · Extend its fundamental Dirichlet mode by zero.

**M13** · Compute the boundary residual of this test vector.

**M14** · Derive the slowdown caused by strong static loss.

**M15** · Balance both lower bounds over the common rate.

**M16** · Choose a quadratic irrational as the anchor fraction.

**M17** · Prove a lower bound on its rational approximation error.

**M18** · Estimate the effect of rounding to a physical site.

**M19** · Add geometric offsets to cover high spatial frequencies.

**M20** · Verify uniform visibility at one sink for every clean mode.

**M21** · Relate a small forced residual to small sink amplitudes.

**M22** · Control the forcing in the sum of absolute values norm.

**M23** · Bound the trial energy using the numerical range.

**M24** · Solve the forced second-order difference equation.

**M25** · Use normalization to bound the principal sine amplitude.

**M26** · Quantize its frequency using the right boundary.

**M27** · Contradict near invisibility with the anchor and offset bound.

**M28** · Apply the frequency inequality to a sine-windowed orbit.

**M29** · Estimate survival from monotonicity and Plancherel’s identity.

**M30** · Compare optimized placements with an exact dark-mode example.

**Application.** Count the clean spectral gaps near large response peaks. Explain how the fourth moment avoids a dimension factor. [Check the argument](../science/two-sink-reset.md).

[Return to the result](../README.md)

## Two losses reset the entire chain

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§1.1.3, 2.2.2 and 3.3.1–3.3.3. Count the clean spectral gaps near large response peaks. Explain how the fourth moment avoids a dimension factor. Then follow the [joint argument](../science/two-sink-reset.md).
