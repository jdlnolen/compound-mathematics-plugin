# GEPA assessment for Compound Mathematics

As of December 5, 2026. This is an API and integration assessment with one small engine test. It is not a comparative study.

## Selection

Use the default Attack Hard Problems loop for open questions and competing mathematical explanations. Select GEPA for a scored branch only when its evaluator is dependable, diagnostics are useful, and the constraints are independently enforced.

| Candidate | Fit and required check |
| --- | --- |
| Encoded finite construction | Suitable when feasibility checks and a useful score are available. Validate the final construction independently. |
| Proof-search strategy for fixed lemmas | Potentially suitable. Protect target declarations, imports, assumptions, and verifier. Measure correctness before speed. |
| Informal proof text scored by an LLM | Can improve an editorial score. Requires separate mathematical review. |
| Open conjecture without an evaluator | Use the default research loop. A manufactured score would obscure unresolved mathematics. |

## Checked source snapshot

The test used GEPA package version 0.1.4 from upstream revision `ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309`. The revision matters because a version label alone does not identify the API.

- [Public API at the tested revision](https://github.com/gepa-ai/gepa/blob/ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309/src/gepa/optimize_anything.py)
- [Configuration at the tested revision](https://github.com/gepa-ai/gepa/blob/ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309/src/gepa/oa/config.py)
- [GEPA engine at the tested revision](https://github.com/gepa-ai/gepa/blob/ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309/src/gepa/oa/engines/gepa.py)

The public entry point is `gepa.optimize_anything.optimize_anything`. The configuration class is `OptimizeAnythingConfig`. `engine="gepa"` selects the tested engine. Its evaluator can return a score and diagnostics. A custom proposer can avoid default model calls; the example explicitly disabled the default reflection model.

`max_evals` limits evaluator-server calls. A candidate can consume multiple calls. Automatic `test_set` scoring is outside that search cap, so host accounting must include it separately. The example omitted automatic test scoring and reserved a separate exact check. These are snapshot-specific observations. Recheck the installed API before another integration.

## Actual example result

The [synthetic report](../examples/gepa-synthetic/report.md) records three distinct candidate polynomials, seven search evaluator invocations, and one final verification invocation. Repeated evaluations counted against the attempt allowance. The scripted proposer supplied two known alternatives. No model request occurred.

The search score improved from 1/6 to 1/3 to 1 across the three candidates. A separate rational polynomial identity check passed for the final candidate. This establishes that the tested engine and evaluator path worked for this example. It does not establish GEPA's research advantage, model subscription integration, or Lean proof generation.

## Integration recommendation

Keep GEPA optional behind Attack Hard Problems' readiness and budget checks. Use ordinary proof development when no reliable score exists. Before a real proof-search study, establish a protected task bank, correctness checks, model route, cancellation boundary, and untouched verification. The existing example grants no new research budget.
