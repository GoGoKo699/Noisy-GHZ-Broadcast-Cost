# Sublinear reports leave the Bell rate unchanged

Each of n independent GHZ triples has hidden phase-flip probability p. The hub sends one common message, at most 2^⌊cn⌋ possibilities. The two receivers have free classical communication and may first report at most b bits to the hub on every branch. All processing is local, without other shared resources. Report and broadcast budgets include every observable choice of sender, timing, stopping and metadata. The target is k predetermined Bell pairs with unconditional trace error tending to zero.

**For b = o(n) the capacity equals the rate with no reports.** In fact, above it by any fixed margin the unconditional Bell overlap decays exponentially. For 0 < p < 1/2 and 0 < c < 1 the rate is

> F(c) = 1 − h(p + (1−2p) h⁻¹(1−c)),

where h is binary entropy in bits and its inverse takes values in [0,1/2]. At p = 0.1 and c = 0.5 this gives 0.30268413473047… pairs per triple. Both 0.40 and 0.48 require linear reports. The [covering and hashing protocol](https://github.com/GoGoKo699/Noisy-GHZ-Broadcast-Cost/blob/fc4df85bfcde385b01aa5620b4058c7bc7a2afaf/science/results.md) already achieves the capacity in the limiting sense.

## The cost of guessing

Fix each padded incoming transcript and have the hub act as though that transcript had arrived. The receivers run their original rules and can check consistency between themselves, including padding. Complete impossible histories arbitrarily with valid operations. On matching paths the output is exactly the original **subnormalized** contribution for that transcript. All other paths have nonnegative Bell overlap. Summing bounds over guesses therefore costs a factor at most 2ᵇ. This [verified-transcript argument](https://github.com/GoGoKo699/Entanglement-Distillation-Feedback/blob/67a42d71f0d723a6af404f2012fb2e64aecdd4c6/science/converse.md#one-guessed-transcript) needs no symmetric extension of the triples. It needs an exponentially strong no-report bound.

For a fixed guess the hub acts without reports. Its operations commute past prior receiver actions, leaving a POVM. Write Mⱼ for the transpose of its jth effect, D = 2ⁿ, λ = 1−2p, and s₀ = −ln λ. Let Pₛ multiply matrix entry xy by exp(−s times their Hamming distance). Through the embedding |x⟩ ↦ |x,x⟩ the conditional receiver state before their operations is Pₛ₀(Mⱼ)/D, unnormalized. Pull back the final Bell test through the receiver channel and embedding to obtain Tⱼ. Each is a positive contraction with diagonal at most 2⁻ᵏ because computational inputs are separable and the receivers use LOCC. The score is

> D⁻¹ Σⱼ Tr[Pₛ₀(Mⱼ) Tⱼ].

Shared randomness can be fixed throughout and averaged at the end.

## Why the Hamming split stalls

Put R = k/n, and first take λ = 0.8. In Tr[Pₛ₀(Tⱼ)²], near entries at distance at most nδ contribute at most D 2⁻²ᵏ times the sum of C(n,l) λ^(2l) over l ≤ nδ, by positivity. Far entries contribute at most λ^(2nδ) D 2⁻ᵏ since Tr Tⱼ² ≤ Tr Tⱼ. Take δ = h⁻¹(R). For both test rates δ lies below λ²/(1+λ²), so the near sum has exponent h(δ) + 2δ log₂ λ by monotonicity. Cauchy–Schwarz over entries and messages, with Σⱼ Tr Mⱼ² ≤ D, bounds the score by a polynomial times 2^(−nE), where

> E = [R − 2δ log₂ λ − c]/2.

At c = 1/2 this gives E ≈ 0.02332 at R = 0.48 but E ≈ −0.02444 at R = 0.40. The next argument controls powers arbitrarily close to one instead of the square.

## A dimension-uniform entropy estimate

Use **nats** through the proof. Let Δᵢ pinch coordinate i in the computational basis, Δ pinch all coordinates, Zᵢ flip the phase of coordinate i, and S denote entropy. Put Cᵢ(A) = S(ΔᵢA) − S(A) and C(A) = S(ΔA) − S(A). Then Σᵢ Cᵢ(A) ≥ C(A) by telescoping and data processing for relative entropy under earlier pinchings.

Define g(x) = ln 2 − (ln 2) h((1+x)/2) on [0,1], and define K by K(g(x)) = x atanh(x) for x below one. K is increasing and convex. Indeed its derivative is 1 + x / [(1−x²) atanh(x)], increasing since (1+x²) atanh(x) ≥ x. For a state A and B = Zᵢ A Zᵢ with the same support,

> Drel(A ∥ B)/2 ≥ K(Cᵢ(A)).

Here Drel is quantum relative entropy. The [one-coordinate inequality with spectators](https://github.com/GoGoKo699/Noisy-GHZ-Broadcast-Cost/blob/fc4df85bfcde385b01aa5620b4058c7bc7a2afaf/science/coherence.md) bounds Cᵢ after attenuation exp(−s) by g(exp(−s) g⁻¹(Cᵢ(A))). At zero both sides agree. Their right derivatives are −Drel(A ∥ B)/2 and −K(Cᵢ(A)), using the generator (B−A)/2 and phase symmetry. This gives the claim. Common support allows the derivative on that support.

Take a density matrix X₀ on a computational subset of size m with ΔX₀ ≤ 2I/m. For q = 1 + ε, 0 < ε < 1, set α = ε/q, X = Pₛ(X₀), σ = X^q / Tr X^q, and

> H(s) = [ln m + (ln Tr X^q)/ε]/n.

The tilted state σ need not have a flat diagonal. Still X^q ≤ X and Tr X^q ≥ m^(−ε), so Δσ ≤ 2m^(ε−1) I. Also S(σ) ≤ −(ln Tr X^q)/ε by convexity of the log power sum in q, comparing its derivative with its secant from 1. Thus C(σ)/n ≥ H(s) − ε ln 2 − (ln 2)/n.

Differentiating the trace of the power with generator Σᵢ(Zᵢ X Zᵢ − X)/2 gives

> −H′(s) = (1/n) Σᵢ [1 − Tr σ^(1−α) (Zᵢ σ Zᵢ)^α] / (2α).

The derivative also holds for singular X by differentiability of the scalar power at zero and cyclicity, using Zᵢ² = I to exchange the two powers. A pointwise limit as α tends to zero would leave dimension dependence uncontrolled.

## Smoothing one coordinate

Fix i, write Z = Zᵢ and take 0 < r < 1/2. Put A = (1−r)σ + r ZσZ and B = ZAZ. By [Lieb's joint concavity](https://www.sciencedirect.com/science/article/pii/000187087390011X), replacing the pair in the corresponding summand by A,B only decreases that summand. Indeed both simultaneous unitary conjugates have identical trace functional. Their mixture has common support and A ≤ B/r.

In eigenbases of A and B let L = ln(aᵤ/bᵥ) have probabilities aᵤ |⟨u|v⟩|², restricted to the common support. Then E L = Drel(A ∥ B), E exp(−αL) = Tr A^(1−α) B^α, and

> E exp(|L|) ≤ 1 + Tr A² B⁻¹ ≤ 1 + 1/r.

The last inequality follows by inverting B ≥ rA. For α ≤ 1/2 the exponential Taylor remainder is at most 2α² exp(|L|), since L² exp(−|L|/2) ≤ 16/e². Each original summand is therefore at least

> K(Cᵢ(A)) − α(1 + 1/r).

Mixing leaves the pinched state unchanged and raises entropy by at most (ln 2) h(r). Using convexity and the telescoping bound now gives

> H′ ≤ −K(max(H − η, 0)) + α(1 + 1/r),  
> η = ε ln 2 + (ln 2)/n + (ln 2) h(r).

If H(0) ≤ y₀ < ln 2, the solution y(s) = g(exp(−s) g⁻¹(y₀)) satisfies y′ = −K(y). Monotonicity of K gives H(s) ≤ y(s) + η + s α(1 + 1/r) by scalar comparison. Taking r = √α for small ε makes the excess arbitrarily small uniformly for large n and bounded times.

## Applying the estimate to arbitrary hub effects

Fix c′ strictly between c and 1 with F(c′) below the target rate. For each Mⱼ group computational entries by diagonal value in dyadic intervals (2^(−l−1), 2^(−l)] for l from 0 through 2n−1, with one last bin at or below 2^(−2n). Pinch to these groups. The original positive matrix is bounded above by 2n+1 times its pinching by Cauchy–Schwarz on the block vectors. Thus the score costs only this polynomial factor.

For each resulting block M put w = Tr M/D. Blocks with w below 2^(−nc′) contribute at most (2n+1) 2^(−n(c′−c)) before that factor, including the last bins. Otherwise X₀ = M/Tr M obeys the required diagonal bound on its m strings. Since M ≤ I, its normalized state has largest eigenvalue at most 1/(Dw). Thus H(0) ≤ ln(m/(Dw))/n ≤ c′ ln 2, so y(s₀) = F(c′) ln 2.

The compression T of the Bell effect to those same m strings satisfies 0 ≤ T ≤ I and Tr T ≤ m 2⁻ᵏ. Schatten Hölder gives

> Tr[Pₛ₀(X₀) T] ≤ exp[α(nH(s₀) − k ln 2)].

For a fixed rate strictly above F(c′), take ε sufficiently small and then n sufficiently large. The bound decays exponentially. The block weights sum to one, and the polynomial pinching factor and 2ᵇ guesses preserve exponential decay. Vanishing unconditional error would force overlap tending to one. This completes the converse.

For instance ε = 10⁻⁶ and c′ = 0.51 at the stated noise give H(s₀)/ln 2 at most 0.320002 + 1/n. This suffices at 0.40 without optimizing the exponent. The result does not determine the full tradeoff for a positive linear report budget.

[Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), §§3.1 and 6.1, explains effects and LOCC. [Polyanskiy and Samorodnitsky](https://arxiv.org/abs/1606.07491) develop nonlinear entropy inequalities on the classical cube. The argument above permits coherent hub effects. [Tang, Zhu and Wang](https://arxiv.org/abs/2612.46843) analyze a different supply with pure GHZ states.

Run `python3 verification/check_sublinear_reports.py` from the repository root for the [companion checks](../verification/check_sublinear_reports.py).

[Overview](../README.md)
