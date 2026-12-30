# When should a hub broadcast?

A hub and two receivers share noisy GHZ triples. The hub may broadcast once, with at most c bits per triple. Can the receivers gain Bell pairs by sending reports **before** that broadcast?

**Yes, at every intermediate budget** for independent phase errors of probability p strictly between zero and one half. The receivers can exchange classical messages freely throughout. Only the information reaching the hub changes.

| Bell pairs per triple | Hub speaks first | Prior reports allowed |
|---|---|---|
| No phase noise | c | c |
| p = 0.1 and c = 0.5 | 0.302684… | 0.5 |
| Full bit per triple | 1−h(p) | 1−h(p) |

Here h is binary entropy and c ranges from zero to one. With prior reports the receivers help identify the hidden phase errors. Without them the hub must compress a random word before the receivers try to correct its noisy image. A coherence inequality proves that a collective quantum measurement by the hub cannot beat this compression strategy.

## Read and reproduce

[Model and theorem](science/results.md) · [The coherence inequality](science/coherence.md) · [Related work](references/README.md) · [30 milestones](learning/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root. It tests the coherence inequality on random states up to four qubits and checks equality for biased X-basis mixtures. See [verification](verification/README.md) for requirements.

## Sublinear reports leave the Bell rate unchanged

At phase-error probability 0.1 and a half-bit broadcast budget per triple the capacity remains 0.30268413473047… Bell pairs per triple. Both 0.40 and 0.48 require linear reports.

The sharp one-coordinate coherence inequality controls the decay of powers of a noisy hub effect. See also [Entanglement-Distillation-Feedback](https://github.com/GoGoKo699/Entanglement-Distillation-Feedback). Guessing the entire incoming report preserves the unnormalized contribution of every matching branch to the Bell overlap.

[Result and argument](science/sublinear-reports.md) · [Reproducible checks](verification/check_sublinear_reports.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
