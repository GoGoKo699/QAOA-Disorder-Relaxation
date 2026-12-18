# Interpretation and remaining questions

[Project overview](../README.md) · [Model](model.md) · [Mixing separation](mixing-separation.md)

## What the results establish

The standard and independently parametrized control families have the same generic dynamical Lie algebra on the graph families studied here. This is an external Lie-algebra classification, not a conclusion inferred from numerical Lie closure. The Haar first moment on that common group is determined by its commutant. Independent Pauli angle averages project onto this commutant exactly in one round.

The standard circuit has slow approximate exchange symmetries: two pendant leaves of nearly equal cost weight are nearly indistinguishable to a global pulse. Their singlet population cannot build rapidly from the symmetric input. With continuous iid disorder, the closest star-leaf gap is of order the inverse square of the number of leaves in distribution; many disjoint close pairs imply the stronger trace-distance statement. The corresponding bounded-degree tree has only linearly many independent pendant pairs, giving a different extreme-value scale. Under a fixed Gaussian cost distribution the exact pair channel determines a matching local relaxation scale.

The energy-measurement moment probes an aggregate of the pair correlations rather than just the closest pair. Its large-depth power law is an integral over a narrowing band of almost equal weights; the self-averaging range ends where the relevant number of close pairs ceases to grow.

## Limits

- No global upper bound matching the subquartic lower bound is established. Relaxation of individual pairs does not guarantee mixing of all operators.
- The independent-angle first-moment equality is not a second-moment result and does not yield a unitary two-design.
- The weighted graph families are special; neither a lower bound for typical dense graphs nor a generic finite-depth claim about all QAOA variants follows.
- The cost-angle moment bound matters. Size-dependent variance, correlated schedules with adaptive angles, or deterministic optimized controls need separate analysis.
- Energy-measurement variance includes measurement randomness and angle randomness. It is not the variance, over angles, of the expected cost or its gradient.
- A fixed-confidence quartic time lower bound does not mean there is a size-independent quartic constant with probability tending to one. The scaled closest gap has a nondegenerate limiting law.
- The finite verification is supporting evidence, not a proof of an asymptotic statement.

## Open questions

1. What is the global first-moment mixing time at fixed trace-distance tolerance under iid Gaussian cost angles and uniform mixers on the weighted star? In particular, does the nearest-pair time govern it in probability, or are there slower collective modes?
2. Which disorder distributions and graph families admit similarly quantitative obstructions based on approximate symmetries?
3. Can one interpolate between the two control formats with a limited number of independent angles, while retaining an efficient first-moment approach?
4. Can higher moment channels be analyzed without conflating the first-moment obstruction and variational landscape results?
