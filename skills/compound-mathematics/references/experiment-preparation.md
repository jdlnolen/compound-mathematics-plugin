# Prepare an experiment and stop

Use [the protocol template](../templates/experiment-protocol.md). Identify whether the experiment probes a conjecture, theorem assumption, bound sharpness, implementation, or applied model.

Specify the exact claim revision, input domain, controls, parameters, arithmetic precision, metrics, expected outcomes, failure conditions, resource limits, and interpretation rules. State what each outcome would change. Record what finite evidence cannot establish.

Prepare code only when requested. Keep execution explicit and opt-in. Avoid import-time evaluation, background jobs, automatic notebook execution, scheduled runs, and CI that performs the proposed research. Mark scaffolds unexecuted. Validate their structure without launching the experiment. Do not invent outputs to fill a report.

Return the protocol, requested scaffold, environment requirements, proposed commands, and a clear execution handoff. Preparation is complete when another authorized operator can understand what would run and how to interpret it.

A later explicit request can authorize execution. Before starting, inherit Attack Hard Problems' finite shared budget, action limits, cancellation rules, and verification reserve. Count failed and aborted work. An engine switch does not reset the budget. Keep this exception separate from the preparation-only default.

Numerical agreement supports the tested cases. A candidate counterexample needs validation against the exact domain and assumptions, with arithmetic and implementation error addressed. Computational proof certificates can support a theorem when the relevant checking chain is explicitly established; classify that evidence separately from exploratory experiments.
