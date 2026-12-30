# Two adjacent losses empty a full fermion chain

The fixed open path has sites 1 through N−1 with unit hopping H and zero boundary values at 0 and N. Use only the two vacuum jumps $`\sqrt{2\gamma}\, c_j`$ at sites a and a+1 with

```math
\alpha=(3-\sqrt5)/2,\qquad a=\mathrm{round}(N\alpha),\qquad
\gamma=N^{-1/2}.
```

Let P project onto these sites and put $`S(t)=\exp[(-iH-\gamma P)t]`$, $`B=N^{5/2}`$. For all sufficiently large N and every positive time,

```math
\mathrm{Tr}\,S(t)^\dagger S(t)\le C (B/t)^3.
```

Consequently any fixed half-diamond reset error between zero and one, including 0.1, takes optimal time of order B over all two-site placements and common rates. The jumps are fermion annihilators with their interior Jordan–Wigner strings. There are no switching operations or engineered couplings.

## Why the sum matters

The [single-sink vacuum dilation](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/a576ada524c963139a4f38b42d6498bc62098954/science/complete-reset.md) extends by alternating a Hamiltonian step and one fresh vacuum beam splitter per sink in each short interval of length h. Order the bath modes before the register in order of use. Earlier bath strings cancel in each hopping term, later bath modes are vacant and the register string stays in $`c_j`$. The two Kraus operators of each loss step are

```math
I-(1-e^{-\gamma h})c_j^\dagger c_j,
\qquad \sqrt{1-e^{-2\gamma h}}\,c_j.
```

The product formula gives the channel on the full register algebra and retained one-particle block S. In singular bases let $`p_i`$ be its squared singular values. The exterior-power isometry sends every occupied mode to orthogonal bath and register modes with amplitudes $`\sqrt{1-p_i}`$ and $`\sqrt{p_i}`$. This description passes to the limit by choosing the bath block equal to the positive square root of $`I-S^\dagger S`$ up to a bath basis change. A filled input thus has vacuum probability $`\prod_i(1-p_i)`$. Comparing with the isometry that sends the entire input to the bath, the overlap operator is diagonal on occupied sets with entries $`\prod_{i\ \mathrm{occupied}}\sqrt{1-p_i}`$. All-lost terms have positive sign in this ordering. Purifying the input with any reference and tracing out the bath therefore bounds the half-diamond error D by

```math
1-\prod_i(1-p_i)\le D\le\sqrt{1-\prod_i(1-p_i)}
\le\sqrt{\mathrm{Tr}\,S^\dagger S}.
```

