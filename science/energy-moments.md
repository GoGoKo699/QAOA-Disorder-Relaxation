# Energy-measurement moments

[Model and conventions](model.md) · [Exact pair relaxation](pair-relaxation.md) · [Mixing separation](mixing-separation.md)

The slow pair modes give a measurable consequence independent of the trace-distance test: the spread of energy outcomes under a random circuit. This section concerns a random draw of the circuit angles followed by a projective measurement of the cost Hamiltonian. It does not identify the variance of the variational objective over the angles with the variance of those measurement outcomes.

## 1. Exact finite-depth identity

Consider the star Hamiltonian $`H_{C}=Z_{c}\sum_{j=1}^m w_{j} Z_{j}`$ and the input $`|+\rangle^{\otimes(m+1)}`$. Fix all weights in $`[1,2]`$. At each layer draw the cost angle independently from the centered Gaussian with variance $`\sigma^2\gt 0`$ and the mixer angle independently and uniformly on $`[-\pi,\pi]`$, as in [the model](model.md). Write $`\rho_{L}`$ for the ensemble-averaged density operator after $`L`$ layers, and $`E_{L}`$ for the energy-measurement outcome drawn from it.

Conjugating the entire circuit by $`X_{c}`$ changes the sign of every cost angle without changing the mixer or the input. By symmetry of the joint angle law, $`X_{c}\rho_{L} X_{c}=\rho_{L}`$. Because $`X_{c} H_{C} X_{c}=-H_{C}`$, the unconditional mean energy is zero. Squaring the Hamiltonian gives

```math
H_C^2=\Big(\sum_{i=1}^m w_i^2\Big)I
       +2\sum_{i<j} w_iw_j Z_i Z_j .
```

For a leaf pair of weights $`w,w'`$, let $`y_{L}(w,w')`$ denote its ensemble $`ZZ`$ correlation. This is also its ensemble $`YY`$ correlation in the pair recurrence. Consequently,

```math
\begin{aligned}
\mathbb E[E_L]&=0,\\
\mathrm{Var}(E_L)&=\sum_i w_i^2+D_L,\\
D_L&=2\sum_{i<j}w_iw_j y_L(w_i,w_j)\ge 0.
\end{aligned}
```

The expectation here is over angles and measurement outcomes at **fixed** weights. The Haar first moment on the native group commutant, described in [Mixing separation](mixing-separation.md), gives zero for all the displayed distinct-leaf $`ZZ`$ expectations and for $`H_{C}`$. Its variance is therefore $`\sum_{i} w_{i}^2`$. Thus $`D_{L}`$ is the exact excess relative to the Haar energy-measurement variance. It vanishes at $`L=0`$; the results below concern large positive layer counts.

## 2. A uniform estimate on the pair correlation

Recall the two-component recurrence from [Exact pair relaxation](pair-relaxation.md). Define

```math
\delta=w-w',\qquad
v=e^{-2\sigma^2(w+w')^2},\qquad
u=e^{-2\sigma^2\delta^2},\qquad
a=\frac{u+v}{2},\quad b=\frac{u-v}{2}.
```

Then

```math
\binom{x_{L+1}}{y_{L+1}}=
T\binom{x_L}{y_L},\qquad
T=\begin{pmatrix}a&b\\b/2&(a+1)/2\end{pmatrix},\qquad
\binom{x_0}{y_0}=\binom{1}{0}.
```

All entries of $`T`$ are nonnegative because $`w,w'\gt 0`$ implies $`u\ge v`$. For $`s_{L}=x_{L}+2y_{L}`$,

```math
s_{L+1}=u x_L+(u+1)y_L\le \frac{1+u}{2}s_L.
```

In particular, uniformly for $`w,w'\in[1,2]`$ and $`L\ge0`$,

```math
0\le y_L(w,w')\le\frac12 e^{-c_\sigma L(w-w')^2},\qquad
c_\sigma=\frac{1-e^{-2\sigma^2}}2>0.
```

To see this, use $`s_{0}=1`$, $`y_{L}\le s_{L}/2`$, $`1-t\le e^{-t}`$, and concavity of $`1-e^{-2\sigma^2 z}`$ on $`0\le z\le1`$ to bound $`(1-u)/2\ge c_\sigma\delta^2`$. The estimate makes subsequent integrations uniform; it does not presume that only the single closest pair matters.

