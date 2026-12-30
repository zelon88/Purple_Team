# ASP-0017 Weekly & monthly quality checks that do some of the paperwork

**ID:** ASP-0017
**Status:** SHAPED
**Product:** Purple_Team, with Town_Hall
**Answers:** [NCR-0084](../RECORDS/NCR/NCR-0084.md)'s missing check, that no product has two versions unreleased at once; & records that wait on the Owner unseen
**Discussion:** Town_Hall's `PLANNER.md`, D18, & its journal of 12/30, on the Clerk's branch `clerk/2026-12-29-b`. [MN-0029](../MEETINGS/MN-0029.md)

## As conceived

**The Owner, to the Clerk, early on 12/30:** weekly & monthly quality checks that do some of the paperwork. Once a month the Quality Manager, or its agent, goes through Purple_Team by hand for cleanup items & loose ends. Once a month, a session works on an aspiration, or adds one. Low-hanging fruit that needs no big restructure, in an SOP's form where it fits: "I just don't want QM to get excited and rewrite absolutely everything." **At 2:44 PM, to the Quality Manager:** "I recently discussed some automation ideas with Town hall that i think we should do".

**The Clerk's proposal,** shortened here:

- **Where:** one new section in SOP-006, *Planning & Quality Cycle*. No new SOP, & nothing else rewritten.
- **Weekly, by machine, at no quota:** the Monday run of `checks.yml` lists, warning & never failing:
  - records waiting on the Owner's ruling;
  - open NCRs, holds & CAPAs with no dated note in 14 days, & work orders in progress with no commit in 14 days;
  - calibrations within 60 days of their expiry;
  - tags with no passing release record, & passing releases with no tag.
- **Weekly, by the Clerk:** the planner swept from the tags & records, & any product with two unreleased versions in Town_Archive named.
- **Monthly, by the Quality Manager or a fresh agent, in one session:**
  - it reads the weekly lists, walks Purple_Team for loose ends, & hands the Owner one list of at most ten items;
  - each item becomes a small pull request or a work order;
  - it changes no SOP, WI or QM-001 in that session. A rule it would change goes to the Owner as a pull request of its own.
- **Monthly, the aspiration slot:** one aspiration moves one stage, or one new one is written. It builds nothing.
- **Budget:** the machine checks cost no quota. Each monthly session gets a slice of quota the Owner sets, & stops & reports when it is spent.

## The Quality Manager's view

It fits as the Clerk shaped it, & is Small: one section in SOP-006, & one report in `TOOLS` that `checks.yml` runs each Monday. Three things to settle when it is built:

1. **Where the weekly lists land.** The Monday run's summary is easy to miss. The Clerk reads it into the planner, so the Owner looks in one place, Town_Hall, as he asked for the short-straw board in MN-0029.
2. **"Waiting on the Owner" needs words a tool can find.** Records say it in prose today, such as "is the Owner's to say". The first list starts from those words.
3. **What the machine can read.** The Monday run reads Purple_Team & the products' public tags. Town_Archive is private, so the check for two unreleased versions stays the Clerk's.

## As built
