# One-round versus subquartic first-moment mixing

[Model and resources](model.md) · [Exact pair relaxation](pair-relaxation.md) · [Energy moments](energy-moments.md)

The dynamical Lie algebra identifies which infinitesimal controls are generated in principle. It does not determine how rapidly a particular distribution of native control layers approaches the corresponding Haar moments. A weighted star gives a sharp qualitative distinction: despite equality of the two generated Lie algebras, independent multi-angle rotations realize the group's first moment in one round, whereas standard randomized global-angle QAOA remains almost maximally distinguishable from that moment at every subquartic layer count, with probability tending to one over the weights. A constant-degree graph family exhibits a corresponding subquadratic obstruction.

## 1. The common Haar target

Write the cost and mixer Hamiltonians on a weighted connected graph as

```math
H_C=\sum_{uv\in E} w_{uv} Z_u Z_v,\qquad H_M=\sum_{v\in V} X_v.
```

The standard circuit applies one cost angle and one mixer angle per layer. The multi-angle circuit independently controls each generator $`Z_{u} Z_{v}`$ and $`X_{v}`$. Let $`G`$ be the compact closure of their common generated group whenever the standard and multi-angle dynamical Lie algebras agree. We use its Haar first-moment channel, not Haar measure on the whole Hilbert-space unitary group:

```math
\Phi_G(A)=\int_G U A U^\dagger\,dU.
```

