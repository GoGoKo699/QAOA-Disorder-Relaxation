# Exact relaxation of a pendant pair

[Model and conventions](model.md) · [Return to project overview](../README.md)

## Exact reduction

Consider two leaves $`a,b`$ with the same unique neighbor $`c`$. Write their positive edge weights as $`w_{a},w_{b}`$, their mean as $`\bar w=(w_{a}+w_{b})/2`$, and their difference as $`\delta=w_{a}-w_{b}`$. In standard, single-angle QAOA use

```math
H_C=Z_c(w_a Z_a+w_b Z_b)+H_R,\qquad H_M=X_a+X_b+\sum_{j\notin\{a,b\}}X_j.
```

Here $`H_{R}`$ is the sum of the remaining weighted ZZ interactions. In particular it acts trivially on the two leaves and commutes with $`Z_{c}`$. One layer applies the cost evolution at angle $`\gamma`$ followed by the mixer at angle $`\beta`$. The angles are redrawn independently for each layer and between cost and mixer. The cost-angle distribution is symmetric under sign reversal. The mixer angle is uniform on $`[-\pi,\pi]`$.

**The two-leaf ensemble marginal obeys an autonomous channel**, even when the leaves are correlated or entangled with every other qubit. Define

```math
\begin{aligned}
\mathcal C(\tau)&=\mathbb E_\gamma\!
\left[e^{-i\gamma(w_a Z_a+w_b Z_b)}\tau e^{i\gamma(w_a Z_a+w_b Z_b)}\right],\\
\mathcal M(\tau)&=\mathbb E_\beta\!
\left[e^{-i\beta(X_a+X_b)}\tau e^{i\beta(X_a+X_b)}\right].
\end{aligned}
```

If $`\rho_\ell`$ denotes the averaged full-system state after $`\ell`$ layers and $`\tau_\ell=\mathrm{Tr}_{R}(\rho_\ell)`$ its two-leaf reduced state, then

```math
\tau_{\ell+1}=\mathcal M\mathcal C(\tau_\ell).
```

**Proof.** In the two eigenspaces of $`Z_{c}`$ the pair cost pulse is respectively the local pair unitary with angle $`+\gamma`$ or $`-\gamma`$. The off-diagonal blocks between those eigenspaces vanish under the partial trace. Within each diagonal block, the remaining cost evolution acts only on the traced system; it therefore drops out of that partial trace. Each block of the reduced pair state is subnormalized. Averaging over a symmetric distribution of $`\gamma`$ produces the same channel $`\mathcal C`$ on both blocks, so their sum can be taken before applying that channel. The global mixer is a product of local X rotations. Its factor on the traced subsystem again disappears, leaving $`\mathcal M`$ on the pair. Independence of the current layer's angles from all previous angles allows the argument to be applied to the averaged input state. This does not require the parent or the surrounding system to be in a product state. It does require the two qubits to be leaves of the same parent and the same single angle to drive all weighted cost terms.

## A two-dimensional recurrence

Let

```math
u=\mathbb E\cos(2\delta\gamma),\qquad
v=\mathbb E\cos\bigl(2(w_a+w_b)\gamma\bigr),\qquad
A=\frac{u+v}{2},\quad B=\frac{u-v}{2}.
```

For the standard initial state $`|+\rangle^{\otimes n}`$, define $`x_\ell=\mathrm{Tr}(\tau_\ell X_{a} X_{b})`$ and $`y_\ell=\mathrm{Tr}(\tau_\ell Y_{a}Y_{b})=\mathrm{Tr}(\tau_\ell Z_{a}Z_{b})`$. The last equality holds initially and after every mixer average, which rotates both YZ planes by the same angle. Direct calculation gives the exact recurrence

```math
\begin{pmatrix}x_{\ell+1}\\ y_{\ell+1}\end{pmatrix}
=T(u,v)\begin{pmatrix}x_\ell\\y_\ell\end{pmatrix},
\qquad
T(u,v)=\begin{pmatrix}
A & B\\
B/2 &(A+1)/2
\end{pmatrix},
\qquad
\begin{pmatrix}x_0\\y_0\end{pmatrix}=\begin{pmatrix}1\\0\end{pmatrix}.
```

To see the entries, the cost rotation transforms an X expectation into a combination of X and Y, with cosine and sine factors at its own edge frequency. The XX and YY correlators consequently transform with cosine-cosine coefficient $`A`$ and sine-sine coefficient $`B`$; cross terms containing one sine average to zero by symmetry. The ZZ correlator is unchanged by cost evolution. The uniform mixer average leaves XX unchanged and replaces YY and ZZ by their arithmetic mean. The two product-to-sum identities for the cosine-cosine and sine-sine coefficients give $`u,v`$ above. No higher-weight correlator is needed.

For the singlet projector

```math
P=\frac{I-X_aX_b-Y_aY_b-Z_aZ_b}{4},
```

the mean observed singlet probability is therefore

```math
p_\ell=\mathrm{Tr}(\tau_\ell P)=\frac{1-s_\ell}{4},\qquad
s_\ell=x_\ell+2y_\ell.
```

