# SOP-005 Release & Versioning

**ID:** SOP-005
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner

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
- Stamps follow the rule below. The Owner owns the rule, its exceptions & the veto.

### The version rule

1. **The default is the next PATCH, & each part stops at 9.** v4.4.9 is followed by v4.5.0, whatever it holds. No release of ours has had a part of two digits.
2. **Every component whose file changed takes the release's number.** Nothing untouched moves. Four kinds of file have a rule of their own:
   - **A kit example's file** that changed only to move a pin keeps its own stamp. One that changed for more takes canon's number.
   - **A file canon takes from a product byte for byte** keeps the stamp it came with, for as long as it is the same. It takes the release's number when canon changes it.
   - **Files held together by one exact pin,** such as a product's language packs, move together or not at all.
   - **A template** keeps the stamp of the file that is written from it.
3. **Every pin of a changed component moves in the same release:** the Engine's exact pins, both examples, test rows that print versions & README rows. config.php's minimum moves only when a required setting is added or removed.
4. **A MINOR, a MAJOR or a skipped number is the Owner's,** & the work order names it. Without one, rule 1 applies.
5. **The status notes name each stamp & the rule that gave it.** The Owner can change any stamp with a word before the push. A stamp changed after inspection is re-inspected for its version rows & pins only.
6. **Only Canon advances the Engine's number.** A product chat's copy of the Engine keeps the canon number it started from, with `ur` appended. Canon numbers the merged Engine by this same rule when it reconciles. Each file follows its own number, the one canon's copy of that file carries, not the kit's: an Authentication Core taken at v5.1.1 & changed reads v5.1.1ur, whatever engine.php reads. An Engine document a product changes takes `ur` as code does. **So does a file taken from a candidate of canon's.** One taken whole from canon's final keeps canon's stamp, so there is one copy of it & it is inspected once ([MN-0013](../MEETINGS/MN-0013.md)).

Still the Owner's alone: a MINOR or MAJOR, a skipped number, re-stamping anything published, release timing & disclosure timing.
- An application's copy of the Engine carries the canon stamp, plus `ur` while it holds unreconciled kits, or `r` once reconciled.

## What every numbered version must have

A version is tested in full, & its documents are finished, only after the Owner's design freeze, which comes **before** testing, under [SOP-004](SOP-004_ORCHESTRATION.md). A team may build on the stamp its order gives.

### 1. The full test suite

Every suite, every time. The Engine is exercised at least ten times per version bump at the product level, & again at its own level in canon.

Running less is allowed only in an emergency, & the status notes must say what was skipped & why. That record is a deviation, & the next version runs everything.

### 2. Three documents

| Document | Purpose | Where |
| :--- | :--- | :--- |
| **CHANGELOG** | Every code change, itemized, terse. Never rewritten. | `Documentation/CHANGELOG.txt`, or `ENGINE_CHANGELOG.txt` in canon |
| **Engine reconciliation** | What this version changed in the Engine & why, so canon can merge it & keep its intent. | `Documentation/ENGINE_RECONCILIATION_<APP>.txt`. For Canon, which reconciles rather than being reconciled: the version's section in `DEVELOPMENT_NOTES.txt` & the status notes. |
| **Status notes** | The Owner's ledger: what was done, the evidence, what is open, what comes next. | `NOTES/<Product>/v<version>/STATUS.md` in [Town_Archive](https://github.com/zelon88/Town_Archive), the private development repository, published with the product when the Owner chooses. Notes from before 2026-12-18 are Project docs. |

When a version changes a security control, its status notes come with a short audit & security brief. What it says of a fault of ours is in that fault's record too, in the open, under [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md).

**The status notes also name**

- every work order & record the version carries;
- every host the documented install & the tests reach, so that the Inspector's workspace is allowed them first;
- each defect seen & set aside, with each document of this release that speaks to it, & whether that line is still true. A line that is not is this release's to correct.

A document promises no more than the release does. A correction's words are as wide as what was corrected, & no wider ([NCR-0072](../RECORDS/NCR/NCR-0072.md)).

### 3. Evidence

The status notes carry an **Evidence** section, which serves as the version's first article inspection. It records:

- each suite & its check count, by its register ID in [`REGISTERS/TOOLS/`](../REGISTERS/TOOLS) & with that tool's own command;
- planted faults: how many, how many were caught, & any that needed a new check;
- browser & HTML validation runs, where the product serves pages, by a tool that is registered, naming the browser, its build & its mode. HTML is validated on each page as a signed in user & as a visitor see it, & once the session holds a file;
- **the documented install of each subsystem or dependency the version adds, on a host without it,** & what it installed ([NCR-0032](../RECORDS/NCR/NCR-0032.md) item 1);
- the upgrade test from the previous version, & any old behaviour it shows;
- every checker's result, & any finding carried forward with its reason;
- **each correction or feature that rests on a dependency, shown once with the version the product builds or approves,** on a host that has only what the product's own documents install. The notes name the version that ran. A stand-in shows that the product's own lines are right, & no more than that ([NCR-0053](../RECORDS/NCR/NCR-0053.md));
- the model & effort that did the work. See [WI-002](../WI/WI-002_QUALIFIED_MODELS.md).

## Inspection

A numbered version goes through three hands, in this order:

