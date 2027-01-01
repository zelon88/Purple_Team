# Model & Chair Register

**ID:** REG-006
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-29, approved by the Owner

**In force from 2026-12-29,** with [SOP-009](../SOP/SOP-009_PRODUCT_TEAMS.md) & [SOP-010](../SOP/SOP-010_MODEL_QUALIFICATION.md), approved by the Owner, [MN-0024](../MEETINGS/MN-0024.md). Drafted by the Quality Manager on 2026-12-26 from the records each row names. Where a fact is not on record, the row says *to be declared*, & the chair declares it in its next note or commit.

Each model is qualified for a role under SOP-010, each role & product is pinned to one qualified entry, & each chair, a chat that holds a role for more than one run, has an ID. Only the Owner changes a row, by merging it.

## Models

| ID | Model & effort | Role | Status | How | Expires |
| :--- | :--- | :--- | :--- | :--- | :--- |
| M-001 | Claude Opus 5.5, maximum | Quality Manager | `QUALIFIED` | By record: QM-0001, & QM-0003, whose probation the Owner ended in [MN-0019](../MEETINGS/MN-0019.md) | 2028-01-01 |
| M-002 | Claude Opus 5.5, maximum | Lead | `PENDING` | No Lead has worked yet. The first version a Lead accepts is read in full by the Quality Manager | |
| M-003 | Claude Opus 5.5, maximum | Inspector | `QUALIFIED` | By the Owner's rule, [MN-0022](../MEETINGS/MN-0022.md) & [MN-0025](../MEETINGS/MN-0025.md): it inspects what Opus 5.6 builds, so that no model judges its own. Its record: 13 inspections, [WI-002](../WI/WI-002_QUALIFIED_MODELS.md)'s figures, & four grounds its inspections passed that Opus 5.6 held ([MN-0011](../MEETINGS/MN-0011.md)). That is the risk the rule takes, & the Owner's hand test & the Quality Manager's reading stand beside it | 2028-01-01 |
| M-004 | Claude Opus 5.5, maximum | Dependency approval, claim clearance, plumbing & the Clerk | `QUALIFIED` | By record: the dependency register, the `CLR-` records, the release gate & Town_Hall | 2028-01-01 |
| M-005 | Claude Opus 5.6, maximum | Builder | `PENDING` | Its record so far: canon v5.2.1 & HRConvert2 v4.5.0, each built on it & each passed by an inspection on Opus 5.5, as [MN-0022](../MEETINGS/MN-0022.md) has it: [REL-HRProprietary-v5.2.1](../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md) & [REL-HRConvert2-v4.5.0](../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md). It qualifies by record when a release it built under SOP-009 passes its inspection on Opus 5.5, with no hold for a fault it made. HRConvert2 v4.5.1 is the first | |
| M-006 | Claude Opus 5.6, maximum | Inspector | `RETIRED` | On 2026-12-29, pinned nowhere: Opus 5.5 does every role but building, [MN-0024](../MEETINGS/MN-0024.md) & [MN-0025](../MEETINGS/MN-0025.md). Its record stays, for the inspections it did: [MN-0011](../MEETINGS/MN-0011.md), three releases built on Opus 5.5 held on twelve grounds, four of which Opus 5.5 inspections had passed | |
| M-007 | Claude Opus 5.6, maximum | Tester | `RETIRED` | On 2026-12-29, before any Tester worked. [MN-0024](../MEETINGS/MN-0024.md) pins the Tester to Opus 5.5, M-011 | |
| M-008 | Claude Opus 5.6, maximum | Quality Manager | `NOT QUALIFIED` | By record: QM-0002. [AUD-0005](../RECORDS/AUDITS/AUD-0005_OPUS_5_6_QM_PUSHES.md), [NCR-0084](../RECORDS/NCR/NCR-0084.md) & [CAPA-0006](../RECORDS/CAPA/CAPA-0006.md) | |
| M-009 | Claude Fable 5.2, maximum | ScanCore & HRProtect, in every role but the Quality Manager's | `QUALIFIED` | By record: HRProtect v1.0.0 & v1.0.1, each built & inspected on it, & each passed | 2028-01-01 |
| M-010 | Claude Sonnet, the latest, extra | Town_Crier | `QUALIFIED` | The Owner's choice, WI-002's note of 2026-12-12. It writes no code & ships nothing, & every claim it makes is cleared word for word. The one pin that names no single model | 2028-01-01 |
| M-011 | Claude Opus 5.5, maximum | Tester | `PENDING` | No Tester has worked yet. The Owner pinned the Tester to it in [MN-0024](../MEETINGS/MN-0024.md): Opus 5.6 builds, & Opus 5.5 does every other role. Its first release is its qualification, under SOP-010 | |

