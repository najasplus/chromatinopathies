# Protocol for <question>

Copy to protocol.md. Give stable identifiers to claims, gates and requirements. Explain omissions. Record the eventual decision outside these frozen bytes.

- Investigation path, study ID, Issue, upstream base SHA, UTC date, authors, AI roles, human checks and conflicts
- Intended evidence label per claim, prior literature, pilots, outcomes and competing work seen by whom and when, possible model training exposure and unknowns, masked inputs and leakage safeguards
- Claim ID, population, exposure, comparator, window, endpoint, denominator, estimand, scale, predicted sign, meaningful margin and falsifier
- Strongest biological rival and technical artifact, distinct prediction under each, circumstances leaving them indistinguishable

## Feasibility and design bundle

Link versioned manifest and configuration. Pin source versions, selection rules, known hashes, access and derivative rights. Specify how to verify pending inputs. Document metadata inspected, measurement semantics, assignment and nesting, unit crosswalk evidence, repeated controls, overlap and rank after exclusions. Give sampling algorithm, seeds, counts, precision or power, test resolution, missingness and exclusion rules. Budget acquisition, retries, storage and computation under study limits. Identify private records and required human decisions.

## Analysis contract

Specify transformations, contrasts, estimators, uncertainty and dependence assumptions, test families and multiplicity, diagnostics, negative controls, synthetic calibration and sensitivity analyses. Freeze thresholds and fallback decisions in config. State how evidence could validate the claim independently.

| Requirement ID and claim | Gate ID and evidence before running | Pass threshold | Failure action and remaining report | Planned test and output |
| --- | --- | --- | --- | --- |
| <id> | <source> | <rule> | <stop> | <diagnostic> |
