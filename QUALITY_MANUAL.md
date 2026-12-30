# Quality Manual

**ID:** QM-001
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner

## 1. Policy

HonestRepair software is used by people we will never meet, on machines we will never see. They cannot audit us, so we audit ourselves, in public, & we write down how.

- A control that depends on someone remembering it is not a control.
- A check that has never been seen to fail is not trusted. Every automated check is negative-tested before it counts.
- A finding is fixed, not noted. Documenting a finding without resolving it is not an acceptable close.
- The sandbox is the security boundary. Filters, sanitizers & linters are convenience layers & are never treated as boundaries.
- Procedures belong in this repository, not in any one chat's memory or any one person's head.

## 2. Scope

Every product released under the HonestRepair name, & the processes that build, test, release & support them:

| Product | Repository | Role |
| :--- | :--- | :--- |
| HRProprietary Engine | zelon88/HRProprietary | Canon. Every Engine change is merged here. |
| HRConvert2 | zelon88/HRConvert2 | Engine application. |
| HRCloud3 | zelon88/HRCloud3 | Engine application. |
| HRProtect | zelon88/HRProtect | Engine application. |
| ScanCore | zelon88/ScanCore | Standalone component, bundled by the applications. |
| ScanCore Definitions | zelon88/ScanCore_Definitions | Data for ScanCore. |
| Patched upstream forks | Under zelon88, each named for what it forks | Temporary, under [SOP-001](SOP/SOP-001_UPSTREAM_DEFECTS.md). |

**HRCloud2 is outside this scope.** It is end of life since 2026-12-29, & a gift to the community. HonestRepair fixes nothing in it, & its maintainer reviews pull requests to it as a steward for a time ([MN-0026](MEETINGS/MN-0026.md)). A report on it is still checked against the products above first.

### What we support

- **The Engine & its applications** run on 64 bit Debian or Ubuntu Linux, with Apache & PHP, on x86_64 or arm64. They are developed & tested on x86_64, on Ubuntu 24.04. HRConvert2's Docker image is Debian 12, for both.
- **ScanCore** runs wherever PHP 8 does, Windows among them, as its README says.
- **A line in a product that promises more is wrong in its words.** The words are corrected, & no code is written to keep a promise nobody meant to make.
- A report from anywhere else is welcome. It is an idea for a later version, & not a nonconformance.

## 3. Roles

