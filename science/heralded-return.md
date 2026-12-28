# Exact preparation with a success flag

How many perfectly coherent qubits can a reference supply before the first failure? The answer depends on the entire energy distribution. The cheapest reference has the energy law of a random number of complete batches.

## The contract

Keep the [balanced inputs, Hamiltonians and free resources](model.md). A fresh batch has even size $`N\ge2`$ and comes in a known energy eigenstate with $`N/2`$ excitations. A time-translation-covariant instrument reports an invariant success or failure flag. Its two completely positive maps sum to a channel. On success, with probability $`p`$, the desired normalized output is

```math
\sigma_R\otimes\psi_N,\qquad
\psi_N=(|+\rangle\langle+|)^{\otimes N}.
```

The reference is initially independent, may be mixed and may have an unbounded, degenerate or continuous nonnegative energy spectrum. Ancillary sources of asymmetry count in the reference. Failure may destroy it. The mean energy counts the initial reference on **every** attempt, in qubit gaps. Covariance allows exchange with an invariant environment. No requirement is made on an inaccessible purification of the reference.

**Theorem.** For $`0\lt p\lt1`$ the minimum initial mean energy is

```math
E_{\min}=\frac{Np}{2(1-p)} .
```

Every attaining state has the same energy law. Every feasible state has unbounded energy support. More precisely, if $`K`$ has probabilities $`(1-p)p^k`$ on nonnegative integers and $`B_m`$ denotes the fair binomial law with $`m`$ trials, the initial energy stochastically dominates a sample from $`B_{NK}`$. This means that every upper-tail probability is at least as large. A pure one-sided ladder attains equality for all tails at once. Success probability one is impossible at finite mean energy.

For example, with four qubits and success probability three quarters, the expected number of completed batches before failure is three. Six units of initial mean energy suffice and are necessary, even though each batch starts precharged. See [finite span](finite-span.md) for exact qubits with a small allowed change in the reference.

## The stopping experiment

Use the same instrument until failure or a cap of $`m`$ calls. Keep all earlier outputs untouched. Success returns the input state independently, so the event of $`k\lt m`$ successes followed by failure has probability $`(1-p)p^k`$. The cap event has probability $`p^m`$. After discarding all other systems the respective outputs are exactly $`\psi_{kN}`$, including the empty batch for $`k=0`$. The times need no external phase standard. Composition here is a mathematical test of the original instrument.

Each event gives a covariant trace-nonincreasing map from the initial reference alone. The fresh eigenstates are invariant as density matrices. To see what this implies for an arbitrary mixed input, take a Stinespring contraction $`V_k`$ for the event, with an environment time-translation representation, such that

```math
V_k e^{-itH_R} =
(e^{-itQ_{kN}}\otimes e^{-itH_{E,k}})V_k,
\qquad \sum_k V_k^\dagger V_k=I.
```

Here and below the maps are normal in the Heisenberg picture. For clarity, a minimal dilation can be chosen with this intertwining property even for real time. In the minimal span of vectors $`(X\otimes I)V_k v`$, send each to $`(U_t X U_t^\dagger\otimes I)V_k e^{-itH_R}v`$, with $`U_t=e^{-itQ_{kN}}`$. Covariance of the adjoint preserves their inner products. The resulting strongly continuous unitaries form a representation and conjugate each output operator by $`U_t`$. Removing that factor leaves a representation in the environment commutant of the output algebra, hence a self-adjoint generator by Stone's theorem.

By spectral intertwining, the input energy distribution is the sum of the **subnormalized** total-energy laws in these dilations. Indeed pulling a total-energy spectral projector back gives the corresponding input projector multiplied by $`V_k^\dagger V_k`$. On a positive-probability event the normalized dilated state factors as the pure qubit output times some environment state. Its total law is a convolution $`B_{kN}*\nu_k`$. The environment generator itself need have no lower bound. Its law on this state must be nonnegative in energy, since the total has no negative weight and the output has strictly positive probability at zero.

Consequently the reference law dominates the binomial mixture for the capped experiment. Let the cap grow. The cap weight tends to zero for $`p\lt1`$, and each stopped map is independent of the later cap. The exact law therefore has the representation

```math
\mu=\sum_{k\ge0}(1-p)p^k(B_{kN}*\nu_k),
\qquad \nu_k([0,\infty))=1.
```

The mean is at least $`N\mathbb E K/2`$, with equality only if every shift law is concentrated at zero. Every finite cutoff misses a positive tail. For $`p=1`$ the bound at cap $`m`$ alone is $`mN/2`$. The same lower bounds for a required minimum success probability follow by independently thinning any larger success probability.

## A single ladder that attains all the bounds

Use a ladder with levels $`j=0,1,\ldots`$. Choose a pure reference $`|r\rangle=\sum_j\sqrt{\mu_j}|j\rangle`$ with

```math
\mu=(1-p)\sum_{k\ge0}p^k B_{kN}
=(1-p)\delta_0+p(\mu*B_N).
```

All coefficients are positive. Let $`\Pi_j`$ select total output energy $`j`$. The following success contraction on the reference alone produces both systems:

```math
V|j\rangle=\frac{\sqrt p}{\sqrt{\mu_j}}
       \Pi_j\bigl(|r\rangle\otimes |+\rangle^{\otimes N}\bigr).
```

Its columns are orthogonal. Their squared norms are $`p(\mu*B_N)_j/\mu_j\le1`$. Summing the columns with amplitudes $`\sqrt{\mu_j}`$ gives the required success vector. The complementary effect is diagonal and allows a covariant failure map, for example by reporting failure and preparing an invariant state. The precharge can be discarded into a fixed energy sink. Equivalently, on the specified input subspace the successful map has fixed energy shift $`-N/2`$, which cancels in the density operator. This implementation uses an infinite ladder and ideal sector control. It is distinct from the deterministic pair processor.

A second realization draws $`K`$ with the geometric law and stores $`K`$ coherent batches in orthogonal sectors labeled by that count. The Hamiltonian in each sector counts excitations. On a nonempty sector emit one batch and relabel the remainder. Conditional on nonemptiness the decremented count has the original law. This mixed realization explains why the converse must allow a separate shift law for each stopping time. A diagonal state with the same energy law could never supply even the first coherent batch.

[Related work](../references/RELATED_WORK.md) discusses the pure-state conversion criterion underlying the filter. [Verification](../verification/README.md) checks its renewal probabilities and energy-sector amplitudes.
