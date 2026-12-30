# Two broadcast capacities

Each independent triple is $`(|000\rangle+(-1)^Z|111\rangle)/\sqrt2`$ with hidden Bernoulli(p) error Z. The hub holds one qubit and the two receivers one each. There are no other shared resources. All processing is local with classical communication, including collective processing within each laboratory. On n triples the hub sends one common message at a prescribed time, with at most $`2^{\lfloor nc\rfloor}`$ possibilities including all observable metadata. Receiver messages are free. Compare no reports to the hub with prior reports permitted. Any receiver-only actions before an uninformed broadcast commute past the hub's operation.

A rate is achievable when the output is a predetermined number of Bell pairs divided by n tending to that rate, with unconditional trace distance tending to zero. Let h denote binary entropy in bits, inverse on [0,1/2], and $`p\star q=p+(1-2p)q`$. For $`0\le c\le1`$ and $`0\lt p\lt 1/2`$ the two capacities are

```math
R_\mathrm{first}=1-h(p\star h^{-1}(1-c)),\qquad
R_\mathrm{reports}=\min\{c,1-h(p)\}.
```

For interior c, convolution strictly increases both p and q toward one half, proving a strict gain. The endpoints p=0 and p=1/2 give equality between schedules.

## Two attainable protocols

With no reports the hub measures X on each qubit, obtaining a uniform word x. The receivers have Bell pairs with phase word $`x\oplus Z^n`$. For $`0\lt c\lt 1`$ choose a radius fraction a slightly above $`h^{-1}(1-c)`$ and below half. A Hamming covering with the allowed number of centers exists. Indeed the volume of a ball is at least $`2^{nh(a)-o(n)}`$ by Stirling. With independent uniform centers the probability that any word is uncovered is at most $`2^n`$ times the exponential of minus the expected number of covering centers per word, tending to zero.

Broadcast the center index. The receivers subtract this word by Z corrections. The residual phase word has weight at most $`n(p\star a+\eta)`$ with probability tending to one for any fixed small positive η. This follows by concentration of independent flips conditional on x. Its likely set therefore has size at most $`2^{nh(p\star a+\eta)}`$.

For clarity, a phase word supported with high probability on a set of size S can be identified by sacrificing $`\lceil\log_2 S+n\eta\rceil`$ pairs when this is below n. Apply a random invertible binary transformation to the phase labels. On each side implement the inverse transpose permutation of computational strings, which transforms the signs in the Bell sum as desired. Both sides measure the sacrificed pairs in X and compare outcomes. These syndromes collide with any particular other candidate with probability bounded by two to the negative number of checks. A union bound for the true word and averaging fix a successful transform. Correct the surviving pairs. Let η decrease and a approach its threshold after the block limit.

With prior reports, perform the same hashing directly on the GHZ triples using the same computational permutation at all three laboratories. The typical error set has size at most $`2^{n(h(p)+o(1))}`$. Receivers send their X outcomes on the check triples to the hub. Combining all three X outcomes per check gives the syndrome. The hub decodes and corrects its own surviving qubits, then broadcasts one X result per requested retained triple. The receivers convert each into a Bell pair. A wrong syndrome decoding costs at most its vanishing probability in trace distance. At c=0 discard everything, and at c=1 the first protocol can send x exactly.

## Bounds common to both orders

Use quantum relative entropy in bits. Across one receiver versus the other two parties, the input has relative entropy $`n(1-h(p))`$ to its computational diagonal, which is separable. A separable output overlaps a rank-K Bell state by at most $`1/K`$ by Cauchy–Schwarz on product states. Data processing to the yes/no Bell test thus bounds $`(1-o(1))\log_2 K-1`$ by the initial relative entropy.

Also, condition on all receiver transcripts before the broadcast. Averaged over the hub's invisible outcomes, the receivers still share a separable state ω. Tracing out the silent hub gives shared classical labels initially, and conditional local processing preserves separability. If the message decomposition is $`\omega=\sum_j p_j\omega_j`$, then $`\sum_jp_j D(\omega_j\Vert\omega)`$ is the entropy of the mixture minus the mean entropy, at most the message entropy. Use ω as the common separable comparison in each branch. Apply the remaining receiver protocol and Bell test, averaging over transcripts and messages. This gives the independent rate bound c. The [coherence argument](coherence.md) supplies the tighter first-broadcast converse.

Continue to [The coherence inequality](coherence.md). See the [sources and comparisons](../references/README.md).
