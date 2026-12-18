# Model, conventions and resources

[Project overview](../README.md) · [Science index](README.md)

Let a finite connected simple graph $`(V,E)`$ have $`n=|V|`$ qubits, one at each vertex. The cost and mixer Hamiltonians are

```math
H_C=\sum_{ij\in E}w_{ij} Z_i Z_j,\qquad
H_M=\sum_{i\in V} X_i .
```

The edge weights are independent uniform random variables on $`[1,2]`$. Pauli operators have eigenvalues plus or minus one; no factor of one half is included in the angles. The standard initial state is the product of positive X eigenstates, and one standard round applies the cost evolution before the mixer:

```math
\rho_0=|+\rangle\!\langle+|^{\otimes n},\qquad
U_l=e^{-i\beta_l H_M}e^{-i\gamma_l H_C}.
```

Write the ensemble state at fixed weights as the average of the random circuit output, not the output of an averaged Hamiltonian.

```math
\bar\rho_L(w)=\mathbb E_{\beta,\gamma}
  [U_L\cdots U_1\rho_0 U_1^\dagger\cdots U_L^\dagger].
```

Two angle regimes are used.

- **Obstruction regime.** The current cost angle is conditionally symmetric and independent of the prior circuit state given fixed weights, and has second moment at most a finite size-independent constant $`\sigma^2`$. The mixer need not be uniform for the singlet obstruction.
- **Exact relaxation regime.** Each cost angle is independently Gaussian with mean zero and fixed variance $`\sigma^2\gt 0`$, and each mixer angle is independent uniform on $`[-\pi,\pi]`$. This fixes the pair recurrence and asymptotic coefficient. A bounded uniform cost distribution is also discussed in the [pair analysis](pair-relaxation.md).

The independent-angle comparator replaces the shared rotations with individually adjustable cost-edge and vertex-mixer rotations; all angles are mutually independent and uniform on $`[-\pi,\pi]`$. Angles multiply the unweighted Pauli generators in this comparator (equivalently, the cost-edge physical angle is divided by its known positive weight).

## Graph families

- A star with indefinitely growing number $`m=n-1`$ of leaves and center $`c`$.
- A bounded-degree tree of adjacent parents arranged along a path, each with two pendant leaves. With $`r`$ parents there are $`n=3r`$ vertices and maximum degree four. The pendant pairs are disjoint.

All random edge weights, including the parent-path weights, are iid. The slow pair formula depends only on the two edge weights to its common parent. The energy identity is specifically for a star.

## Target and order of averages

Let $`G`$ be the compact closure of the connected generated group. For either graph family, almost-sure equality of the standard and independent-angle Lie algebras follows from the result of Mao et al. cited in [related work](../references/RELATED_WORK.md). The common commutant is the span of the identity and the global X parity. The Haar first-moment state is

```math
\rho_G=\frac{I+X^{\otimes n}}{2^n}.
```

It is not the completely mixed state on the full Hilbert space. Define the half trace distance

```math
D(\rho,\tau)=\tfrac12\|\rho-\tau\|_1,
\qquad 0\le D(\rho,\tau)\le1.
```

The mixing theorem asks whether the angle-averaged state at fixed weights approaches this target. Its probabilistic statement concerns the subsequently drawn weights. In particular it is not a statement about an individual random pure trajectory. Annealed quantities explicitly average over weights; concentration results concern their quenched realization.

## Resources

A standard round uses two shared random controls. The independent-angle round uses $`n+|E|`$ independently random controls. In both cases the gate expansion requires $`n`$ X rotations and $`|E|`$ ZZ rotations per round. A star has $`m`$ ZZ rotations incident to its center, so an edge-disjoint two-qubit schedule needs at least $`m`$ cost steps in this direct implementation. The bounded-degree tree admits a constant number of edge colors and hence constant two-qubit scheduling depth per native round. Mixer rotations can run in parallel.

The comparison does not charge sampling precision, pulse durations, long-range routing, or arbitrary analog implementations as if they were identical. It is a native layer-count result under the stated angle restrictions, with control counts and direct gate scheduling reported separately.
