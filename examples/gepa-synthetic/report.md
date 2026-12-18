# Synthetic GEPA result

Status: completed within the authorized limit on December 5, 2026.

GEPA ran from revision `ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309`, package version 0.1.4, in an isolated temporary Python environment. Its proposer was scripted and deterministic. It made no model calls.

| Candidate | Search agreement for n = 0 through 5 |
| --- | --- |
| P(n) = 0 | 1/6 |
| P(n) = n/2 + n squared/2 | 2/6 |
| P(n) = n/6 + n squared/2 + n cubed/3 | 6/6 |

![Observed search agreement](scores.svg)

The final polynomial passed a separate exact rational check: P(0)=0 and P(n)-P(n-1)=n squared as a polynomial identity. Together these supply the base and induction-step identities for the sum-of-squares formula. No Lean verification was performed.

## Budget receipt

- Allowed: 10 attempts and 600 seconds, whichever comes first.
- Elapsed through final verification: 82.58 seconds, including setup.
- Three distinct candidate polynomials, with two scripted proposals.
- Seven search evaluator invocations, counting repeated candidates.
- One separate final-verification invocation.
- Conservative attempt usage: 8 of 10.
- Individual arithmetic checks: 42 search checks and two final identity/base checks.
- Stopped early after score 1 and the independent exact check passed.

The raw ledger labels its 44 individual checks `evaluator_calls`. For clarity, the GEPA evaluator itself was invoked seven times, followed by one separate verifier invocation. These counters are different.

## Evidence and limits

The [archived example source](example.py) illustrates the engine integration. The original run is closed. The raw ledger and command output are kept outside the distributed package. The source requires a new bounded protocol and initialized ledger before any future execution.

The host bound the execution using a subprocess timeout and the remaining original deadline. The proposer and evaluator ran in that process without child processes. Candidate edits were data only. The host-owned evaluator and verifier were not exposed to an external candidate writer. This is not an operating-system confinement claim.

This example verifies a small engine path and its accounting. The answer was supplied by the scripted proposer. It does not demonstrate autonomous theorem discovery, comparative optimization quality, a working Claude subscription proposer, or correctness of future research candidates.