Conversely, even one excitation requires time of order at least B by the [nearly invisible mode and clean segment bounds](https://github.com/GoGoKo699/Sparse-Fermion-Cooling/blob/63fb62849728896dc05eb41f211ae7e80b2f48b7/science/result.md). Its survival is a lower bound on D. That same work proves the uniform real-frequency bound $`\|R(E)\|\le C_0 B`$ for the stated design, with

```math
R(E)=(H-E-i\gamma P)^{-1}=U(E)+iV(E),\qquad
V=\gamma R^\dagger P R\succeq0
```

and U, V Hermitian. The remaining task is to sum the surviving directions without multiplying the worst survival by the chain length.

## Count free spectral gaps with large response

Fix $`1\le A\le c_0\sqrt N`$ for small absolute $`c_0`$. We claim that $`\|R(E)\|\ge B/A`$ occurs in only O(A) gaps of the clean spectrum, counting the two exterior intervals. Isolated clean eigenvalues can be omitted from integrals. Take a unit vector u such that

```math
r=(H-E-i\gamma P)u,\qquad
\|r\|\le A/B,\qquad \|Pu\|\le\sqrt A/N.
```

The last estimate follows by taking the imaginary part. The real part puts E within $`A/B\le c_0/N^2`$ of the clean spectral interval, so write $`E=2\cos\theta`$ with $`0\lt\theta\lt\pi`$ and $`z=N\min(\theta,\pi-\theta)/\pi\ge1/2`$. Clean energies correspond to integer coordinates on either side of the band. Frequencies with $`z\le K\sqrt A`$ meet only $`O(\sqrt A)`$ gaps. Take K sufficiently large and consider the rest.

From the left endpoint the exact recurrence is

```math
u_l=b\sin(l\theta)+
\sum_{k=1}^{l-1}\frac{\sin((l-k)\theta)}{\sin\theta}
(r+i\gamma Pu)_k .
```

The error throughout the chain is at most

```math
\frac{\sqrt N\|r\|+\sqrt2\gamma\|Pu\|}{\sin\theta}
\le C\frac{\sqrt A}{z\sqrt N},
```

using $`\sin\theta\ge 2z/N`$. Normalization forces $`|b|\ge c/\sqrt N`$. The reflected recurrence has the same lower bound on its own coefficient.

Now stop the left recurrence at a and a+1. The forcing from r is at most $`CA/(Nz)\le C\sqrt A/N`$. The only earlier sink term, at a when computing a+1, has sine ratio exactly one. From the right stop at a+1 before crossing a loss. Hence

```math
|\sin(a\theta)|+|\sin((a+1)\theta)|
+|\sin((N-a-1)\theta)|\le C\sqrt{A/N}.
```

Subtracting the first two angles bounds $`\sin\theta`$, and adding the last two bounds $`|\sin(N\theta)|`$. Thus $`z\le C\sqrt{AN}`$, the nearest integer j obeys $`|j-z|\le C\sqrt{A/N}`$, and $`\|j\alpha\|_{\mathbb Z}\le C\sqrt{A/N}`$ by the first sine and rounding a. Here the norm denotes distance to an integer.

The quadratic irrational satisfies $`\|h\alpha\|_{\mathbb Z}\ge c/h`$ for every positive integer h by evaluating its monic quadratic at the closest rational with denominator h. The possible residues are therefore separated by at least $`c/\sqrt{AN}`$ on the circle. Only O(A) fit in the indicated arc. Each j meets at most two neighboring gaps per edge. This proves the claim, including exclusion of the bulk at these levels.

## Convert that count to a time bound

On every clean gap the integral of $`\mathrm{Tr}\,V`$ is at most $`2\pi`$. Indeed it is the negative derivative of the continuous argument of $`\det(H-E-i\gamma P)`$ that equals $`\mathrm{Tr}\,V`$. Divide the determinant by the nonzero real clean determinant on the gap. The ratio is the determinant on the two loss sites of $`I-i\gamma P(H-E)^{-1}P`$. Its argument can be chosen continuously in $`(-\pi,\pi)`$ by summing the two principal arguments of the factors with real part one. Positivity gives the integral bound. In total there is O(N) mass.

Integrate $`\mathrm{Tr}\,V^4\le\|R\|^3\mathrm{Tr}\,V`$. Above B use the uniform bound and the count at A=1. On levels $`B/A\le\|R\|\lt 2B/A`$ for dyadic A up to $`c_0\sqrt N`$ the contribution is $`O(B^3/A^2)`$. The remaining part is $`O(N(B/\sqrt N)^3)`$. Thus $`\int\mathrm{Tr}\,V^4\,dE=O(B^3)`$.

To include the real part, close the contour above the real line. Dissipation and the uniform bound exclude poles there and on the line, so $`\int\mathrm{Tr}\,R^4\,dE=0`$. Taking the real part, cyclicity gives

```math
\int\mathrm{Tr}(U^4+V^4)
=\int\mathrm{Tr}(4U^2 V^2+2UVUV)
\le 6\sqrt{\int\mathrm{Tr}\,U^4\int\mathrm{Tr}\,V^4}.
```

Here $`|\mathrm{Tr}(UVUV)|\le\mathrm{Tr}(U^2V^2)`$ by Hilbert–Schmidt Cauchy–Schwarz. Consequently both fourth moments are O($`B^3`$). Expanding $`R^2`$ and using the same inequality yields

```math
2\pi\int_0^\infty t^2\mathrm{Tr}(S(t)^\dagger S(t))\,dt
=\int_{\mathbb R}\|R(E)^2\|_{\mathrm{HS}}^2\,dE\le C B^3 .
```

This is Plancherel for the causal propagator multiplied by time. At each finite size all poles lie strictly below the real axis. The trace is nonincreasing by dissipation, proving the stated bound by integration up to time t. No orthogonality of dissipative eigenvectors is required.

[Alba and Carollo](https://arxiv.org/abs/2103.05671) treat hydrodynamics under localized dissipation. [Vernier](https://arxiv.org/abs/2004.11788) studies mixing and cutoffs in quadratic fermionic models. The finite-chain question here optimizes two static sites and one common rate under a complete-channel error test. See the [register analysis](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/main/science/two-sink-reset.md) for how this differs from single-port reset.

[Return to the project](../README.md)

[Companion analysis in Quantum-Single-Sink-Reset](https://github.com/GoGoKo699/Quantum-Single-Sink-Reset/blob/main/science/two-sink-reset.md). Identify the retained singular values in the vacuum dilation. Compare a filled input with the isometry that loses every mode.

[Reproduce the finite checks](../verification/check_two_sink_reset.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
