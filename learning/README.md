# When should a hub broadcast? · learning route

Use John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press (2018). Section references follow the [author’s 2018 manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Sections 5.1–5.2 give entropy, mixing and data processing. Sections 6.1–6.2 turn separable comparisons into operational limits. Track the hub's conditional state in the smaller space spanned by equal receiver strings. The new step is bounding its entropy change under phase noise.

The first 10 steps develop the background. The remaining 20 connect the proof to the experiment. Each step uses the preceding one unless a different starting point is indicated. Read the [model and theorem](../science/results.md) before the second phase.

## Background and preliminaries

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M01 | What distinguishes the triples? | Track the relative minus sign. | §2.1 |
| M02 | What does a silent hub leave? | Trace out the third qubit. | §2.1.3 |
| M03 | Where can entanglement appear? | Condition on an X outcome. | §2.3 |
| M04 | What does one hidden error do? | Flip a Bell phase label. | [Theorem](../science/results.md) |
| M05 | What is independent of the error? | Show the X outcome is uniform. | [Theorem](../science/results.md) |
| M06 | What is a typical phase set? | Count likely strings. | §5.1 |
| M07 | Why are permutations useful? | Transform signs by an inverse transpose. | [Theorem](../science/results.md) |
| M08 | What can receivers do locally? | Classify syndrome measurements. | §6.1 |
| M09 | Which comparison is separable? | Delete coherence in the common label. | [Theorem](../science/results.md) |
| M10 | What certifies a rate? | Apply a Bell projector to output pairs. | §6.2 |

## Narrative and innovation

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M11 | Which order is constrained? | Distinguish prior reporting from receiver coordination. | [Theorem](../science/results.md) |
| M12 | How many centers fit? | Convert the hard budget to covering radius. | [Theorem](../science/results.md) |
| M13 | What remains after subtraction? | Compose error probabilities. | [Theorem](../science/results.md) |
| M14 | How do checks reduce uncertainty? | Count collisions conditional on the true word. | [Theorem](../science/results.md) |
| M15 | Where are bits spent? | Separate sacrificed pairs and message length. | [Theorem](../science/results.md) |
| M16 | Why can reports help? | Decode at the hub before sending. | [Theorem](../science/results.md) |
| M17 | What limits the source? | Evaluate its entropy relative to the diagonal. | [Theorem](../science/results.md) |
| M18 | What limits the broadcast? | Compare branches with their average. | [Theorem](../science/results.md) |
| M19 | Why is a stronger bound needed? | Express F as a nonlinear contraction. | [Proof](../science/coherence.md) |
| M20 | What makes F concave? | Order its derivative by series ratios. | [Proof](../science/coherence.md) |
| M21 | Which blocks need control? | Keep all unpinched sites as spectators. | [Proof](../science/coherence.md) |
| M22 | Why use two opposite states? | Pair the resolvent eigenvalues. | [Proof](../science/coherence.md) |
| M23 | What does differentiation reveal? | Identify even-power moments. | [Proof](../science/coherence.md) |
| M24 | How is inertia used? | Convert eigenvalue counts to positive trace. | [Proof](../science/coherence.md) |
| M25 | Why is there a probability measure? | Bound the initial slope of H. | [Proof](../science/coherence.md) |
| M26 | What does Jensen compare? | Evaluate the mixture at one and at λ. | [Proof](../science/coherence.md) |
| M27 | How do increments combine? | Commute noise with other pinchings. | [Proof](../science/coherence.md) |
| M28 | What states can the hub prepare? | Transpose its effects into the common space. | [Proof](../science/coherence.md) |
| M29 | Which entropy is charged? | Bound average coherence by message bits. | [Proof](../science/coherence.md) |
| M30 | Where is the gain strict? | Compare the convolution with both error parameters. | [Proof](../science/coherence.md) |

Compare the [literature](../references/README.md) with the [finite checks](../verification/README.md).

## Sublinear reports leave the Bell rate unchanged

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§3.1 and 6.1 alongside the existing milestones. Pull a Bell test back through the receiver protocol. Why does its diagonal bound survive arbitrary receiver messages? Compare the Hamming-distance estimate at rates 0.40 and 0.48.

[Work through the argument](../science/sublinear-reports.md).
