# The optimal cooling time with finitely many equal sinks

A sparse set of absorbers faces two competing effects. Some standing wave nearly vanishes at all the sinks at once. Increasing the loss to compensate for this near invisibility makes it harder to leave a long clean segment of the chain. Both effects can be quantified in time, without identifying a single slow eigenvalue.

## Setting and theorem

Use the open path with sites $`1,\ldots,N-1`$ and Dirichlet endpoints 0 and N. The convention saves a shift in the sine formulas. The hopping matrix is

```math
(Hu)_j=u_{j-1}+u_{j+1},\qquad u_0=u_N=0.
```

For m different static sites let P project onto their coordinate vectors. Put the vacuum loss jump $`\sqrt{2\gamma}\,c_j`$ at each such site and nowhere else. There is no dephasing, injection or switching. The common amplitude loss rate $`\gamma\gt0`$ may be optimized as a function of N. For a single initial excitation any loss leaves vacuum, so the maximum probability of still having a particle after time T is

```math
\|S(T)\|^2,\qquad S(t)=\exp[(-iH-\gamma P)t].
```

Here the norm is the Euclidean operator norm. The supremum includes mixed single-particle inputs by linearity. Define the cooling time as the least T for which this probability is at most $`\epsilon`$, with infinite time allowed. For any fixed $`0\lt\epsilon\lt1`$ and fixed $`m\ge2`$, the optimum over positions and equal loss strength satisfies

```math
\boxed{\displaystyle
\inf_{P,\gamma}T_\epsilon(P,\gamma)
=\Theta_{m,\epsilon}\big(N^{\,2+1/m}\big).}
```

One achieving rate is $`\gamma=N^{-1+1/m}`$. The sites are specified below. In particular two optimally placed sinks permit a power of $`5/2`$ rather than three. Time is measured in inverse hopping units. The statement concerns single-particle removal. For two sinks the [full register analysis](two-sink-reset.md) also controls multiple excitations.

## Two lower bounds in real time

For $`u(t)=S(t)u(0)`$ with unit input,

```math
\frac{d}{dt}\|u(t)\|^2=-2\gamma\|Pu(t)\|^2,\qquad
\int_0^T\|Pu(t)\|^2\,dt\le\frac1{2\gamma}.
```

For any unit test vector $`\phi`$, choose it as the initial state and track $`e^{iEt}\langle\phi,u(t)\rangle`$. To reach the requested survival its change in absolute distance from the starting value one must be at least $`1-\sqrt\epsilon`$.

### A nearly invisible standing wave

Write the sink positions as $`s_1,\ldots,s_m`$. Take $`Q=\lfloor(N-1)^{1/m}\rfloor`$. The $`Q^m+1`$ vectors of fractional parts of $`l(s_1,\ldots,s_m)/N`$ for $`0\le l\le Q^m`$ fall into $`Q^m`$ equal subcubes. The difference j of two indices in one subcube, chosen positive, lies in $`[1,N-1]`$ and places every $`js_i/N`$ within $`1/Q`$ of an integer. The clean eigenvector

```math
\phi_l=\sqrt{2/N}\,\sin(\pi jl/N),\qquad E=2\cos(\pi j/N)
```

has $`\|P\phi\|\le C_m N^{-1/2-1/m}`$. The derivative of the rotating overlap is bounded in modulus by $`\gamma\|P\phi\|\|Pu(t)\|`$. Integration and Cauchy–Schwarz give

```math
1-\sqrt\epsilon\le\sqrt{\gamma T/2}\,\|P\phi\|,\qquad
T\ge c_{m,\epsilon} N^{1+2/m}/\gamma .
```

Exact nodes would leave a dark mode forever.

### A clean segment protected by strong loss

The longest run of sites free of sinks has length $`L\ge(N-1-m)/(m+1)`$. Take its normalized fundamental sine with zero continuation, with $`E=2\cos(\pi/(L+1))`$. Now $`P\phi=0`$ and $`(H-E)\phi`$ is supported only at bordering sinks. Each nonzero entry has magnitude $`\sqrt{2/(L+1)}\sin(\pi/(L+1))`$, so its norm is $`O_m(N^{-3/2})`$. This time the derivative is bounded by $`\|(H-E)\phi\|\|Pu(t)\|`$. Thus

```math
1-\sqrt\epsilon\le\sqrt{T/(2\gamma)}\,\|(H-E)\phi\|,
\qquad T\ge c'_{m,\epsilon}\gamma N^3.
```

Taking the geometric mean gives the universal lower bound. It also shows that a common rate independent of N cannot realize the improved exponent.

## An explicit placement for all sufficiently large sizes

Let

```math
\alpha=(3-\sqrt5)/2,\qquad a=\mathrm{round}(\alpha N),\qquad
M=\lfloor N^{1/m}\rfloor .
```

Use the anchor site a and the $`m-1`$ additional sites $`a+M^s`$ for $`s=0,\ldots,m-2`$. They are distinct and interior for large N. In particular m equal to two uses adjacent sites. For all integers $`1\le j\le N/2`$ these locations satisfy

**Bound (1)**

```math
\max_{l\ \mathrm{sink}}|\sin(\pi jl/N)|
\ge c_m\max\{1/j,N^{-1/m}\}.
```

