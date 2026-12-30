# 005A · Can a developmental decision distinguish lost robustness from slower progression?

**Proposed open challenge · theory, no biological dataset required.** A useful result is a measurable prediction that separates mechanisms or a demonstration that the proposed readout cannot do so. Use the [standards](../../RESEARCH_STANDARDS.md) and a new [investigation package](../../CONTRIBUTING.md#investigation-package).

## Prior work and scope

The [memorandum](../../FOUNDING_RESEARCH_MEMORANDUM.md) asks how different molecular changes might produce recurrent outcomes. [003C](../003c-developmental-trajectories/findings.md) does not identify a developmental rate, network or attractor. Do not fit a circuit to those fractions or assign SETD5 a specific regulatory edge.

Two starting points checked at abstract level via Europe PMC are [Huang et al., bifurcation dynamics in bipotent progenitors](https://doi.org/10.1016/j.ydbio.2007.02.036), modelling self-activation and cross-inhibition in a blood lineage example, and [Zug, a cell-fate perspective on haploinsufficiency](https://doi.org/10.1242/bio.058896), proposing disrupted bistability. Neither establishes the mechanism in this system. Before claiming novelty, trace related work on stochastic switches, transient inputs, developmental commitment and dosage, inspect primary methods, and tabulate prior predictions against your own. Log search scope, access and unresolved overlaps. Follow the [review workflow](../../.agents/skills/literature-review/SKILL.md) for a literature synthesis. Use original derivations and synthetic inputs, respecting source and software terms.

## Competing models

- **Rate only.** A common positive multiplier on the deterministic vector field changes time to commitment. Under constant input it preserves equilibria and deterministic paths. At a fixed observation time this can mimic fate bias.
- **Feedback or threshold.** Changing activation gain or repression threshold could shift a stability boundary, altering eventual fate or memory of a transient cue even after long follow-up.
- **Noise or observation.** Changed fluctuation amplitude, state-dependent loss or a marker threshold can change apparent fate frequencies without moving deterministic equilibria. Different perturbations could converge on the same endpoint while differing in recovery.

## Minimum discriminating study

1. Define states, initial ensemble, time and dose units, input schedule and an observable before sweeping parameters. An optional dimensionless two-factor model for each factor x and opposing factor y is
   `dx/dt = k [(b + g x^n/(1 + x^n) + u_x(t))/(1 + (y/K)^m) - x]`,
   with the reciprocal equation for y. Use positive parameters and nonnegative cues. Let a dose proxy affect one specified term, then compare a different perturbation such as changing K versus g. Explain common versus asymmetric effects. Do not equate half a gene dose with half a parameter without evidence. Alternative discrete, stochastic or analytical models are welcome.
2. Establish what the model can do before interpreting it. Locate fixed points, classify local stability from the Jacobian or an equivalent criterion, map basins over initial conditions and check for multiple stable states. Compare to a weak-feedback or monostable control. Sweep dose up and down slowly and check equilibration to distinguish hysteresis from finite-rate lag. Define commitment by a threshold plus dwell time, report undecided states and censoring, and verify robustness to that definition.
3. Match baseline fate fractions and median commitment times within frozen tolerances where feasible. Set aside a pulse duration, timing or withdrawal schedule for prediction. Measure time to commitment, eventual fate fractions and return after a small perturbation. For a common rate change, compare time-rescaled inputs as well as fixed-duration pulses. If all differences vanish under time rescaling, permanent fate redirection loses support.
4. Add a defined stochastic process. State boundary treatment, noise units, whether diffusion scales with the clock, integration rule, time horizon and seeds. Estimate switching probability and uncertainty across independent paths. Vary noise, step size, solver tolerance, follow-up length, initial ensemble and parameter ranges. Separate Monte Carlo error from structural uncertainty. Show counterexamples and parameter regions where indistinguishable molecular perturbations diverge under another cue.
5. Freeze a falsification table giving condition, predicted sign or interval by model, observable, minimal resolution and disconfirming result. For example, after a matched transient cue and washout, measure whether eventual lineage proportions remain different after commitment times catch up, with survival and persistent identity measured independently. Specify when that would reject a pure clock change, including the assumptions about noise and cue history. Do not claim a unique mechanism from bimodality alone.

## Completion, limits and open questions

Supply equations and derivations, assumptions, prior-art comparison, versioned parameter sets, seeds, environment, commands, limiting-case and convergence tests, stability and prediction plots, negative regimes and the falsification table. Start with a two-dimensional grid and refine near transitions. A small laptop CPU run with <1 GB memory and minutes per pilot is the target. Stream summaries under [shared limits](../ROADMAP.md#shared-resource-limits).

Stop numerical interpretation if stability disappears with solver refinement or depends on an arbitrary boundary. If no held-out observable separates matched models robustly, report the degeneracy and the smallest additional measurement needed. Which predictions survive an unknown mapping from dosage to feedback? Could selective loss reproduce the same signature?
