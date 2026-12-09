# SOP-005 Release & Versioning

**ID:** SOP-005
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

## Purpose

Every number we publish means the same thing: tested, documented & traceable.

## Generations

The methodology itself has a lineage. The Engine's major version counts its generations, which is why canon jumped to 5 when it was first extracted.

| Generation | Era |
| :--- | :--- |
| 1. Genesis | The first engine. |
| 2. Valkyrie | HRConvert2 as a component of HRCloud2. |
| 3. Diablo | Before 2026, before AI. |
| 4. Diablo 2 | With AI, before the Engine was extracted. |
| 5. Diablo 3 | Today: the standalone Engine & thin applications. |

## Versions

- `MAJOR.MINOR.PATCH`, compared numerically, never as strings.
- **Every component whose file changed gets a new version.** The version of each touched component is chosen at release time.
- Numbers usually go in order, but any part may skip for any reason the Owner chooses. A version is a name, not a count.
- The Owner chooses every version. A chat applies the stamp it is given & never bumps one on its own.
- An application's copy of the Engine carries the canon stamp, plus `ur` while it holds unreconciled kits, or `r` once reconciled.

## What every numbered version must have

### 1. The full test suite

Every suite, every time. The Engine is exercised at least ten times per version bump at the product level, & again at its own level in canon.

Running less is allowed only in an emergency, & the status notes must say what was skipped & why. That record is a deviation, & the next version runs everything.

### 2. Three documents

| Document | Purpose | Where |
| :--- | :--- | :--- |
| **CHANGELOG** | Every code change, itemized, terse. Never rewritten. | `Documentation/CHANGELOG.txt`, or `ENGINE_CHANGELOG.txt` in canon |
| **Engine reconciliation** | What this version changed in the Engine & why, so canon can merge it & keep its intent. | `Documentation/ENGINE_RECONCILIATION_<APP>.txt` |
| **Status notes** | The Owner's ledger: what was done, the evidence, what is open, what comes next. | Project docs, published with the product when the Owner chooses |

When a version changes a security control, its status notes come with a short audit & security brief. A brief about an embargoed finding stays private.

### 3. Evidence

The status notes carry an **Evidence** section, which serves as the version's first article inspection. It records:

- each suite & its check count;
- planted faults: how many, how many were caught, & any that needed a new check;
- browser & HTML validation runs, where the product serves pages;
- the upgrade test from the previous version, & any old behaviour it shows;
- every checker's result, & any finding carried forward with its reason;
- the model & effort that did the work. See [WI-002](../WI/WI-002_QUALIFIED_MODELS.md).

## Inspection

A numbered version goes through three hands, in this order:

1. **The product team** works & tests until it declares the version production-worthy, with its three documents & its Evidence.
2. **The Purple Team Inspector**, in a fresh chat under [WI-003](../WI/WI-003_RELEASE_INSPECTION.md), re-runs the gates & suites on that exact archive & records PASS or HOLD in [`RECORDS/RELEASES/`](../RECORDS/RELEASES).
3. **The Owner** tests by hand, then pushes or tags. Something the Owner finds goes back to step 1, & only the change is re-inspected.

The Owner's hand test is acceptance, not inspection, & does not count as testing. A version with an open hold is not pushed, except by concession under the Quality Manual, section 7.

## Delivery

A release is delivered as a cumulative drop-in archive of the files touched since the last tag. Once touched, a file stays in every later archive, so the newest archive supersedes the rest.

## Publishing status notes

Before status notes are published with a product, read them against every open embargo. Status notes record evidence in detail, & evidence can describe an attack. Anything embargoed comes out, or the notes wait. The check that keeps this repository clean, `embargo_check.py`, cannot read prose, so this step is the Owner's.

## Tags

Tagging is the Owner's decision. A security fix waits on Bleeding Edge until it is tagged, while installations on the default `'latest'` channel stay exposed. See R-009.