As shown in [the global mixing comparison](mixing-separation.md), its group-Haar benchmark is $`1/4`$ for generic weighted connected graphs. Thus $`s_\ell/4`$ is a local witness of the discrepancy from that benchmark whenever $`s_\ell\geq0`$.

## Matching local relaxation bounds

Take Gaussian cost angles $`\gamma\sim\mathcal N(0,\sigma^2)`$, where $`\sigma\gt 0`$ is fixed independently of system size. The real characteristic function gives

```math
u=e^{-2\sigma^2\delta^2},\qquad v=e^{-2\sigma^2(w_a+w_b)^2},
\qquad
\eta=\mathbb E\sin^2(\delta\gamma)=\frac{1-u}{2}.
```

Since the weights are positive, $`0\lt v\leq u\leq1`$ and T has nonnegative entries. Starting at $`(1,0)`$, both correlators remain nonnegative. The weighted sum of their two rows is particularly simple:

```math
s_{\ell+1}=u x_\ell+(1+u)y_\ell
=s_\ell-2\eta(x_\ell+y_\ell).
```

Because $`s_\ell/2\leq x_\ell+y_\ell\leq s_\ell`$, iteration proves the two-sided bound

```math
\boxed{\quad
\frac{(1-2\eta)^\ell}{4}\leq\frac14-p_\ell
\leq\frac{(1-\eta)^\ell}{4}.
\quad}
```

For $`\delta\neq0`$, these imply both approach to the local benchmark and a lower bound on the speed of that approach. In particular, define $`L_\epsilon`$ as the first layer with $`1/4-p_\ell\leq\epsilon`$, where $`0\lt \epsilon\lt 1/4`$. Then

```math
\frac{\log(1/(4\epsilon))}{-\log(1-2\eta)}
\leq L_\epsilon\leq
\left\lceil\frac{\log(1/(4\epsilon))}{-\log(1-\eta)}\right\rceil .
```

At a fixed cost-angle scale and small nonzero gap this is a matching order $`\Theta(\delta^{-2}\log(1/(4\epsilon)))`$ in the local witness (with the usual integer rounding). If $`\delta=0`$, then $`u=1`$, $`s_\ell=1`$, and the singlet remains unpopulated forever.

The same recurrence applies to bounded cost angles. For $`\gamma`$ uniform on $`[-\pi,\pi]`$,

```math
u=\frac{\sin(2\pi\delta)}{2\pi\delta},\qquad
v=\frac{\sin(2\pi(w_a+w_b))}{2\pi(w_a+w_b)},
```

with the continuous value at zero. For $`w_{a},w_{b}\in[1,2]`$ and $`|\delta|\leq1/8`$, one has $`u\gt |v|`$ and $`u\gt 0`$, so both bounds hold unchanged. Its second moment is $`\sigma^2=\pi^2/3`$. The exact formulas concern these stated angle distributions; angles chosen adversarially, adapted to the state, or on a growing scale need not obey the same diffusion law.

## The slow-mode coefficient

The two-sided bounds locate the relaxation scale. The exact eigenvalue perturbation fixes its leading constant. Consider either of the angle distributions above, with $`w_{a},w_{b}\in[1,2]`$ and fixed nonzero $`\sigma`$. Keep the mean weight in this interval while taking the difference to zero. Then

```math
\eta=\sigma^2\delta^2+O(\delta^4).
```

At $`u=1`$ the eigenvalues of T are

```math
1,\qquad \frac{1+3v}{4}.
```

The eigenvalue one is simple, with right eigenvector $`(1,1)^\mathsf T`$ and left eigenvector $`(1,2)`$. The second eigenvalue is uniformly separated in magnitude from one as $`\bar w`$ varies in $`[1,2]`$: for Gaussian angles $`v\leq e^{-8\sigma^2}\lt 1`$ and for the uniform distribution $`|v|\leq 1/(4\pi)`$. The matrix is similar to a real symmetric matrix by conjugating with $`\mathrm{diag}(1,\sqrt 2)`$, so eigenprojections near this simple eigenvalue are smooth with uniform bounds on the compact mean-weight interval.

The derivative with respect to u, holding v fixed, is

```math
\partial_u T=\begin{pmatrix}1/2&1/2\\1/4&1/4\end{pmatrix},
\qquad
\left.\partial_u\lambda_+\right|_{u=1}
=\frac{(1,2)(\partial_u T)(1,1)^\mathsf T}{3}=\frac23.
```

Since $`\lambda_+(1,v)=1`$ independently of v, the Taylor expansion of the slow eigenvalue is

```math
\lambda_+=1-\frac43\eta+O(\eta^2).
```

The error is uniform over the same mean-weight interval. The coefficient of this eigenvalue in $`s_\ell`$ equals one at $`u=1`$, because the left eigenvector is precisely the row defining s and $`s_{0}=1`$. The coefficient stays $`1+O(\eta)`$ for small gaps. The other coefficient is bounded and its eigenvalue has modulus uniformly below one. Consequently, for any fixed $`t\geq 0`$,

