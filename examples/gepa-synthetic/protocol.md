# Synthetic GEPA integration protocol

This protocol records the executed task. It is a scoped exception to the plugin's preparation-only default.

Recorded example limit: at most 10 candidate attempts and 10 minutes. A new run requires its own authorization. Stop at whichever limit occurs first. Count setup and verification time. Count every evaluated candidate, including repeats, as an attempt. Track individual arithmetic checks separately.

Target: coefficients of a rational polynomial P of degree at most three representing the sum of the first n squares.

Candidate representation: a JSON array of four rational coefficient strings, from constant through cubic. Parse as data with `Fraction`; do not execute candidate text.

Search evaluator: exact arithmetic agreement for integer n from 0 through 5. Score is the fraction of matching cases. Return failed cases as feedback. Fix these cases and the evaluator before execution.

Proposer: deterministic scripted alternatives. Start with the zero polynomial, then propose the triangular-number polynomial, then the known sum-of-squares polynomial. This deliberately tests engine integration rather than discovery.

Independent verification: check the exact polynomial identity P(n)-P(n-1)=n squared and P(0)=0. Finite search agreement alone does not establish the general identity. This is a rational algebra check, not a Lean proof.

Limits: eight search evaluation attempts maximum, with two reserved for verification under the global maximum of ten. Set GEPA `max_evals=8`, single concurrency, and three proposals maximum. A host timeout bounds the process to at most 60 seconds or remaining run time, whichever is smaller. The scripted proposer starts no child process. The evaluator checks the original deadline before each attempt.

Costs and environment: temporary isolated Python environment, GEPA pinned to the revision in the report, no model calls, no credentials, no global dependency installation. No automatic test-set evaluation and no paid API fallback.

Acceptance: actual GEPA execution, a frozen candidate, a passed independent identity check, and a complete usage receipt within the original limits. Otherwise retain a failed or incomplete result without further attempts.
