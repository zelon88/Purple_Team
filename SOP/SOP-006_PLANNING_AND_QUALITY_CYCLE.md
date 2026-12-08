# SOP-006 Planning & Quality Cycle

**ID:** SOP-006
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

## Purpose

Features pull the products apart. Every so often, stop & pull them back together.

## Cadence

About every two weeks, or when the Owner sees the products drifting.

## The planning document

A sanity check that brings everything to one cohesive state: where each product stands against canon, what is open, what is next. In ISO terms it is the input to management review, & its decisions are recorded in [`RECORDS/REVIEWS/`](../RECORDS/REVIEWS) as an `MR-` record.

## Quality passes

Each product team runs a comprehensive pass. **No features** unless a fix requires one. Test, review, improve, measure, fix.

The Purple Team collects the results, opens NCRs for what reached a release, & checks that every finding is fixed rather than noted.

## Hand inspection

Each cycle, at least one subsystem, file or component is read in full by hand: every line, every variable, no tools. Only comprehension.

This is not redundant with the checkers. Two checks exist only because a manual pass found what every tool missed: `frame` & `globals`, & a third, `static`, was found the same way at v4.2.4. A hand pass is how the next check gets discovered.

- Record each pass as an `AUD-` record: what was read, at which version, by which model at what effort, & what was found.
- [`REGISTERS/HAND_INSPECTION.md`](../REGISTERS/HAND_INSPECTION.md) keeps the rotation, so coverage builds up over time & the component inspected longest ago is next.
- A finding that a tool could have caught becomes a proposal for that tool.