```math
\lim_{\delta\to0}s_{\lfloor t/\delta^2\rfloor}
=e^{-4\sigma^2 t/3},\qquad
\lim_{\delta\to0}p_{\lfloor t/\delta^2\rfloor}
=\frac{1-e^{-4\sigma^2 t/3}}{4}.
```

For positive t this follows by raising the slow eigenvalue to $`\lfloor t/\delta^2\rfloor`$ and letting the fast mode vanish; at zero it follows from the initial state. The limits are uniform in the mean weight. This is the local diffusion scaling limit, not an assertion that the full-system moment channel has only these two eigenvalues.

Define the witness half-relaxation depth by $`L_{1/2}=\min\{\ell:p_\ell\geq1/8\}`$. Monotonicity from the recurrence, the strict decrease of the limiting s, and its unique crossing at one half imply

```math
\delta^2 L_{1/2}\longrightarrow
C_\sigma:=\frac{3\log 2}{4\sigma^2}.
```

In detail, for every fixed positive time offset on either side of $`C_\sigma`$ within the positive time axis, the corresponding limiting values of s lie strictly above and below one half, respectively. Uniform convergence evaluated at these two times brackets the rescaled crossing. Sending the offset to zero gives the claim.

## From random weights to random relaxation times

In the following examples, all edge weights are independent and uniform on $`[1,2]`$. Choose the leaf pair from the realized weights and evaluate its relaxation depth conditional on those weights; the time randomness in the circuit remains independent. The distribution statements below are over edge weights, not over individual circuit runs.

### A weighted star

A star with m leaves has $`m`$ independent weights. Set $`D_{m}=\min_{a\neq b}|w_{a}-w_{b}|`$. For $`0\leq h\leq1/(m-1)`$,

```math
\Pr(D_m>h)=\bigl(1-(m-1)h\bigr)^m.
```

Indeed the event requires every consecutive spacing in the ordered sample to exceed h. Subtracting $`(j-1)h`$ from the jth ordered weight maps its constant-density simplex onto a simplex in an interval shortened by $`(m-1)h`$. The volume ratio yields the formula. Thus $`m^2D_{m}`$ converges in distribution to a unit-rate exponential random variable E. By the uniform half-depth limit, applied to the closest pair, the following convergence is in distribution:

```math
\frac{L_{1/2}}{m^4}
\ \to\ \frac{C_\sigma}{E^2}.
```

This limit law follows by multiplying $`D_{m}^2 L_{1/2}`$, which converges in probability to $`C_\sigma`$, by $`(m^2D_{m})^{-2}`$, which converges in distribution to $`E^{-2}`$. The limiting distribution is nondegenerate: its median and other fixed nontrivial quantiles are finite and positive. Hence the local witness has typical order $`m^4`$ half-depth, rather than a depth concentrating around a deterministic multiple of $`m^4`$.

### Disjoint pendant pairs at bounded degree

The same mechanism persists without a high-degree hub. Connect r parent vertices along a bounded-degree backbone and attach two pendant leaves to each parent. If necessary one may connect each parent to its own backbone vertex rather than placing the parent on the backbone, keeping maximum degree three. The r leaf-pair gaps are independent because they involve disjoint edge weights.

For a single gap the survival probability at $`h\in[0,1]`$ is $`(1-h)^2`$. The minimum $`D_{r}`$ over these pairs therefore obeys

```math
\Pr(D_r>h)=(1-h)^{2r}.
```

It follows that $`2rD_{r}`$ converges in distribution to E. For the selected pair, the following convergence is in distribution.

```math
\frac{L_{1/2}}{(2r)^2}
\ \to\ \frac{C_\sigma}{E^2}.
```

Here r can be proportional to the number of qubits. The quadratic delay therefore survives even when each cost layer can be implemented at constant two-qubit gate depth using edge coloring. The star's quartic delay refers to alternating layers, not an unqualified physical clock time or to a hardware architecture with simultaneous conflicting two-qubit gates.

For either family, the ideal continuous-weight average of $`L_{1/2}`$ is in fact infinite: the gap density is positive arbitrarily close to zero, and the lower bound grows as a fixed positive multiple of the inverse squared gap in that neighborhood. Fixed-probability quantiles, rather than the disorder-averaged depth, are appropriate descriptions of the typical bottleneck. Finite precision, a minimum gap promise, or a cost-angle scale depending on the weights changes this conclusion.

## Scope of the result

The recurrence and its matching bounds are about a concrete two-qubit witness. They prove a lower bound on the global moment mixing time through that witness; they do **not** provide a matching upper bound on global design formation. They also do not equate slow singlet relaxation with the absence of a MaxCut loss barren plateau. [Energy moments](energy-moments.md) distinguish the two questions. The use of an ensemble-average reduced state does not require mixing in every sampled circuit. Experimental estimation would require repeated independently drawn circuits and measurements of the pair.

The local reduction explains why a large dynamical Lie algebra can coexist with very slow relaxation: controllability at arbitrarily large depth does not specify the time needed for a weakly broken local symmetry to equilibrate.

[Continue to the mixing obstruction](mixing-separation.md) · [Energy moments](energy-moments.md)