1. **The product team** works & tests until it declares the version production-worthy, with its three documents & its Evidence.
2. **The Purple Team Inspector**, in a fresh chat under [WI-003](../WI/WI-003_RELEASE_INSPECTION.md), re-runs the gates & suites on that exact delivery, looks at what the version changes, & records PASS or HOLD in [`RECORDS/RELEASES/`](../RECORDS/RELEASES). What is found goes to the Quality Manager for its disposition before the product team builds for it.
3. **The Owner** tests by hand, then pushes or tags. Something the Owner finds goes back to step 1, & only the change is re-inspected.

The Owner's hand test is acceptance, not inspection, & does not count as testing. A version with an open hold is not pushed, except by concession under the Quality Manual, section 7.

## Delivery

A release is delivered in Town_Archive as a commit whose tree is the whole application, marked by the branch `<product>/v<version>-final`. Its base is the commit there with the public base's tree: the last tag for a product, or the previous version's `main` commit for Canon, which pushes each version untagged. Git names a tree by its content, so the tree the record names is the tree the public release gets. Town_Archive's README says how candidates & notes are kept.

A chat that cannot use Town_Archive delivers a cumulative drop-in archive of the files touched since the base, as before. So does a release inspected before 2026-12-18, when Town_Archive began, & it goes out as it was inspected. The drop-in names its base. Once touched, a file stays in every later archive, so the newest archive supersedes the rest.

## The release page

**What a user has to do comes first.** The page on GitHub is where most users meet a release, & some read nothing else.

- The Quality Manager writes it for every release, in Town_Archive's `NOTES/<Product>/v<version>/RELEASE_NOTES.md`, before the release pull request is merged: a warning where one is needed, what to do before & after upgrading, what was wrong & is fixed, what is new, what is known to be wrong, & then the CHANGELOG entry. A security fix is told there in plain words, with its record.
- **The Owner publishes it whole,** with the tag. A concession that promises its warning on that page is not met until the page has it ([NCR-0069](../RECORDS/NCR/NCR-0069.md)).

## Publishing status notes

Status notes open with **where things stand**: each repository, tag & pull request they name, & its state, as of a stated time. The Owner's read before publishing brings that up to date, because notes written at the freeze go stale by the push. ([NCR-0021](../RECORDS/NCR/NCR-0021.md) item 3.)

Before status notes are published with a product, the Quality Manager takes two things out: a flaw we reported to another project whose day has not come, & anything that does an attack where it should describe one. [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md) says why. The notes wait for nothing else.

## Tags

**A tag is the real release.** `'latest'`, the default update channel, installs the newest tag. Pushing to the default branch reaches only Bleeding Edge. Tagging stays the Owner's decision. This section says when it must be decided, & what must be true before the answer can be yes.

### When to decide

- **At once, for a security fix.** Once a version carrying a security fix passes inspection & is pushed, tag it without waiting, for another product's release least of all. Every day it stays untagged, installations on `'latest'` stay exposed. See R-009.
- **Before the next version is merged.** A pushed version that is to be tagged is tagged before the next version is merged, so installations on `'latest'` step through it. (NCR-0021 item 2.)
- **At every planning cycle,** under [SOP-006](SOP-006_PLANNING_AND_QUALITY_CYCLE.md), for every product: is the default branch far enough ahead of the newest tag, & solid enough, to tag?

### What must be true

1. The version **passed inspection**, or the Owner released its hold by a written concession, & no hold is open on it.
2. The Owner **accepted** it.
3. It has been on the default branch for **a week with no new Major or Critical NCR**. A security fix skips the week.
4. **For HRConvert2, the image was read.** Each architecture's build prints what `-v` says inside the image. The Quality Manager reads both before the tag, because the check can be green while a converter is missing ([NCR-0071](../RECORDS/NCR/NCR-0071.md)). This falls away once the check judges it itself.
5. **The upgrade from the previous tag was tested**, not only the upgrade from the previous version. An installation on `'latest'` jumps tag to tag, from v5.1.1 straight to v5.1.4, through code paths no single release's upgrade test walks. This is the test users need most.

### Field testing

The tag-to-tag upgrade is best run on a real installation that has been on the previous tag: a field tester's own server, upgraded the way a user would upgrade it. A field tester is any person the Owner trusts to run a real installation & report what happened in their own words. Their report goes into the release pull request's tag section.

### Release pull requests

A release reaches the default branch through a pull request titled `Release <Product> vX.Y.Z`, using [`TOOLS/templates/release_pull_request.md`](../TOOLS/templates/release_pull_request.md). [`TOOLS/release_gate.py`](../TOOLS/release_gate.py) runs on it & fails unless:

- the release record says PASS, or the Owner released its hold by a concession written into the hold, with the reason & the commit, which the description names. Either way no hold is open;
- every checklist box is ticked;
- **Owner acceptance says, in the Owner's own words, what was tested by hand.**

The Quality Manager makes the pull request from one commit on the default branch, whose tree is the delivery's: the final commit's tree, or the drop-in over its base. Its message says nothing private. No candidate, commit message, branch or note from Town_Archive goes with it.

The gate cannot prove the Owner tested anything. It makes sure the Owner said what they tested, on the record, so a merge cannot be a rubber stamp without leaving one behind.