To see this, denote distance to the nearest integer by $`\|\cdot\|_{\mathbb Z}`$. The quadratic equation $`\alpha^2-3\alpha+1=0`$ implies $`\|j\alpha\|_{\mathbb Z}\ge c/j`$. For the nearest fraction p/j, its nonzero polynomial value has magnitude at least $`1/j^2`$, and the factor measuring distance from the other root is bounded. Rounding the anchor loses at most $`j/(2N)`$. For $`j\le c_0 N^{1/m}`$ with small fixed $`c_0`$, this leaves at least $`c/(2j)`$ because $`m\ge2`$.

For larger j, one of $`jM^s/N`$ lies between $`c_1/M`$ and $`1/2`$ for a small constant $`c_1`$ depending on m. Indeed the last candidate is at least $`c_0 2^{-(m-1)}/M`$ for large N. The first candidate reaching $`c_1/M`$ either starts below or at one half or has just been multiplied by M from below $`c_1/M`$. The triangle inequality for distance modulo one now gives at least $`c_1/(2M)`$ at the anchor or corresponding offset. Use $`|\sin(\pi x)|\ge2\|x\|_{\mathbb Z}`$ to get (1). Reflection gives the analogous estimate at the other edge of the band.

## Uniform control at every real frequency

Nonorthogonal decay modes can make an eigenvalue estimate alone misleading. Put $`\gamma=N^{-1+1/m}`$. We prove the uniform inequality

**Bound (2)**

```math
\|(H-E-i\gamma P)u\|\ge c_m N^{-2-1/m}\|u\|
\quad(E\in\mathbb R).
```

Suppose it fails along a sequence of growing sizes. There are real E and unit u with residual $`r=(H-E-i\gamma P)u`$ satisfying $`\|r\|=o(N^{-2-1/m})`$. The imaginary part of its inner product with u gives

```math
\gamma\|Pu\|^2\le\|r\|,\qquad \|Pu\|=o(N^{-1/2-1/m}).
```

The real part puts E within $`o(N^{-2-1/m})`$ of the clean spectral interval $`[-2\cos(\pi/N),2\cos(\pi/N)]`$. This interval stays a distance of order $`N^{-2}`$ from the endpoints of $`[-2,2]`$. Write $`E=2\cos\theta`$ and $`z=N\min(\theta,\pi-\theta)/\pi`$. Then $`1-o(1)\le z\le N/2`$ and $`\sin\theta\ge2z/N`$.

The forcing $`g=(H-E)u=r+i\gamma Pu`$ satisfies

```math
\|g\|_1\le\sqrt N\|r\|+\gamma\sqrt m\|Pu\|=o(N^{-3/2}).
```

The second-order recurrence starting at the zero boundary is exact through site N,

```math
u_l=A\sin(l\theta)+
\sum_{b=1}^{l-1}\frac{\sin((l-b)\theta)}{\sin\theta}g_b ,
\qquad A=\frac{u_1}{\sin\theta}.
```

Its error from the first term is uniformly $`o(N^{-1/2}/z)`$. The unit norm therefore forces $`|A|\ge cN^{-1/2}`$. The zero condition at N implies $`|\sin(\pi z)|=o(1/z)`$. Let j be the nearest integer to z, so $`|z-j|=o(1/z)`$. Eventually $`1\le j\le N/2`$ (for odd N a larger integer would be at least half a unit away). Reflection preserves absolute sines on integer sites. Replacing z by j in every sine changes its magnitude by at most $`\pi|z-j|`$. From (1) some sink l must then have

```math
|u_l|\ge c'_m N^{-1/2}\max\{1/j,N^{-1/m}\},
```

contradicting the bound on $`\|Pu\|`$. This proves (2) for all sufficiently large N.

## From a frequency inequality to a deadline

Set $`B=C_m N^{2+1/m}`$ with the reciprocal constant in (2). On $`[0,T]`$ take $`w(t)=\sin(\pi t/T)`$ and extend $`w(t)u(t)`$ by zero outside. This has no boundary jumps. The operator $`i\partial_t-H+i\gamma P`$ applied to the product gives $`iw'(t)u(t)`$. Fourier transformation, (2) and Plancherel yield

```math
\int_0^T w^2\|u(t)\|^2\,dt
\le B^2\int_0^T (w')^2\|u(t)\|^2\,dt .
```

For any unit initial state, monotonicity bounds the left side below by $`T\|u(T)\|^2/2`$ and the right side above by $`B^2\pi^2/(2T)`$. Choosing $`T=\pi B/\sqrt\epsilon`$ proves the upper bound on the actual worst survival probability.

## Comparison and checks

[Yamanaka and Sasamoto](https://arxiv.org/abs/2104.11479) determine a cubic inverse gap in a boundary-dissipated XX chain. [Alba and Carollo](https://arxiv.org/abs/2103.05671) analyze hydrodynamic transport at localized loss. A [single-loss SSH study](https://arxiv.org/abs/2607.10218) describes local spectral weights and strong-loss slowdown. The question here optimizes positions and one rate at fixed sink count and controls the norm for arbitrary initial single excitations. [Quantum Single-Sink Reset](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/a576ada524c963139a4f38b42d6498bc62098954/science/static-design.md) can redesign the hopping matrix. That resource would invalidate the clean sine modes used in the lower bound.

The result gives scaling for fixed m. It does not bound an array with independently optimized rates or time-dependent sinks. The [numerical experiment](../verification/check.py) computes singular values of the actual propagator and tests a symmetric placement with an exact dark mode.
