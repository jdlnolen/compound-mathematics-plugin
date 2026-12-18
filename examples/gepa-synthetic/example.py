"""Actual GEPA engine test with scripted proposals, no model calls."""
import json
import time
from fractions import Fraction
from pathlib import Path

from gepa.optimize_anything import OptimizeAnythingConfig, optimize_anything

ROOT = Path(__file__).parent
LEDGER = ROOT / "ledger.json"


def record(candidate, phase, calls):
    state = json.loads(LEDGER.read_text())
    if time.time() >= state["deadline_epoch"]:
        raise RuntimeError("Research deadline reached")
    cap = 8 if phase == "search" else 10
    if state["attempts_used"] >= cap:
        raise RuntimeError("Attempt allowance reached; verification reserve protected")
    state["attempts_used"] += 1
    state["evaluator_calls"] += calls
    entry = {"attempt": state["attempts_used"], "phase": phase,
             "candidate": candidate, "started_epoch": time.time(), "calls": calls}
    state["log"].append(entry)
    LEDGER.write_text(json.dumps(state, indent=2) + "\n")
    return entry["attempt"]


def save_result(attempt, **result):
    state = json.loads(LEDGER.read_text())
    state["log"][attempt - 1].update(result)
    LEDGER.write_text(json.dumps(state, indent=2) + "\n")


def coefficients(candidate):
    values = json.loads(candidate)
    if len(values) != 4:
        raise ValueError("Exactly four rational coefficients required")
    return [Fraction(v) for v in values]


def evaluate(candidate):
    # Count every evaluation, including repeated candidate evaluations,
    # conservatively as an attempt. Keep per-integer checks separate.
    attempt = record(candidate, "search", 6)
    try:
        cs = coefficients(candidate)
        failures = []
        for n in range(6):
            actual = sum(c * n**k for k, c in enumerate(cs))
            expected = sum(k*k for k in range(1, n+1))
            if actual != expected:
                failures.append({"n": n, "actual": str(actual), "expected": expected})
        score = (6 - len(failures)) / 6
        info = {"failed_cases": failures, "target": "sum of squares for n=0..5"}
    except (ValueError, TypeError, json.JSONDecodeError) as exc:
        score, info = 0.0, {"invalid": str(exc)}
    save_result(attempt, score=score, diagnostics=info)
    return score, info


class ScriptedProposer:
    """Deliberately scripted: exercises GEPA, does not demonstrate discovery."""
    total_cost = 0.0

    def __init__(self):
        self.calls = 0

    def __call__(self, candidate, feedback, components, **kwargs):
        self.calls += 1
        text = '["0", "1/2", "1/2", "0"]' if self.calls == 1 else '["0", "1/6", "1/2", "1/3"]'
        return {component: text for component in components}


def verify(candidate):
    # Exact polynomial identity P(n)-P(n-1)=n^2 plus P(0)=0.
    # This check is separate from the finite search cases. No Lean claim.
    attempt = record(candidate, "verification", 2)
    from math import comb
    cs = coefficients(candidate)
    diff = [Fraction(0) for _ in range(4)]
    for k, c in enumerate(cs):
        diff[k] += c
        for j in range(k+1):
            diff[j] -= c * comb(k, j) * (-1)**(k-j)
    valid = cs[0] == 0 and diff == [0, 0, 1, 0]
    save_result(attempt, exact_identity_pass=valid,
                difference_coefficients=[str(v) for v in diff], base_zero=cs[0] == 0)
    return valid


def main():
    proposer = ScriptedProposer()
    result = optimize_anything(
        seed_candidate='["0", "0", "0", "0"]',
        evaluator=evaluate,
        objective="Find rational coefficients of a degree at most three polynomial for the sum of squares.",
        config=OptimizeAnythingConfig(
            engine="gepa", max_evals=8, max_concurrency=1,
            output_dir=ROOT / "engine-output", run_dir=str(ROOT / "engine-state"),
            stop_at_score=1.0,
            engine_config={
                "engine": {"parallel": False, "use_cloudpickle": False,
                           "max_candidate_proposals": 3, "seed": 0},
                "reflection": {"reflection_lm": None, "custom_candidate_proposer": proposer},
            },
        ),
    )
    candidate = result.best_candidate
    if isinstance(candidate, dict):
        candidate = next(iter(candidate.values()))
    verified = verify(candidate)
    state = json.loads(LEDGER.read_text())
    state.update(status="complete" if verified else "unverified", engine="gepa",
                 best_candidate=candidate, exact_identity_pass=verified,
                 proposer="scripted deterministic; no model calls", proposal_calls=proposer.calls,
                 completed_epoch=time.time(), elapsed_seconds=time.time()-state["started_epoch"])
    LEDGER.write_text(json.dumps(state, indent=2) + "\n")
    print(json.dumps({k: state[k] for k in ["status", "engine", "attempts_used", "evaluator_calls", "elapsed_seconds", "exact_identity_pass"]}))


if __name__ == "__main__":
    main()