For the sharp asymptotic, let $`\lambda_+\gt \lambda_-`$ be the eigenvalues of $`T`$. The matrix is similar to a real symmetric matrix via $`\mathrm{diag}(1,\sqrt2)`$. The two eigenvalues are distinct throughout this weight range. At $`u=1`$ they are $`1`$ and $`(1+3v)/4`$. Since $`v\in[e^{-32\sigma^2},e^{-8\sigma^2}]`$, the gap is bounded away from zero at fixed $`\sigma`$. Perturbing $`u`$ near one, while treating $`v`$ as a parameter in this compact interval, gives

```math
\lambda_+=1-\frac43\sigma^2\delta^2+O_\sigma(\delta^4),
\qquad 0\le\lambda_-\le q_\sigma<1
```

for all sufficiently small $`|\delta|`$. This expansion is uniform: at $`u=1`$ the right and left eigenvectors for one are respectively $`(1,1)^T`$ and $`(1,2)`$, so the derivative of $`\lambda_+`$ with respect to $`u`$ is $`2/3`$. The formula $`u=1-2\sigma^2\delta^2+O_\sigma(\delta^4)`$ gives the displayed coefficient. A uniform spectral gap ensures bounded Taylor remainders.

Using the spectral projectors of a two-by-two matrix gives the exact expression

```math
y_L(w,w')=\frac{b/2}{\lambda_+-\lambda_-}
                 (\lambda_+^L-\lambda_-^L).
```

The prefactor is $`1/3+O_\sigma(\delta^2)`$ near coincidence, with a uniform remainder. For any fixed real $`t`$ and any $`w`$ in the interior of $`[1,2]`$, it follows that

```math
y_L\left(w,w+\frac{t}{\sqrt L}\right)
\longrightarrow \frac13\exp\left(-\frac43\sigma^2t^2\right)
\quad(L\to\infty).
```

The convergence is uniform in bounded $`t`$ and all admissible $`w`$ (where both weights remain in $`[1,2]`$), because $`L\delta^4=t^4/L`$ vanishes uniformly on bounded sets. This is the local relaxation profile used below.

## 3. Disorder average and typical instances

Now draw the weights independently and uniformly on $`[1,2]`$. Weight randomness is an additional average, taken **after** the ensemble measurement variance above has been computed.

**Theorem.** Fix $`\sigma\gt 0`$. For integers $`m\ge2`$, $`L\ge1`$, put $`D_{L}`$ as in Section 1. As $`m,L\to\infty`$,

```math
\frac{\mathbb E_w[D_L]}{m^2}
\sim \frac{7\sqrt{3\pi}}{18\sigma\sqrt L}.
```

In the joint regime $`L=o(m^4)`$, the same asymptotic holds in probability:

```math
\frac{\sqrt L}{m^2}D_L\xrightarrow{\mathrm{prob.}}
\frac{7\sqrt{3\pi}}{18\sigma}.
```

In particular this is not a statement about a fixed finite instance as $`L\to\infty`$, nor a claim at or above the quartic scale.

**Proof (mean).** Let $`W,W'`$ be independent uniform weights and let the symmetric nonnegative kernel be $`h_{L}(w,w')=ww'y_{L}(w,w')`$, with $`\theta_{L}=\mathbb E_{w}[h_{L}(W,W')]`$. By pair counting,

```math
\mathbb E_w[D_L]=m(m-1)\theta_L.
```

Changing variables $`w'=w+t/\sqrt L`$ gives

```math
\sqrt L\,\theta_L=\int_1^2\int_{\mathbb R}
\mathbf 1_{\{1\le w+t/\sqrt L\le2\}}
 h_L\left(w,w+\frac{t}{\sqrt L}\right)\,dt\,dw .
```

The integrand, interpreted as zero outside the weight interval, is bounded by $`2e^{-c_\sigma t^2}`$ from Section 2. It converges pointwise for interior $`w`$ to $`(w^2/3)e^{-4\sigma^2t^2/3}`$. Dominated convergence evaluates the mean constant:

