# The coherence inequality

Write Δ for complete computational dephasing and $`C(A)=S(\Delta A)-S(A)=D(A\Vert\Delta A)`$ for a state A in bits. Write $`\mathcal D_p`$ for independent Z noise on a single qubit. We will show

```math
C(\mathcal D_p^{\otimes n}(A))\le n F(C(A)/n),\qquad
F(c)=1-h(p\star h^{-1}(1-c)).
```

Set $`\lambda=1-2p`$ and $`g(t)=1-h((1+t)/2)`$ for $`0\le t\le1`$. Then $`F(g(t))=g(\lambda t)`$. F is increasing and concave. Its derivative at $`g(t)`$ is $`\lambda\,\mathrm{atanh}(\lambda t)/\mathrm{atanh}(t)`$. The ratio is decreasing since it averages $`\lambda^{2k+2}`$ with weights proportional to $`t^{2k+1}/(2k+1)`$, shifting mass to larger k as t increases.

## One noisy coordinate with arbitrary spectators

For the pinching of one coordinate write $`A=D+X`$, with D block diagonal and X off block. Both $`D\pm X`$ are positive and unitarily equivalent by Z. Restrict to the support of D, which contains that of X. We prove that

```math
S(D)-S(D+tX)=\int_{[0,1]}g(ts)\,d\nu(s)
```

for a probability measure independent of t. This step accommodates biased populations and noncommuting spectator blocks.

For the derivation only, use natural logarithms. Differentiate the left side twice using the resolvent formula for the matrix logarithm. For $`0\le t\lt 1`$ the result is

```math
\int_0^\infty \mathrm{Tr}\left[B_u^2(I+tB_u)^{-2}\right]du,\qquad
B_u=(D+uI)^{-1/2}X(D+uI)^{-1/2}.
```

Indeed the first derivative is the trace of X times the logarithm since X has zero trace, and differentiating the inverse in the log integral produces the two resolvents. By Z symmetry the eigenvalues of $`B_u`$ occur in opposite pairs and have magnitude at most one. The first derivative at zero vanishes. Expand and integrate twice. The coefficient of $`t^{2k}`$ for $`k\ge1`$ is $`\int_0^\infty\mathrm{Tr}(B_u^{2k})du/(2k)`$. Paired terms are nonnegative and the squared resolvent trace is integrable.

Define $`H(s)=\mathrm{Tr}(X-sD)_++\mathrm{Tr}(-X-sD)_+`$, summing positive eigenvalues. For $`s>0`$ the number of eigenvalues of $`B_u`$ above s equals the number for $`X-sD`$ above su by congruence. Integrating that count in u gives $`\mathrm{Tr}(X-sD)_+/s`$. Repeat for the negative eigenvalues. Layer integration yields

```math
\int_0^\infty\mathrm{Tr}(B_u^{2k})du
=2k\int_0^1 s^{2k-2}H(s)\,ds .
```

H is convex by the variational formula for positive trace, decreasing and zero from one onward. Its right derivative at zero is at least −1 by using the positive and negative support projections of X as trial effects. Thus its distributional second derivative on the positive half-line, including any atom at one, is a positive measure of mass at most one. Complete it to ν by an atom at zero. Integrating from the right gives $`H(s)=\int(v-s)_+d\nu(v)`$ for nonnegative s. Substitution gives coefficient $`\int v^{2k}d\nu(v)/(2k(2k-1))`$. These are exactly the coefficients of the stated mixture after dividing by ln 2 to return to bits. Continuity includes t=1.

Apply Jensen to $`g(\lambda s)=F(g(s))`$. This bounds the entropy increase from pinching the noisy coordinate by F of the original pinching increase.

## Tensorization and the hub

Telescope C by pinching coordinates in order. In the ith increment remove noise on the other sites for an upper bound by relative entropy data processing, since the other channels commute with the preceding pinchings and the ith pinching. Apply the single-coordinate result with all remaining systems as spectators. Concavity combines the n increments.

With no reports the hub's instrument reduces to POVM effects. Before noise, each message prepares a maximally correlated receiver state, the isometric embedding $`|x\rangle\mapsto|x,x\rangle`$ of the normalized transpose effect A. These A average to $`I/2^n`$. Their mean coherence is at most n minus their mean entropy, hence at most the message entropy. Phase errors act exactly as the stated dephasing noise within the embedding. The embedded diagonal is separable. Use it as the comparison in the [Bell test](results.md), average the inequality above and apply Jensen again. This bounds the rate by F(c) for arbitrary collective effects.

[Model and theorem](results.md) · [Check the example](../verification/README.md) · [Overview](../README.md)
