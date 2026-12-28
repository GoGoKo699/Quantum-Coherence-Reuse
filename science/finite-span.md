# Exact outputs and approximate reference return

An oscillator of finite energy span can never satisfy [exact return on success](heralded-return.md) at positive success probability. How much span becomes sufficient when the qubits must still be exact but the reference may change a little?

## Uniform law

In the [heralded model](heralded-return.md#the-contract) let the successful output be $`\rho_R\otimes\psi_N`$, where $`D(\rho_R,\sigma_R)\le\delta`$ in half trace distance. Count the diameter $`L`$ of the reference energy spectrum in qubit gaps. Real spectra, degeneracies, mixed initial references and general covariant instruments are allowed. Success has probability at least $`p`$ and can always be thinned to exactly $`p`$ by a classical coin. Failure is unrestricted. Every attempt starts from the specified initial reference. For even $`N\ge2`$, $`1/2\le p\le1`$ and $`0\lt\delta\le1/8`$, put

```math
e=\max\{1-p,\delta\},\qquad H=1+\ln(e/\delta).
```

Then the minimum span, interpreted as an infimum, obeys

```math
\boxed{L_{\min}=\Theta\!\left(N+\sqrt{N/e}\,H\right).}
```

All implicit constants are absolute. At fixed $`p\lt1`$, the accuracy term grows logarithmically in inverse error. At $`p=1`$ it grows as $`\sqrt{N/\delta}`$. Both regimes require the full $`N`$-gap mode, even though it has exponentially small amplitude. The [approximate joint-output task](model.md) lets that mode change and charges mean energy.

## Lower bound from repeated requests

A covariant map on a span-$`L`$ input produces no output coherence at a frequency $`d\gt L`$. Indeed its adjoint sends a frequency-$`d`$ operator to one with that frequency. Such an operator intertwines the input spectral projections with their translates by $`d`$, which have disjoint spectral support. The supplied fresh pairs are invariant and may be absorbed into the map. Testing the matrix element between all zeros and all ones on the first successful batch gives $`L\ge N`$.

Now keep previous qubits untouched and apply the same success map $`m`$ times. On tracing out the reference the subnormalized all-success state $`\omega_m`$ satisfies

```math
\Vert \omega_m-p^m\psi_{mN}\Vert _1\le
2\delta\sum_{j=1}^m p^j\le 2\delta mp .
```

At each step compare with the ideal product containing the original reference. The success map contracts the previous Hermitian difference in trace norm and adds at most $`2\delta p^j`$ on the ideal input. This argument needs no promise on the true success probability or purity after the first success.

Write $`M=mN`$, and let $`b_j=2^{-M}\binom{M}{j}`$. Test the norm-one shift between normalized Dicke vectors whose weights differ by the integer $`d`$. Its expectation on the ideal normalized product is

```math
A_d=\sum_{j=0}^{M-d}\sqrt{b_j b_{j+d}} .
```

For $`M\ge64`$ and $`1\le d\le M/8`$,

```math
A_d\ge \tfrac34\exp[-C(d/\sqrt M+d^2/M)] .
```

Indeed $`|j-M/2|\le\sqrt M`$ has mass at least three quarters by Chebyshev. For each such index use $`b_{i+1}/b_i=(M-i)/(i+1)`$ in the next $`d`$ steps. Each log ratio is bounded below by $`-C(\sqrt M+i-j+1)/M`$ since both numerator and denominator are at least $`M/4`$. Summing gives the claim.

If $`H/e\lt2048`$, the term $`\sqrt{N/e}\,H`$ is bounded by a constant times $`N`$. Otherwise take $`m=\lfloor H/(32e)\rfloor`$ and $`d=\lfloor\alpha\sqrt{N/e}\,H\rfloor`$ for a sufficiently small absolute $`\alpha\gt0`$. Then $`M\ge64`$, $`d/\sqrt M\le8\alpha\sqrt H`$ and $`d\le M/8`$. The error divided by $`p^m`$ is at most

```math
2\delta m\exp(2em)\le (H/16)\exp(1-15H/16),
```

using $`-\ln p\le2e`$. Choose $`\alpha`$ so that the exponent loss in the affinity bound is at most $`H/4`$. This gives a strictly larger signal for all $`H\ge1`$. Hence $`L\ge d`$, since otherwise the actual expectation vanishes. The first-batch bound absorbs rounding, including $`d=0`$.

## How to implement a proposed pair of profiles

Let $`Z`$ be a centered fair binomial with $`N`$ trials, and write $`(P\nu)_x=\mathbb E\nu_{x+Z}`$. Use integer coordinates centered at zero and translate both profiles to a common nonnegative ladder. Choose initial and final pure references with amplitudes $`\sqrt{\mu_x}`$ and $`\sqrt{\nu_x}`$. It suffices that

```math
\mu_x\ge p(P\nu)_x,\qquad
\Vert \sqrt\mu-\sqrt\nu\Vert _2\le\delta .
```

In each sector of total energy $`x+N/2`$ relative to the common origin, send the input basis vector with its fresh pairs to the normalized projection of the desired product with amplitude $`\sqrt{p(P\nu)_x/\mu_x}`$. Use zero for empty demand. Complete to an isometry with a neutral failure flag in the same sector, then extend to a sector unitary. The successful output is exact, and the stated norm bounds pure-state half trace distance. This construction is collective and uses no additional phase reference. A final profile on $`[-D,D]`$ and an initial one enlarged by at most $`N/2`$ on either side cost at most $`2D+N`$ span.

## When the allowed failure is at most the return error

Take success probability one and

```math
\nu_x\propto (1-x^2/D^2)_+^4,\qquad \mu=P\nu ,
```

where $`u_+=\max(u,0)`$ and $`D\ge2\sqrt N`$ is an integer. The normalizing sum is of order $`D`$. For $`y=D-|x|\ge\sqrt N`$, the continuous extension has second derivative bounded at $`w`$ by $`C(D-|w|)_+^2/D^5`$. The centered Taylor remainder therefore gives

```math
|\mu_x-\nu_x|\le C\,(Ny^2+N^2)/D^5
\le C'Ny^2/D^5 .
```

Here $`\mathbb E Z^2=N/4`$ and $`\mathbb E Z^4=O(N^2)`$. Since $`\nu_x\ge c y^4/D^5`$, summing $`(\mu_x-\nu_x)^2/\nu_x`$ in this region costs $`O(N^2/D^4)`$. The remaining collar and exterior have total mass $`O((\sqrt N/D)^5)`$ for both laws. Indeed a shift by $`Z`$ can move into the collar only from distance at most $`\sqrt N+|Z|`$ from an edge. Sum the quartic profile there and take the fifth moment. These moments follow from $`\mathbb E\exp(uZ)=\cosh(u/2)^N\le\exp(Nu^2/8)`$. The squared amplitude distance is thus $`O(N^2/D^4)`$. Choose $`D`$ a sufficiently large multiple of $`\sqrt{N/\delta}`$, rounded up.

## When failure buys a shorter reference

Now $`e=1-p\ge\delta`$. Take $`\ell=\sqrt{N/e}`$, $`a=c/\ell`$ with a small absolute $`c\gt0`$, and integer $`D\ge K\ell`$ with large absolute $`K`$. Use

```math
\nu_x\propto\exp(-a|x|)(1-|x|/D)_+^4.
```

The normalizing sum is comparable to $`\ell`$ by summing over the central interval and comparing with the two-sided exponential. The aim is to supply the shortfall $`d_x=(p(P\nu)_x-\nu_x)_+`$ from the center without substantially changing the amplitudes.

**Location of the shortfall.** For $`y=D-|x|\gt0`$, symmetry and $`|x+Z|\ge x+Z`$ on the calculation with $`x\ge0`$ give

```math
(P\nu)_x/\nu_x\le
\mathbb E[\exp(-aZ)(1-Z/y)^4].
```

The extended quartic is nonnegative even past the edge. The constant term is at most $`\exp(c^2 e/8)`$. For $`j=2,4`$ the moments of $`|Z|^j\exp(a|Z|)`$ are $`O(N^{j/2})`$ by the subgaussian bound. By symmetry the odd signed moments with the exponential tilt have absolute values $`O(aN)`$ and $`O(aN^2)`$, using $`|\sinh u|\le |u|\exp(|u|)`$. The linear term costs at most $`e/8+C N/y^2`$ by Young's inequality. Bound the cubic term by a constant times $`N/y^2+N^2/y^4`$ since $`a\sqrt N`$ is bounded. With $`c`$ small this proves

```math
p(P\nu)_x/\nu_x-1
\le -e/2+C N/y^2+C N^2/y^4 .
```

Thus for $`y\ge K_0\ell`$ the available slack is at least $`e\nu_x/4`$. Choose $`K\gt K_0+2`$.

**Cost near the edges.** For $`\sqrt N\le y\le K_0\ell`$ one has $`d_x\le C\nu_x N/y^2`$. The quartic cancels in the resulting squared relative cost:

```math
\sum_{\sqrt N\le y\le K_0\ell}d_x^2/\nu_x
\le C\exp(-aD)N^2/D^4
\le C'\exp(-aD)e^2 .
```

For the collar $`y\lt\sqrt N`$, including the exterior, put $`W=\sqrt N+|Z|+1`$. As in the deterministic construction, the mass shifted into this region is bounded by

```math
\sum_{y\lt\sqrt N}(P\nu)_x
\le\frac{C\exp(-aD)}{\ell D^4}
\,\mathbb E[W^5\exp(aW)]
\le C'\exp(-aD)e^{5/2}.
```

The last bound follows by Cauchy–Schwarz and the same subgaussian estimate. In this region use $`(\sqrt{\nu_x+d_x}-\sqrt{\nu_x})^2\le d_x`$. Altogether the squared cost of filling the shortfall is $`O(e^2\exp(-aD))`$. By Cauchy–Schwarz on the inner region and the collar bound, $`b=\sum_x d_x\le Ce\exp(-aD/2)`$.

**Return the same total mass.** Let $`\nu_c`$ be $`\nu`$ conditioned on $`|x|\le\ell`$, a set of mass bounded below by an absolute constant. Put

```math
\mu=\nu+d-b\nu_c .
```

Increasing $`K`$ makes the subtraction fit in the central slack. It costs $`O(b^2)`$ in squared amplitude distance because on that interval it removes a common fraction of each probability. Hence $`\mu\ge pP\nu`$ and $`\Vert \sqrt\mu-\sqrt\nu\Vert _2\le Ce\exp(-aD/2)`$. Taking $`D`$ a sufficiently large multiple of $`\ell H`$ proves the upper bound.

The [finite checks](../verification/README.md) test feasibility on actual integer ladders. They give examples of the filter and check the normalization independently of the asymptotic constants.
