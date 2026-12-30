# SOP-006 Planning & Quality Cycle

**ID:** SOP-006
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-25, approved by the Owner in his comment on #141. Marked so on 2026-12-23 without his word, as AUD-0007 F4 found.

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
| Town_Archive's `NOTES/<Product>/PLAN_PRIVATE.md` | The working detail of a plan. What is wrong in our products is in its record here. |

**At the end of each round, the Quality Manager sweeps the records:** every open NCR, CAPA, work order, aspiration, risk & control is read, & closed, moved or left with a line that says why.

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

## Weekly & monthly

Small upkeep between the rounds above, so loose ends are found while they are small. [ASP-0017](../ASPIRATIONS/ASP-0017_WEEKLY_AND_MONTHLY_CHECKS.md).

**Each Monday, by machine, at no quota.** The Monday run of [`checks.yml`](../.github/workflows/checks.yml) shows four lists in its summary, from [`TOOLS/weekly_lists.py`](../TOOLS/weekly_lists.py). They warn, & never fail the run. Anyone may run the tool for the same lists.

- Open records whose last word leaves something to the Owner.
- Open NCRs, holds, CAPAs & audits, & work orders in progress, with no dated note for 14 days.
- Calibrations that expire within 60 days, or have.
- Tags with no passing release record, & passing releases with no tag & no record that says why.

**Each week, by the Clerk,** in Town_Hall: the lists go into the Owner's planner, so he looks in one place. The planner is swept from the tags & records, & any product with two versions unreleased at once in Town_Archive is named.

**Each month, once HRConvert2 v4.5.1 has shipped, one session** of the Quality Manager, or of a fresh chat on its pin:

- It reads the weekly lists, walks Purple_Team for loose ends, & hands the Owner one list of at most ten.
- Each item becomes a small pull request or a work order.
- It changes no SOP, WI or QM-001. A rule it would change goes to the Owner as a pull request of its own.
- It has the quota the Owner sets for it, & stops & reports when that is spent.

**Each month, one aspiration** moves one stage, or a new one is written. Nothing is built in that slot.
