# WI-002 Qualified Models & Effort

**ID:** WI-002
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

In manufacturing, a special process such as welding or heat treatment is done only by a qualified operator, because the result cannot be fully inspected afterwards. Code written by a model is the same: no test proves the absence of a subtle regression. So the operator is qualified.

## Rules

| Work | Qualified | Effort |
| :--- | :--- | :--- |
| All products, by default | Claude Opus 5.5 or greater | Maximum |
| ScanCore & HRProtect | Claude Fable 5.2 or greater, only | Maximum |

- **No model change mid-cycle.** A change destroys context. Change only between versions, in a new session that starts from the last status notes & reconciliation file.
- **Less than maximum effort** only for a task scoped tightly by a supervisor who knows the code, & never across files the supervisor has not scoped.

## Why

From the Owner's observation across Diablo 2 & Diablo 3: less effort, or a lesser model, has shown lost context, poor documentation, regressions & bugs, & tokens lost to rollback.

## Gathering the evidence

The rule rests on observation, not data. That is an honest place to start, & cheap to improve. Every version's Evidence section records the model, the effort & the number of sessions. Every NCR records the version the defect came from. After a few months, an audit can compare escapes per version against model & effort, & either confirm the rule or refine it.

## Contingency

If a qualified model is unavailable, the work it is qualified for pauses. It does not move to an unqualified model. Access can be withdrawn without warning: Fable & Mythos were suspended from June 12th to July 1st 2026. Plan ScanCore & HRProtect work with that in mind, & keep their status notes current enough that a pause costs nothing but time.