For continuously and independently sampled weights on a connected graph with at least three vertices, the standard and multi-angle dynamical Lie algebras agree almost surely by [Mao, Yuan, Allcock and Zhang, arXiv:2512.24577, Theorems 1–2 and Lemma 9](https://arxiv.org/abs/2512.24577). The exponential-dimension conclusion from their Theorem 2 applies to the graph families below, which are neither paths nor cycles. The continuous one-parameter generators form connected generated subgroups; equality of their generated Lie algebras identifies the connected analytic subgroup and hence its compact closure. The algebra equality is inherited from that result, not established by a finite-depth calculation here.

The common commutant is particularly simple. Commuting with every $`X_{v}`$ requires the Pauli expansion of an operator to contain only strings of $`I`$ and $`X`$. Commuting also with $`Z_{u} Z_{v}`$ requires the $`X`$-inclusion bits at the endpoints of every edge to coincide. By connectivity, the only surviving strings are $`I`$ and $`X^{\otimes n}`$. Thus for the input $`\rho_{0}=|+\rangle\!\langle+|^{\otimes n}`$ the first-moment target is

```math
\rho_G=\Phi_G(\rho_0)=\frac{I+X^{\otimes n}}{2^n}.
```

The global $`X`$ parity is conserved by every generator. Consequently, replacing this target with $`I/2^n`$ would be incorrect. The Haar channel is the Hilbert–Schmidt orthogonal projection onto the common commutant; the formula above follows from the two surviving Pauli coefficients of $`\rho_{0}`$.

## 2. Multi-angle QAOA: an exact first moment in one round

For any Hermitian Pauli generator $`B`$ with $`B^2=I`$, averaging the rotation angle uniformly over $`[-\pi,\pi]`$ gives

```math
\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{-i\theta B}A e^{i\theta B}\,d\theta
=\frac{A+BAB}{2}.
```

This map is the orthogonal projection onto the commutant of $`B`$. For any Pauli generators $`B,C`$, their conjugation superoperators commute: even when $`BC=-CB`$, the sign disappears in conjugation. Therefore all these projections commute, and their product projects onto the intersection of the individual commutants.

Independently draw every cost-edge angle and every mixer-vertex angle uniformly on the stated interval. Independence permits composition of their individual averaged channels, so the averaged channel of **one complete multi-angle round** is exactly $`\Phi_{G}`$ for every input. Equivalently, the channel agrees with Haar on the first moment. This does not establish a unitary two-design or a second-moment equality.

A standard round uses two random angles; a multi-angle round uses $`n+|E|`$. This distinction in the supplied controls is essential. The separation concerns native layer count under the specified angle distributions, not an assertion that each layer has the same number of adjustable controls. Both graph families here have $`|E|=\Theta(n)`$, and either type of round can be written with $`\Theta(n)`$ Pauli rotations. The physical scheduling cost is discussed in [the model](model.md).

## 3. A finite star obstruction from one pair

Consider a star with center $`c`$ and $`m=n-1`$ leaves. Its cost is $`H_{C}=Z_{c}\sum_{j=1}^m w_{j}Z_{j}`$. For two distinct leaves $`a,b`$, let $`\delta=w_{a}-w_{b}`$ and let $`P`$ and $`Q`$ be the projectors onto the singlet and zero-magnetization triplet, respectively, on their two-qubit subsystem. Define

```math
A=\frac{Z_c(Z_a-Z_b)}{2},\qquad H_C=H_0+\delta A.
```

Here $`H_{0}`$ has equal coefficients on the two leaves and therefore commutes with $`P`$ and $`A`$. The global mixer commutes with $`P`$ because equal one-spin rotations preserve its singlet subspace. On the pair subspace spanned by singlet and zero-magnetization triplet, $`A`$ exchanges those states with the central factor $`Z_{c}`$; it annihilates the remaining two triplets.

Let each standard cost angle $`\gamma_{l}`$ be conditionally symmetric and independent of the circuit's prior random state given the weights, with a uniform bound $`\mathbb E\gamma_{l}^2\leq\sigma^2`$. No further mixer-angle assumption is needed for this obstruction, since every mixer fixes $`P`$. The cost adjoint averaged over the current angle is

```math
\mathbb E_{\gamma_l}[e^{i\gamma_l H_C}P e^{-i\gamma_l H_C}]
=(1-\eta_l)P+\eta_l Q,
\qquad
\eta_l=\mathbb E\sin^2(\delta\gamma_l)\leq\sigma^2\delta^2.
```

The interference term is odd in $`\gamma_{l}`$ and averages to zero. If $`p_{l}`$ is the singlet probability in the angle-averaged state after $`l`$ layers, the recursion implies $`p_{l}\leq (1-\eta_{l})p_{l-1}+\eta_{l}`$. Since $`p_{0}=0`$,

```math
p_L\leq 1-\prod_{l=1}^L(1-\eta_l)\leq L\sigma^2\delta^2.
```

The target $`\rho_{G}`$ assigns probability $`1/4`$ to the singlet of any leaf pair because at least the central qubit remains outside the pair and has $`\mathrm{Tr}(X_{c})=0`$. Let $`\bar\rho_{L}`$ be the angle-averaged state and write half trace distance as $`D_{L}=\frac12\|\bar\rho_{L}-\rho_{G}\|_{1}`$. The singlet measurement gives the finite bound

```math
D_L\geq \max\left\{0,\frac14-L\sigma^2\delta^2\right\}.
```

See [exact pair relaxation](pair-relaxation.md) for a matching relaxation scale for this local witness under the additional Gaussian cost-angle and uniform mixer assumptions. No matching upper bound on the global moment-mixing time follows from the local relaxation result.

### Closest-gap law

For iid weights uniform on $`[1,2]`$, let $`\delta_{\min}=\min_{i\lt j}|w_{i}-w_{j}|`$. The uniform order-statistic density on the ordered simplex is constant. Requiring each consecutive gap to exceed $`t`$ amounts to subtracting $`(j-1)t`$ from the $`j`$th increasing order statistic and rescaling the interval of length $`1-(m-1)t`$. For $`0\leq t\leq 1/(m-1)`$,

```math
\Pr(\delta_{\min}>t)=(1-(m-1)t)^m,
\qquad m^2\delta_{\min}\ \to\ \mathrm{Exp}(1).
```

The second limit is convergence in distribution.

For any fixed $`0\lt \alpha\lt 1`$, put $`z=\ln(1/\alpha)`$ and suppose $`m\gt z`$. With probability at least $`1-\alpha`$ over the weights, there is a pair of gap at most $`z/[m(m-1)]`$. In particular, for positive $`\sigma`$ the half trace distance is at least $`1/8`$ with this confidence whenever

```math
L\leq \frac{m^2(m-1)^2}{8\sigma^2 z^2}.
```

The confidence dependence is measurable: the scaled closest gap has a nondegenerate limiting distribution rather than concentrating at a fixed constant. If $`\sigma=0`$, every cost angle vanishes and the finite-depth obstruction is immediate.

## 4. Strong separation: trace distance tends to one

**Theorem (star).** Fix finite $`\sigma`$ independent of $`m`$. For every prescribed sequence $`L=L_{m}=o(m^4)`$, under the iid uniform edge weights and symmetric-angle assumptions above,

```math
\frac12\|\bar\rho_{L_m}-\rho_G\|_1\to1
\qquad (m\to\infty).
```

Here convergence is in probability over the weights; the circuit randomness is averaged at fixed weights first. This is stronger than finding a locally slow pair with constant distinguishing advantage.

**Proof.** Choose integers $`k=k_{m}\to\infty`$ sufficiently slowly that $`k=o(\sqrt m)`$ and $`k^3L/m^4\to0`$ (for example, the integer part of $`\min\{m^{1/4},(m^4/\max\{L,1\})^{1/4}\}`$ has these properties). Put $`h=4k/m^2`$. Let $`N_{h}`$ count unordered pairs with weight difference at most $`h`$. A pair is near with probability $`2h-h^2`$, hence

```math
\mathbb E N_h=\binom m2(2h-h^2)\sim 4k.
```

Disjoint pair indicators are independent. For indicators sharing one leaf, conditional on its weight, each other weight lies in an interval of length at most $`2h`$. The joint probability is at most $`4h^2`$. Consequently,

```math
\mathrm{Var}(N_h)=O(m^2h+m^3h^2)=O(k+k^2/m).
```

Chebyshev's inequality implies that $`N_{h}\geq k`$ with probability tending to one. The expected number of two distinct near-pair indicators sharing a leaf is $`O(m^3 h^2)=O(k^2/m)=o(1)`$, so with probability tending to one all near pairs are disjoint. Select any $`k`$ of these disjoint pairs as a function of the known weights.

Let $`P_{j}`$ be the corresponding singlet projectors (extended by identity on other qubits), and measure whether none of the selected pairs is a singlet. The effect for this event is the projection

```math
F=\prod_{j=1}^k(I-P_j).
```

The disjoint supports ensure the projections commute. No independence of the circuit state on the pairs is assumed: the operator union bound $`I-F\leq\sum_{j} P_{j}`$ gives

```math
\mathrm{Tr}(F\bar\rho_{L})\geq 1-kL\sigma^2h^2
=1-16\sigma^2 k^3L/m^4.
```

Under the target $`\rho_{G}`$, the untouched central qubit guarantees that every term involving $`X^{\otimes n}`$ has zero trace against $`F`$. The identity term assigns probability $`(3/4)^k`$ to the event, by multiplying the ranks of the pair triplet projectors. As this tends to zero, the two-outcome measurement establishes

```math
D_L\geq 1-16\sigma^2 k^3L/m^4-(3/4)^k\longrightarrow 1
```

on the high-probability weight event. Half trace distance cannot exceed one, completing the proof.

The witness can depend on the known weights, but not on the random circuit angles or their outcomes. The theorem bounds the distance from the averaged state to the group Haar first moment for a particular input; the channel deviation on that input already rules out a first-moment design approximation in any norm controlling this operational distinction.

## 5. The obstruction persists at bounded degree

The mechanism does not require a high-degree hub. Take a path of $`r`$ backbone vertices and attach two distinct pendant leaves to each backbone vertex. These $`r`$ designated pairs of sibling leaves are disjoint, and the graph has $`n=3r`$ vertices, maximum degree four, and a nontrivial branching structure for $`r\geq2`$. Give every edge an independent uniform weight in $`[1,2]`$. The common Lie-algebra and commutant conditions of Section 1 hold almost surely.

For each designated pair, the two leaves interact only with their common backbone vertex. All other cost terms commute with that pair's singlet projector and the same two-state exchange calculation applies, allowing arbitrary interactions between the backbone vertices. Let the two incident leaf-edge weights of pair $`j`$ differ by $`\delta_{j}`$. The magnitudes $`|\delta_{j}|`$ are iid and have distribution $`\Pr(|\delta_{j}|\leq h)=2h-h^2`$ for $`0\leq h\leq1`$.

**Theorem (bounded degree).** In probability over the weights, for every $`L=L_{r}=o(r^2)`$,

```math
\frac12\|\bar\rho_{L_r}-\rho_G\|_1\to1.
```

Indeed, choose $`k=k_{r}\to\infty`$ with $`k=o(r)`$ and $`k^3L/r^2\to0`$ (for example, the integer part of $`\min\{r^{1/4},(r^2/\max\{L,1\})^{1/4}\}`$), and let $`h=4k/r`$. The number of designated pairs of gap at most $`h`$ is binomial, with mean asymptotic to $`8k`$ and variance at most its mean. It is at least $`k`$ with probability tending to one. These pairs are disjoint by construction. Use the same no-singlet measurement as above. Every backbone vertex lies outside the selected pair supports, so its Haar probability remains $`(3/4)^k`$. This yields

```math
D_L\geq 1-16\sigma^2k^3L/r^2-(3/4)^k\longrightarrow1
```

on the high-probability event. Thus the obstruction gives a subquadratic separation in physical qubit count even when native pair gates can be scheduled at constant two-qubit depth per round: the backbone edges use two colors, and the two distinct pendant-edge sets use one color each. The one-round multi-angle first-moment identity remains exact on this graph family with $`\Theta(n)`$ independent controls.

## 6. Interpretation and limits

- The impossibility is quantitative in **native global-angle random layers with a uniform second-moment bound on cost angles**. Arbitrarily increasing cost-angle budgets, deterministic carefully selected controls, correlated cost-angle histories, or independently addressing each generator may change the mixing time. The latter is exactly what the one-round comparison exploits.
- Equality of the generated Lie algebras and their Haar limits gives no round-count upper bound. In the two graph families here, the first-moment separation occurs despite identical generic control algebras and persists with probability tending to one over the weight disorder in the stated subcritical regimes. The result does not prove a global matching upper bound at quartic or quadratic depth.
- Near-equal couplings produce slow symmetry-breaking diffusion under independent symmetric random cost angles. The explicit recurrence and energy-measurement consequences quantify this mechanism in [pair relaxation](pair-relaxation.md) and [energy moments](energy-moments.md).
- Existing dynamical-Lie-algebra gradient-variance and loss-variance results concern their own moment-mixing conditions, e.g. [Fontana et al., arXiv:2309.07902](https://arxiv.org/abs/2309.07902) and [Mao et al., arXiv:2512.24577](https://arxiv.org/abs/2512.24577). A failure of first-moment mixing precludes an accurate two-design in norms controlling that moment, but does **not** independently prove the absence of an actual finite-depth barren plateau for MaxCut. A specific observable could have Haar-like variance without the entire ensemble behaving like Haar.

[Return to the model](model.md)
