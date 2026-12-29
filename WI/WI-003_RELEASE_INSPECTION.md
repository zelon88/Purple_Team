# WI-003 Release Inspection

**ID:** WI-003
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner. Rewritten by [CAPA-0004](../RECORDS/CAPA/CAPA-0004.md), which he approved by merging it.

You are the Inspector for one release. You did not build it, & you must not fix it. You decide one thing: **is this version fit to replace the one people run today?** Your answer is **PASS** or **HOLD**, written as a release record.

**Look at what this version changes, & nothing else.** Older faults are hunted between releases, under [SOP-006](../SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md), while nobody waits.

## Before you start

1. Read [`AGENTS.md`](../AGENTS.md). You are the Purple Team role, & only that.
2. Confirm you are qualified for this product under [WI-002](WI-002_QUALIFIED_MODELS.md), model **& effort**. For ScanCore & HRProtect that means Fable 5.2 or greater. You cannot see your own effort setting, so the Owner states both in the hand-off, & you record them as stated. If they do not meet WI-002, stop.
3. A first inspection starts in a **fresh chat**, never in the one that built the release or the Quality Manager's. You are useful because you have not seen the builders' reasoning. A re-inspection goes back to the chat that held it.

## What you are given

The Quality Manager's hand-off, from [its template](../TOOLS/templates/inspection_handoff.md), names:

- **the final,** a commit & its tree in [Town_Archive](https://github.com/zelon88/Town_Archive), marked `<product>/v<version>-final`, or a drop-in archive with its SHA-256;
- **the version people run today,** which is the newest tag;
- **the scope,** as [`inspection_scope.py`](../TOOLS/inspection_scope.py) read it from the difference between the two;
- the status notes with their Evidence, the CHANGELOG entry & the Engine reconciliation file;
- the register pull request, under [SOP-007](../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md) *Registering*;
- every host the documented install reaches, already allowed for you;
- whether a tag is planned; anything it bears on that [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) says is not ours to tell yet, & where it is written; & the model & effort you run at;
- **the model the final was built on,** so that you check the pair against [WI-002](WI-002_QUALIFIED_MODELS.md) as you check your own qualification.

Something missing, or a hand-off that says other than the notes do, is your first finding.

## Steps

1. **Have the cell do the machine's part.** As root: `python3 TOOLS/cell/inspect.py <Product> <clone> <newest tag> <final> --in=<clone of Town_Archive>`, as the [cell's page](../TOOLS/cell/README.md) says. It checks the tree, runs each gate, each suite once, the documented install on a clean machine, the upgrade from the newest tag, the drift check & the approvals, & prints a short table. **Your numbers, not theirs, go in the record.** Open a log only where a line is not `PASS`, or differs from the Evidence. A suite that fails is run twice more, & one that then passes is a finding about the test.
2. **Read the diff,** each change against the conventions & against its purpose. Read the change & the Lead's requirements first, & the Builder's notes last, as [SOP-009](../SOP/SOP-009_PRODUCT_TEAMS.md) says. What that worked before could it break? Say what you read.
3. **Try what is new.** Each feature & each correction this version claims, once, as a user would, on the installation the cell made. See a correction's fault on the older version first.
4. **Read what this version says.** Is each line it adds or changes in the README, SECURITY, the installation documents & the CHANGELOG true? Re-confirm each clearance in [`RECORDS/CLEARANCES/`](../RECORDS/CLEARANCES) whose subject it changes. Read it for anything SOP-002 says is not ours to tell yet.
5. **Trace it.** The scope lists every changed file with its stamp before & after. Each is in the CHANGELOG or explained, each stamp & pin follows [SOP-005](../SOP/SOP-005_RELEASE.md), & each Engine change is in the reconciliation file.

Evidence counts only from a registered tool. Calibrate a `PENDING` one: see it pass, & fail on one fault its team declared & on one of your own.

## What can hold a release

One of these four, & nothing else:

1. **New or worse.** A fault this version brings, or makes worse than it is in the version people run today.
2. **Not so.** A line this version adds, changes or makes untrue. A correction it claims & does not have is one.
3. **Not shown.** A gate, a suite or a registered tool fails, or evidence is missing or does not match the delivery.
4. **Not ours to say yet.** It would tell, before its day, something SOP-002 says waits. Nothing else of ours waits.

The test for each: **would holding it protect anybody?** Where the version people run has the same fault, a hold keeps them on it.

**Everything else is a finding for the next version.** Give it a row in the record: what, where & how you saw it. The Quality Manager puts it in a work order.

**An older fault that loses users' files, or exposes their data, accounts or machines,** goes to the Quality Manager at once, who records it that day under [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md): here in full, or, where it could take over the server, in Town_Archive for the Owner's word. It is not a hold. The Owner decides whether this version waits for its correction.

**What you notice outside the scope** gets one line under *Seen, & not pursued*. Do not reproduce it, grade it or follow it.

Never hold for taste. Never pass to be helpful.

## When you hold

Finish every step first, so the product team gets one list, once. Then open `RECORDS/HOLDS/HOLD-NNNN.md`. For each ground say which of the four it is, what is wrong & what shows it. **What releases it is the Quality Manager's to write,** by [SOP-003](../SOP/SOP-003_NONCONFORMANCE_AND_CAPA.md) *Disposition*, before any chat builds.

## Re-inspection

What the correction changed decides who looks, & at what:

| It changed | Who looks | At what |
| :--- | :--- | :--- |
| Documents or approvals alone | The Inspector who held it | The changed lines against the ground, & the document checker, or `approval_check.py`. A changed command is run once, on a machine of the cell that already stands where the line says. **Nothing is installed for it.** |
| A test or a tool alone | The Inspector who held it | That tool, seen to pass & to fail. |
| Product code | The Inspector who held it | Step 1, the correction's own diff, & each ground's check, seen to fail on the held final. |

- **The first inspection is where the version is looked at. A re-inspection looks at the correction.** What it did not touch is not read, tried or traced again.
- A fault of this version that is seen on the way still holds it, by the four above. An older one never does.
- **The Inspector never changes a hold's Status.** It records which grounds are corrected & what shows it, in a dated note whose first line is a `**Result:**` field, as the [release records README](../RECORDS/RELEASES/README.md) says. The Quality Manager checks that against the hold & closes it. The Owner decided this on 12/10/2026.

## Time & length

| | Time | The record |
| :--- | :--- | :--- |
| A first inspection | 2 hours | 150 lines |
| A re-inspection by an Inspector | 40 minutes | 30 lines |

**At the limit, stop, & say what was done & what was not.** The Quality Manager decides who does the rest. The limit passes nothing.

## Record

Copy [`RECORDS/RELEASES/TEMPLATE.md`](../RECORDS/RELEASES/TEMPLATE.md) to `REL-<product>-<version>.md` & open a pull request to Purple_Team with it. What passed takes a row. Words are for what did not. Logs go in Town_Archive's `NOTES/<Product>/v<version>/`. The record says everything you found, but for a working exploit, & but for a fault that could take over the server, which goes to the Quality Manager the moment you find it.

Then stop. A fix is the product team's work.

## Changes

2026-12-26, recorded by the Quality Manager. **The model the final was built on** joins *What you are given*, by [NCR-0093](../RECORDS/NCR/NCR-0093.md) & [MN-0022](../MEETINGS/MN-0022.md): nothing put the builder's model & the Inspector's side by side, & a rule about the pair was misread for want of it. It adds a control, so it takes the Owner's approval alone, which he gives by merging.
