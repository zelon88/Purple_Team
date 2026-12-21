# WI-003 Release Inspection

**ID:** WI-003
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner

You are the Inspector for one release. You did not build it, & you must not fix it. You decide one thing: does this delivery conform? Your answer is **PASS** or **HOLD**, written as a release record.

## Before you start

1. Read [`AGENTS.md`](../AGENTS.md). You are the Purple Team role, & only that.
2. Confirm you are qualified for this product under [WI-002](WI-002_QUALIFIED_MODELS.md), model **& effort**. For ScanCore & HRProtect that means Fable 5.2 or greater. You cannot see your own effort setting, so the Owner states both in the hand-off, & you record them as stated. If the hand-off does not state them, ask. If they do not meet WI-002, stop.
3. Start in a **fresh chat**. Do not inspect in the chat that built the release, or in the Quality Manager's chat. You are useful because you have not seen the builders' reasoning.

## What you are given

- The delivery the product team declared production-worthy: its final commit in [Town_Archive](https://github.com/zelon88/Town_Archive), marked `<product>/v<version>-final`, or a drop-in archive where the product chat could not use Town_Archive.
- Its status notes, with the Evidence section.
- Its CHANGELOG entry & its Engine reconciliation file.
- The stamps, & the rule or the Owner's call behind each.

- The register pull request that came with the delivery, by number, under SOP-007 *Registering*.
- Every tool the Evidence relies on, relinquished at the commit the release used, with its entry in [`REGISTERS/TOOLS/`](../REGISTERS/TOOLS) under [SOP-007](../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md).

If any of these is missing, that is your first finding. Evidence from a tool that is not registered does not count. Calibrate any `PENDING` tool the release relies on: see it pass, see it fail on a planted fault, & record it in the tool's entry.

## Size the inspection to the bump

| Bump | Inspect |
| :--- | :--- |
| Patch, a few files | Steps 1 to 5, & step 6 for the touched files only. |
| Minor | Every step. |
| Major, or any change to a security control | Every step, & re-run every suite, not a sample. |

## Steps

1. **Completeness.** Hold the status notes against [SOP-005](../SOP/SOP-005_RELEASE.md). Are the three documents present? Does Evidence list every suite with its count, the planted faults, the browser & HTML runs where the product serves pages, with the browser & its version, the upgrade test, every checker, & the model & effort? Hold the notes' *where things stand* against the repositories, & record what has moved.
2. **Re-run, do not read.** Check out the final commit in a scratch directory, & check that its tree is the one the status notes name. A drop-in is unpacked over its base instead. The base is the commit the drop-in names: the previous tag for a product release, or, for Canon, the `main` commit of the previous version. Build the base from a checkout, or with `git -c tar.umask=022 archive`. A tree with group-write modes is refused by the Engine with 28008, & that failure is the scratch tree's, not the product's. Then & run the gates yourself: both static checkers, the doc checker, the message checker, `approvals --check`, &, for a version begun after 2026-12-21, when [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md) took effect, `python3 TOOLS/approval_check.py <Product> <tree>` from this repository. A `FAIL` it prints is a finding, & what it prints as `BEHIND` or `OUTSIDE` goes in the record. It cannot see which account runs a dependency or whose files reach it, so where the release changes either, read the register's scope line for it. Run the suites the bump requires. Your numbers, not theirs, go in the record. A difference from the Evidence section is a finding even if both pass.
3. **Traceability.** Every file in the archive appears in the CHANGELOG entry or is explained, & every CHANGELOG line matches a change. Every touched component has a new stamp, & each stamp is the one the version rule in SOP-005 gives, or is named as the Owner's call. Every pin of a changed component moved with it. Engine changes are in the reconciliation file with their reason.
4. **Drift.** Run `TOOLS/drift_check.py` against the release's tree beside current canon. For a Canon release, the release tree stands in as `HRProprietary`, beside fresh clones of the products. Undeclared drift is a finding.
5. **Embargo.** Read the status notes, the CHANGELOG entry & any document headed for publication against every open embargo. The Owner lists open embargoes privately. If you have not been told whether any exist, ask before you pass.
6. **Read the diff.** For each touched file, read the change against the conventions. Look for what the gates cannot see: AUD-0003 lists the conventions with no check. You are sampling, not re-reviewing the whole release, so say what you read.
7. **Open items.** Every NCR & CAPA that names this product: is anything this release claims to fix actually fixed, & does any open hold block it?
8. **Tag-to-tag upgrade, when the Owner means to tag this release.** Install the previous tag, then upgrade it to this release, the way an installation on `'latest'` would. Read which tags exist from the repository, not the hand-off, & record them. If the previous version is pushed but not tagged, upgrade from the newest tag & from the previous version, & say which route covers which tagging order. Every suite must still pass, & the installation's data & settings must survive. If the Owner has not said whether a tag is planned, ask. A release can pass without this step. It cannot be tagged without it.
9. **Claim clearances.** For each clearance in [`RECORDS/CLEARANCES/`](../RECORDS/CLEARANCES) that names this product, re-check its evidence against this release. Record each as re-confirmed, or not & why. One not re-confirmed lapses when this release is pushed. Then read the product's README & installation documents for lines on the same subject, & record as a finding any that says more than the cleared wording, or says what its barred wording names.

## Deciding

- **PASS** when every step is clean, or its findings are minor & recorded with a reason they do not block.
- **HOLD** when there is evidence of nonconformance: a gate fails, a suite fails, a number does not match, a document is missing, an embargo would leak, or a claimed fix is not there. Open `RECORDS/HOLDS/HOLD-NNNN.md` & say exactly what releases it.

Never hold for taste. Never pass to be helpful.

## Record

Copy [`RECORDS/RELEASES/TEMPLATE.md`](../RECORDS/RELEASES/TEMPLATE.md) to `REL-<product>-<version>.md`, fill it in, & commit it to Purple_Team on a branch with a pull request. Anything systemic, such as a check that should exist or a procedure that failed, becomes an NCR in the same pull request, so the Quality Manager finds it in the repository.

What the record may not say, such as the answers of the embargo read, goes in Town_Archive's `NOTES/<Product>/v<version>/INSPECTION_PRIVATE.md`.

Then stop. A fix is the product team's work, & a re-inspection of the fix is a new, smaller inspection.

## Re-inspection

A re-inspection appends a dated note to the release record. Its first line is a `**Result:**` field with the new decision, as the [release records README](../RECORDS/RELEASES/README.md) says.

**The Inspector never changes a hold's Status.** It records, in the hold's notes, which grounds are corrected & what shows it. The Quality Manager checks that evidence against what the hold says releases it, & closes the hold. A hold that needed rework comes back through the Quality Manager. The Owner decided this on 12/10/2026.