## Pins

| Product or work | Lead | Builder | Tester | Inspector |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary, canon & HRDyno | M-002 | M-005 | M-011 | M-003 |
| HRConvert2 | M-002 | M-005 | M-011 | M-003 |
| HRCloud3 | M-002 | M-005 | M-011 | M-003 |
| ScanCore & HRProtect | M-009 | M-009 | M-009 | M-009 |

The Quality Manager is pinned to M-001, the dependency approval chat, claim clearances, plumbing & the Clerk to M-004, & Town_Crier to M-010.

## Chairs

| ID | Role | Product or work | Model & effort | Since | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| QM-0001 | Quality Manager | Purple_Team | Claude Opus 5.5, maximum | The week of 2026-12-07 | `RETIRED` on 2026-12-21, when the chat moved to Opus 5.6 in place |
| QM-0002 | Quality Manager | Purple_Team | Claude Opus 5.6, maximum | 2026-12-21 | `RETIRED` on 2026-12-24, by the Owner. [MN-0014](../MEETINGS/MN-0014.md) & [MN-0015](../MEETINGS/MN-0015.md) |
| QM-0003 | Quality Manager | Purple_Team | Claude Opus 5.5, maximum | 2026-12-24 | `ACTIVE`. `session_01EZy3CdCzLyHR9STMV9bMk4` |
| LEAD-0001 | Lead | HRConvert2 | Claude Opus 5.5, maximum | 2026-12-29 | `ACTIVE`, seated by the Owner: [MN-0023](../MEETINGS/MN-0023.md). Its session is in the first lines of Town_Archive's `NOTES/HRConvert2/LEAD.md` |
| LEAD-0002 | Lead | HRProprietary, canon & HRDyno | Claude Opus 5.5, maximum | 2026-12-31 | `ACTIVE`, seated by the Owner's word of 11:11 PM EST on 12/31 & the merge of this row, for [WO-0027](../WORK_ORDERS/WO-0027_CANON_V522.md). It is canon's chat that was BUILD-0001, moved to Opus 5.5 in place. Its session is in the first lines of Town_Archive's `NOTES/HRProprietary/LEAD.md` |
| BUILD-0001 | Builder | HRProprietary, canon | Claude Opus 5.6, maximum, by its notes | *to be declared* | `RETIRED` on 2026-12-31, when the Owner moved its chat to Opus 5.5 in place & made it LEAD-0002. Its commits name no model |
| BUILD-0002 | Builder | HRConvert2 | Claude Opus 5.6, maximum, by its notes | *to be declared* | `RETIRED` on 2026-12-29, by the Owner, for a new team: [MN-0023](../MEETINGS/MN-0023.md). He had promoted it to HRConvert2's Lead on 2026-12-25, before these rules. Its commits name no model |
| BUILD-0003 | Builder | HRCloud3 | Claude Opus 5.6, maximum | *to be declared* | `ACTIVE`. `session_01EZy3CeZtUKspafuUZqQcYB` |
| BUILD-0004 | Builder | HRProtect | Claude Fable 5.2, maximum | *to be declared* | `ACTIVE`. `session_01EZy3CakrfUbeggsF3FN3aj` |
| BUILD-0005 | Builder | HRDyno, in canon | Claude Opus 5.6, maximum, by its notes | *to be declared* | `ACTIVE` |
| BUILD-0006 | Builder | ScanCore | Claude Fable 5.2, maximum | *to be declared* | `ACTIVE` |
| BUILD-0007 | Builder | HRConvert2 | Claude Opus 5.6, maximum | 2026-12-29 | `ACTIVE`, seated by the Owner: [MN-0023](../MEETINGS/MN-0023.md), [MN-0027](../MEETINGS/MN-0027.md). Its session is in the first lines of Town_Archive's `NOTES/HRConvert2/v4.5.1/STATUS.md` |
| BUILD-0008 | Builder | HRProprietary, canon | Claude Opus 5.6, maximum | 2027-01-01 | `ACTIVE`, seated by the Owner's merge of this row, for [WO-0027](../WORK_ORDERS/WO-0027_CANON_V522.md). Its prompt is Town_Archive's `NOTES/HRProprietary/v5.2.2/BUILDER_PROMPT.md`, & its session goes in the first lines of `NOTES/HRProprietary/v5.2.2/STATUS.md` |
| DEPS-0001 | Dependency approval | Every product | *to be declared* | *to be declared* | `RETIRED` on 2026-12-25: [MN-0017](../MEETINGS/MN-0017.md), the 2026 Dependency Audit |
| DEPS-0002 | Dependency approval | Every product | Claude Opus 5.5, maximum, by its notes | 2026-12-25 | `ACTIVE`. Its commits name no model |
| CLERK-0001 | Clerk | Town_Hall | Claude Opus 5.5, maximum | 2026-12-25 | `ACTIVE`, by the Owner's word of 12/25, in Town_Hall's charter. `session_01EZy3CdarjrkYVBhKfUBGyz` |
| CRIER-0001 | Marketing manager | Town_Crier | Claude Sonnet 5.5, extra | 2026-12-10 | `ACTIVE`, since its first commits to Town_Crier. `session_01EZy3CdJ4waYRNS6qrfkyEe` |