```math
\begin{aligned}
\lim_{L\to\infty}\sqrt L\,\theta_L
&=\frac13\left(\int_1^2w^2\,dw\right)
 \left(\int_{\mathbb R}e^{-4\sigma^2t^2/3}\,dt\right)\\
&=\frac13\cdot\frac73\cdot\frac{\sqrt{3\pi}}{2\sigma}
=\frac{7\sqrt{3\pi}}{18\sigma}.
\end{aligned}
```

**Proof (concentration).** Define the normalized order-two U-statistic

```math
U_L=\frac{D_L}{m(m-1)}
=\binom{m}{2}^{-1}\sum_{i<j}h_L(w_i,w_j).
```

The same Gaussian bound, extended over the real line in each integration, yields constants depending only on $`\sigma`$ such that, for $`L\ge1`$,

```math
\sup_{w\in[1,2]}\mathbb E_w[h_L(w,W')]
\le\frac{C_\sigma}{\sqrt L},\qquad
\mathbb E_w[h_L(W,W')^2]\le\frac{C_\sigma}{\sqrt L}.
```

Disjoint index pairs are independent as random functions of the weights. For two distinct pairs that share an index, conditioning on the shared weight shows that their covariance is the variance of $`g_{L}(W)=\mathbb E[h_{L}(W,W')\mid W]`$, hence no greater than $`C_\sigma/L`$. In the variance expansion for $`U_{L}`$, each pair has one identical term, $`2(m-2)`$ distinct overlapping pairs, and all other covariances vanish. Thus

```math
\mathrm{Var}_w(U_L)
\le C_\sigma\left(\frac{1}{m(m-1)\sqrt L}+\frac{m-2}{m(m-1)L}\right).
```

The positive asymptotic constant above gives $`\theta_{L}\ge c'_{\sigma}/\sqrt L`$ for sufficiently large $`L`$. Consequently, uniformly in $`m\ge2`$ and sufficiently large $`L`$,

```math
\frac{\mathrm{Var}_w(U_L)}{\theta_L^2}
\le C'_{\sigma}\left(\frac{\sqrt L}{m^2}+\frac1m\right).
```

In particular, Chebyshev's inequality gives the finite-size relative tail bound

```math
\Pr_w\bigl(|U_L/\theta_L-1|\ge\eta\bigr)
\le\frac{C'_{\sigma}}{\eta^2}
 \left(\frac{\sqrt L}{m^2}+\frac1m\right),\qquad \eta>0.
```

The right-hand side tends to zero whenever $`m,L\to\infty`$ and $`L=o(m^4)`$. Multiplying by $`(1-1/m)\sqrt L\,\theta_{L}`$ proves the stated convergence. This argument does not assume independence of correlations for overlapping leaf pairs. It also does not require independence of quantum measurement outcomes within an instance. End of proof.

## 4. Interpretation and boundaries

The excess is generated by an $`L^{-1/2}`$ window of nearly equal weights: the number of unordered pairs in this window has scale $`m^2/\sqrt L`$, and their pair correlations remain of order one. The Gaussian kernel, not just the smallest spacing, determines the coefficient $`7\sqrt{3\pi}/(18\sigma)`$. The Haar energy variance itself is of order $`m`$; the excess changes this leading scale only when $`L=o(m^2)`$ in the large-$`L`$ regime. At larger subquartic $`L`$ the excess persists as a smaller additive term. The first-moment trace-distance separation and the energy-variance excess are distinct conclusions.

For clarity, if $`\boldsymbol\theta`$ denotes a random choice of all circuit angles and $`\rho(\boldsymbol\theta)`$ the resulting quantum state, the unconditional variance obeys the law of total variance:

```math
\mathrm{Var}(E_L)
=\mathbb E_{\boldsymbol\theta}\!\left[
\langle H_C^2\rangle_{\boldsymbol\theta}
-\langle H_C\rangle_{\boldsymbol\theta}^2\right]
+\mathrm{Var}_{\boldsymbol\theta}\!\left(\langle H_C\rangle_{\boldsymbol\theta}\right).
```

Our calculation controls their sum, not either contribution in isolation. It is not a theorem about gradient variance, barren plateaus, optimized objective values, or convergence of second moments of the random circuit unitary. The Haar comparison is with the same fixed-weight Hamiltonian and the native group, not a different random-Hamiltonian model.

[Return to the scientific account](../README.md)
