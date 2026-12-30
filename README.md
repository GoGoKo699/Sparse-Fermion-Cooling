# Cooling a chain with a few fixed sinks

**Two adjacent absorbers can outperform two evenly spaced ones.** On an open chain with uniform hopping, two well-placed sinks with the right common rate remove any single excitation with 90% probability in time of order $`N^{5/2}`$. Two absorbers at the quarter points can leave a standing wave untouched forever.

For m fixed sinks, the optimal time grows as $`N^{2+1/m}`$ for every fixed $`m\ge2`$. The rate is chosen once for the array and stays constant throughout the run.

| Sinks | Optimal time order | A common amplitude loss rate |
| ---: | ---: | ---: |
| 2 | N to the power 5/2 | N to the power −1/2 |
| 3 | N to the power 7/3 | N to the power −2/3 |
| 4 | N to the power 9/4 | N to the power −3/4 |

A wave with nearly zero amplitude on every sink favors stronger loss. A wave confined to a clean segment escapes more slowly if the sinks are too strong. Balancing both demands gives the rate. An explicit placement and a uniform frequency bound show that every initial single-particle state meets the resulting deadline.

The chain has N−1 sites between two fixed boundaries. The time unit is the inverse hopping strength.

## Explore the result

Read the [model and proof](science/result.md) or follow the [30 learning milestones](learning/README.md). Run `python3 verification/check.py` with NumPy and SciPy for the [finite checks](verification/check.py).

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Two losses reset the entire chain

Two adjacent vacuum sinks reset every fermionic input, including correlations with a reference, in optimal time of order N^(5/2) at fixed error. Counting large resolvent responses controls all occupied modes together.

[Derivation](science/two-sink-reset.md) · [Quantum-Single-Sink-Reset](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
