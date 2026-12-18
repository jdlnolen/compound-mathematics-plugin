# Worked claim review

This is an invented documentation example. No Lean project was compiled for it.

## A passing build with a statement mismatch

C-001 revision 1 says: “For every real x, x squared is strictly positive.” A hypothetical Lean declaration proves positivity only under the hypothesis x is nonzero.

The real number zero refutes the written universal statement. The conditional Lean theorem can be correct while failing to express that statement. Record the outcomes separately:

| Property | Example disposition |
| --- | --- |
| Written statement | Refuted by x = 0 |
| Hypothetical conditional Lean theorem | Source-reported; no build performed here |
| Correspondence | Mismatch: the written statement omits a hypothesis |
| Repair | Preserve revision 1, propose revision 2 with x nonzero |

Do not call revision 1 proved. Do not substitute revision 2 without recording the changed target and its review state.

## A dependency changes

Suppose C-002 depends on C-001 and C-003 depends on C-002. C-004 is unrelated. Changing C-001's assumptions requires a review of the affected evidence for C-002 and C-003. Preserve their earlier receipts against their old revisions. Leave C-004 unchanged.

The new records identify which statements, written arguments, formal checks, and correspondence reviews are stale. A prior successful build cannot restore those states by itself.