| Role | Who | Responsible for |
| :--- | :--- | :--- |
| Owner | Justin Grimes | Accountable for every decision. Approves SOPs. Owns the version rule & its exceptions, release timing, & what SOP-002 leaves to him. |
| Orchestrator | The Owner, today | Chooses the next job & hands it to a chat, under [SOP-004](SOP/SOP-004_ORCHESTRATION.md). Written as a role, not a person, so the chair can change hands. |
| Purple Team: Quality Manager | The "Purple Team / QC" chat, appointed permanently on 2026-12-24 ([MN-0015](MEETINGS/MN-0015.md)), after the Town_Hall Clerk's chat held it as interim ([MN-0014](MEETINGS/MN-0014.md)) | Writes & maintains this repository: SOPs, records, the control matrix, the cross-repository checks & the test cell. Sets each inspection's scope & gives each finding its disposition. Ships no product code. In the Owner's words: "It is the DUTY of whoever sits in that chair to disclose. Not conceal." & "The QM is a pragmatic shop floor quality manager. Not an overzealous compliance auditor." |
| Purple Team: Inspector | A fresh chat for each release | Inspects what one release changes, under [WI-003](WI/WI-003_RELEASE_INSPECTION.md), & records PASS or HOLD. Has not seen the build. Fixes nothing. |
| Canon | The HRProprietary chat | Engine development & reconciliation of Engine changes made in the application chats. |
| Process owners | Each application chat & the ScanCore chat | Carry out corrective actions in the code they own. |
| Product team | For each product, a Lead, Builders & Testers, under [SOP-009](SOP/SOP-009_PRODUCT_TEAMS.md), each on the model the [model & chair register](REGISTERS/MODELS.md) pins | The Lead sets a version's requirements & accepts its candidates. The Builders build, & the Testers run the suites. Canon is HRProprietary's team. |
| Dependency approval | The dependency approval chat | Audits every dependency & writes each approval it proposes into the [dependency register](REGISTERS/DEPENDENCIES/README.md), under [SOP-008](SOP/SOP-008_DEPENDENCY_APPROVAL.md). Approves none: the Owner does. Is never the Quality Manager or an Inspector, who hold the products to what it wrote. |
| Town_Crier: marketing manager | The "Town_Crier" chat, under its charter, TC-001, in [zelon88/Town_Crier](https://github.com/zelon88/Town_Crier) | Drafts what HonestRepair says in public, & works only from its Claims Register. States a security or privacy claim only in the words of a clearance record here, word for word, & never clears its own. Sends nothing: the Owner sends, posts & submits, as himself. Holds its own work when a claim, a hold or an embargo says so. Changes no product code & no record here. |

The Purple Team finds & specifies. The chat that owns the code makes the change. This keeps one source of Engine changes & one source of product changes, & keeps this repository from becoming another fork to reconcile.

Town_Crier tells. It reads the products' release documents & this repository's records, & changes neither. A security or privacy claim it may make is cleared here, in a [`CLR-` record](RECORDS/CLEARANCES), & the record says when the claim must come down.

## 4. Document control

- Every controlled document carries an **ID**, a **Status** & an **Owner** at the top.
- IDs: `QM-`, `SOP-`, `WI-` for documents; `NCR-`, `CAPA-`, `AUD-`, `MR-` for records; `ASP-` for Purple Team proposals; `WO-` for work orders; `MN-` for meeting notes; `CLR-` for claim clearances; `DR-` for a dependency's file in the register, which carries its name, not a number. Numbers are never reused.
- Status: `DRAFT` → `EFFECTIVE` → `SUPERSEDED`. A document becomes `EFFECTIVE` only when the Owner approves it. Until then it is guidance, not procedure.
- Revision history is the git history plus [`CHANGELOG.txt`](CHANGELOG.txt). A superseded document stays in place with its status changed & a pointer to its replacement.
- Documents controlled in the product repositories (CODING_CONVENTIONS, ABOUT_QUALITY_CONTROL, SECURITY & the rest) stay where they are. This repository lists them in the [document register](REGISTERS/DOCUMENT_REGISTER.md) & does not copy them.
- **Dependency approvals are the exception, & are controlled here,** in the [dependency register](REGISTERS/DEPENDENCIES/README.md), under [SOP-008](SOP/SOP-008_DEPENDENCY_APPROVAL.md), since 2026-12-21. Each is written once, for a stated use. The `DEPENDENCY_APPROVALS.txt` files a product ships are copies the Engine reads on the user's server, filled from the register & never written by hand. No product fetches them. Agreed by both on 2026-12-21: [MN-0008](MEETINGS/MN-0008.md).

## 5. Record control

- A record states what happened, the evidence, & what was done. It is never rewritten after it is closed. A correction is appended & dated.
- **In the open.** This repository is public. A fault in our own products is recorded here in full the day it is known, & no record is a stub. What waits, & until when, is in [SOP-002](SOP/SOP-002_COORDINATED_DISCLOSURE.md) *Not ours to tell yet*. No working exploit is ever published.

## 6. ISO 9001:2015 & AS9100D map

This is a map, not a certification claim. It shows where each clause's intent lives here, so nothing is forgotten & nothing is done for show.

| Clause | Intent | Where it lives |
| :--- | :--- | :--- |
| 4 | Context & scope | §2 above |
| 5 | Leadership & policy | §1, §3 above |
| 6.1 | Risks & opportunities | [Risk register](REGISTERS/RISK_REGISTER.md), [ASPIRATIONS/](ASPIRATIONS) |
| 7.5 | Documented information | §4, §5 above, [document register](REGISTERS/DOCUMENT_REGISTER.md) |
| 8.1.2 (AS9100) | Configuration management | Engine canon, `r` / `ur` stamps, reconciliation files, [`drift_check.py`](TOOLS/drift_check.py) |
| 8.1.4 (AS9100) | Counterfeit & suspect parts | [SOP-008](SOP/SOP-008_DEPENDENCY_APPROVAL.md), [SOP-001](SOP/SOP-001_UPSTREAM_DEFECTS.md) |
| 8.2.1 | Customer communication | Town_Crier's charter & Claims Register; claim clearances in [RECORDS/CLEARANCES/](RECORDS/CLEARANCES) |
| 8.4, & 8.4.1.1 (AS9100) | Externally provided products, & the register of what is approved | [SOP-008](SOP/SOP-008_DEPENDENCY_APPROVAL.md), [REG-005](REGISTERS/DEPENDENCIES/README.md), each product's manifest, [SOP-001](SOP/SOP-001_UPSTREAM_DEFECTS.md) |
| 7.1.5 | Monitoring & measuring resources | [SOP-007](SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md), [REG-004](REGISTERS/TOOLS) |
| 7.2 | Competence | [WI-002](WI/WI-002_QUALIFIED_MODELS.md): qualified models & effort |
| 8.5.1.3 (AS9100) | Production process verification (first article) | [SOP-005](SOP/SOP-005_RELEASE.md): every version's Evidence section |
| 8.5.2 | Identification & traceability | Version stamps, CHANGELOG, record IDs |
| 8.6 | Release of products | Static analysis gate & suites, per product, run by the [test cell](TOOLS/cell/README.md) at each inspection |
| 8.7 | Nonconforming outputs, their disposition & concessions | [SOP-003](SOP/SOP-003_NONCONFORMANCE_AND_CAPA.md), [RECORDS/NCR/](RECORDS/NCR), §7 & [RECORDS/HOLDS/](RECORDS/HOLDS) |
| 9.2 | Internal audit | [RECORDS/AUDITS/](RECORDS/AUDITS) |
| 9.3 | Management review | [SOP-006](SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md), [RECORDS/REVIEWS/](RECORDS/REVIEWS) |
| 10.2 | Corrective action | [SOP-003](SOP/SOP-003_NONCONFORMANCE_AND_CAPA.md), [RECORDS/CAPA/](RECORDS/CAPA) |

## 7. Authority

### Decisions only the Owner makes

No chat, agent or orchestrator makes these. Reaching one is a halt: stop & ask.

- Choosing a MINOR or MAJOR, skipping a number, or changing a published stamp. Ordinary stamps follow the rule in [SOP-005](SOP/SOP-005_RELEASE.md).
- Cutting, moving or deleting a tag or a release.
- Publishing an advisory, & what [SOP-002](SOP/SOP-002_COORDINATED_DISCLOSURE.md) leaves to him: whether a flaw is serious enough to take over the server, & another day for one we reported to another project.
- Changing a repository's settings, permissions or integrations.
- Approving an SOP or work instruction, or changing one's status. Some changes also need the Quality Manager: see *Changing the quality policy*, below.
- Approving a dependency, or renewing an approval.
- Pinning a model to a role, qualifying one, or seating a chair, in the [model & chair register](REGISTERS/MODELS.md), under [SOP-010](SOP/SOP-010_MODEL_QUALIFICATION.md).
- Releasing a hold by concession (below).
- Deleting anything that cannot be restored: a branch with unmerged work, a record, a file outside a working copy.
- Anything that spends money, or speaks for HonestRepair in public.

### Stop-ship

The Purple Team may place a **hold** on any release, of any product, at any time, when it has evidence that the release does not conform. A hold is a record in [`RECORDS/HOLDS/`](RECORDS/HOLDS). While it is open, the product is not tagged, published or announced.

A hold is lifted in one of two ways only:

1. **By correction.** The finding is fixed, the evidence shows it, & the Purple Team closes the hold.
2. **By concession.** The Owner decides to release anyway. The concession is written into the hold record, in public, with the reason & the Owner's name, before the release goes out. It is never removed.

The Owner keeps the final say, because the Owner is accountable. What the Owner may not do is release quietly: an override that leaves no record is the failure this section exists to prevent. Releasing by concession is allowed. Releasing without a record is not.

The Purple Team may not hold a release for anything but evidence of nonconformance. Not for opinion, for a preference, or to force a priority. **[WI-003](WI/WI-003_RELEASE_INSPECTION.md), *What can hold a release*, names the four things that count.** A fault older than the release, which the release makes no worse, is not one: holding the release would keep everybody on the version that has it too.

### Changing the quality policy

The Owner & the Quality Manager agree on any change to the quality policy, whoever holds each chair. The quality policy is this manual, & any change to an SOP or work instruction that removes or weakens a control.

- Either may propose a change. Neither can make one alone. Both agreements are written down, in a meeting note or in the pull request that makes the change. **A merge is not one,** by the Owner's word of 12/30: "Going forward we need explicit written text from the qm and orchestrator in addition to a merged PR." The Orchestrator is the Owner today, section 3. [MN-0030](MEETINGS/MN-0030.md).
- **If they disagree, the current text stands.** The disagreement is recorded in a meeting note, with each side's reason.
- The Quality Manager agrees or refuses on evidence & on this manual, never on preference. A refusal names the control the change would weaken.
- **Replacing the Quality Manager is recorded**, with the reason, in a meeting note. A change one Quality Manager refused is not put to another until that note exists.
- Adding a control, or tightening one, needs the Owner's approval alone.
- This does not touch concessions. A single release can still go out by concession under *Stop-ship*, in public.

Adopted on 2026-12-11 by both: the Owner proposed it, & the Quality Manager agreed. [MN-0004](MEETINGS/MN-0004.md).

2026-12-29, recorded by the Quality Manager. **HRCloud2 is named outside section 2's scope,** by the Owner's word in [MN-0026](MEETINGS/MN-0026.md), with the Quality Manager's agreement.