LEAD-0001 is the first Lead. A Lead is seated by a row here, which the Owner approves by merging.

**Two chairs named no model in their commits,** BUILD-0001 & DEPS-0002, so their model is known only from their notes. [SOP-009](../SOP/SOP-009_PRODUCT_TEAMS.md) *Who a chat is* asks every commit to name it.

2026-12-29, drafted by the Quality Manager. **HRConvert2's new team,** by [MN-0023](../MEETINGS/MN-0023.md): BUILD-0002 retired, LEAD-0001 seated & BUILD-0007 to come. M-005 names its two releases, each passed by an inspection on Opus 5.5.

2026-12-29, recorded by the Quality Manager. **In force,** approved by the Owner, [MN-0024](../MEETINGS/MN-0024.md). The Tester is pinned to M-011, Opus 5.5, & M-007 retires unused.

2026-12-29, recorded by the Quality Manager. **No keys,** [MN-0025](../MEETINGS/MN-0025.md). The Inspector is pinned to M-003, Opus 5.5, with nothing that waits for a signing, & M-006 retires. M-005 qualifies by a release it builds under SOP-009.

2026-12-29, recorded by the Quality Manager. **BUILD-0007 is seated,** by the Owner on 12/29, on Claude Opus 5.6 at maximum effort, & declared its session in the first lines of its status notes. HRConvert2 v4.5.1 is the release M-005 qualifies by.

2026-12-30, recorded by the Quality Manager. **CLERK-0001's row gives its session & its day,** [MN-0029](../MEETINGS/MN-0029.md). Its commits to Town_Hall since 12/25 are by "Clerk CLERK-0001 (Claude Opus 5.5)" & name that session. They name no effort, which SOP-009 *Who a chat is* also asks.

2026-12-30, recorded by the Quality Manager. **CRIER-0001's row gives its model, session & day,** at the Owner's ask of 2:49 PM EST, from its commits to Town_Crier since 12/10. They name no effort, which SOP-009 *Who a chat is* also asks. A move to another Sonnet is a new chair, CRIER-0002, as SOP-009 asks.

2026-12-31, drafted by the Quality Manager. **Canon's Lead is LEAD-0002,** by the Owner's word of 11:11 PM EST, with [WO-0027](../WORK_ORDERS/WO-0027_CANON_V522.md), canon's one order. Canon's Builder is his to seat: BUILD-0001, or a new chair, as HRConvert2's team began with BUILD-0007.

2026-12-31, recorded by the Quality Manager. **LEAD-0002 is canon's chat that was BUILD-0001,** moved to Opus 5.5 in place by the Owner, as QM-0002 became QM-0003: "I'm keeping build 0001", at 11:35 PM EST, "I mean lead 0002", at 11:49 PM, & before midnight, "I changed model to 5.5 and made canons existing chat into lead 0002. Is that salvageable?" It builds nothing from now on. It names in its `LEAD.md` each requirement that touches code it wrote as BUILD-0001, & the Quality Manager reads those with it. Canon's Builder is a new chair on Opus 5.6, once the Owner seats it.
