# SOP-006 Planning & Quality Cycle

**ID:** SOP-006
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-23, approved by the Owner

## Purpose

Features pull the products apart. Every so often, stop & pull them back together.

## Cadence

After each round of releases, & about every two weeks, or when the Owner sees the products drifting.

## Planning

**The plan is what brings everything to one cohesive state:** where each product stands against canon, what is open, & what is next. The Owner, the Quality Manager & Town_Hall make it, under [SOP-004](SOP-004_ORCHESTRATION.md) *Who plans*.

| It lives in | What |
| :--- | :--- |
| [`WORK_ORDERS/`](../WORK_ORDERS) | What each product builds next. One order for each version holds every correction that waits for it. |
| [`ASPIRATIONS/`](../ASPIRATIONS) | What is not decided yet. |
| [`MEETINGS/`](../MEETINGS) | What was agreed, in whose words. |
| Town_Archive's `NOTES/<Product>/PLAN_PRIVATE.md` | The working detail of a plan. What is wrong in our products is in its record here, & not only there. |

**At the end of each round, the Quality Manager sweeps the records:** every open NCR, CAPA, work order, aspiration, risk & control is read, & closed, moved or left with a line that says why. A report of ours to another project whose day has come is told, under [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md).

**A management review** looks at the quality system itself, once in each season of renewals, November & December, or when the Owner calls one. It is an `MR-` record in [`RECORDS/REVIEWS/`](../RECORDS/REVIEWS).

## Quality passes

Each product team runs a comprehensive pass. **No features** unless a fix requires one. Test, review, improve, measure, fix.

The Purple Team collects the results, opens NCRs for what reached a release, & checks that every finding is fixed rather than noted.

## Hunting older faults

**Between releases, while nobody waits.** An Inspector looks only at what a version changes ([WI-003](../WI/WI-003_RELEASE_INSPECTION.md)), so this is where everything else is looked at.

- **Once a cycle, for each product,** the Quality Manager or a fresh chat hunts, in the [test cell](../TOOLS/cell/README.md), on the version people run.
- **It starts from what the Inspectors saw & did not pursue** since the last hunt. Then it takes the part of the product longest without one: an upgrade, a restore, a disk that fills, an hour with no network.
- **What it finds gets a disposition,** under [SOP-003](SOP-003_NONCONFORMANCE_AND_CAPA.md), & goes into the next version's order. It holds nothing.
- It leaves an `AUD-` record: what was hunted, on which version, by which model & effort, & what was found.

## Hand inspection

Each cycle, at least one subsystem, file or component is read in full by hand: every line, every variable, no tools. Only comprehension.

This is not redundant with the checkers. Two checks exist only because a manual pass found what every tool missed: `frame` & `globals`, & a third, `static`, was found the same way at v4.2.4. A hand pass is how the next check gets discovered.

- Record each pass as an `AUD-` record: what was read, at which version, by which model at what effort, & what was found.
- **Whoever reads writes the record.** Where a product chat makes the pass, it writes it from its notes, in the pull request that brings its release's register entries, with every finding in it. The Inspector sees that the record is there, & holds what it says was fixed to the diff. ([NCR-0022](../RECORDS/NCR/NCR-0022.md) item 1.)
- [`REGISTERS/HAND_INSPECTION.md`](../REGISTERS/HAND_INSPECTION.md) keeps the rotation, so coverage builds up over time & the component inspected longest ago is next.
- A finding that a tool could have caught becomes a proposal for that tool.
