# SOP-009 Product Teams

**ID:** SOP-009
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-29, approved by the Owner

**In force from 2026-12-29,** approved by the Owner, [MN-0024](../MEETINGS/MN-0024.md). He set the shape of the teams in [MN-0017](../MEETINGS/MN-0017.md). It governs a product from the first version begun once its Lead is seated, HRConvert2 v4.5.1 first, [MN-0023](../MEETINGS/MN-0023.md). Until then a product's one chat does the Builder's part, as Town_Archive's README says.

## Purpose

A product is built by a team of chats, each in one role, & no chat judges its own work. This procedure says who is on a team, what each may change, how a version moves from one to the next, & how each chat says who it is. [SOP-010](SOP-010_MODEL_QUALIFICATION.md) says how a model is qualified for a role, & the [model & chair register](../REGISTERS/MODELS.md) says which model each role is pinned to.

## The team

| Role | Lasts | Writes | May not |
| :--- | :--- | :--- | :--- |
| **Lead**, MN-0017's Product Leader | Persistent | The version's requirements, from its work order. Whether each candidate meets them. | Build, test, or write the Builder's instructions for how. |
| **Builder** | Semi-persistent: until a clean break | The code it owns, its candidates & its status notes. How it builds what it was given. | Accept its own candidate, change its requirements, write anybody else's instructions, check again what it was given, or ask the Owner anything. |
| **Tester** | One run | The suites' own output, unedited, for one candidate. | Fix, judge or leave out a failure. |
| **Inspector** | One release | Its release record, under [WI-003](../WI/WI-003_RELEASE_INSPECTION.md). | Read the Builder's notes before the change & the requirements, or fix what it finds. |

- **Opus 5.5 judges.** The Lead accepts each candidate against its own requirements, & the Quality Manager reads each inspection record before a release. The Builders, Testers & Inspectors work on the model their pin names.
- **No model judges its own work.** Opus 5.5 inspects what Opus 5.6 builds, as the Owner decided in [MN-0022](../MEETINGS/MN-0022.md), & no key or signature ends that, [MN-0025](../MEETINGS/MN-0025.md). A pin that let a model inspect its own model's work would relax this control, so it is the Owner's to set, with the Quality Manager's agreement, as the [Quality Manual](../QUALITY_MANUAL.md)'s section 7, *Changing the quality policy*, says of a change that weakens a control.
- **Canon is HRProprietary's team.** It reconciles the products' kits, as [SOP-004](SOP-004_ORCHESTRATION.md) says, & its Builder changes only Engine files in another product's tree.
- **The Owner talks with the Lead & the Quality Manager,** [MN-0034](../MEETINGS/MN-0034.md). He sets direction, the Lead sets scope, & the Quality Manager holds everyone to the rules. A Builder & a Tester ask the Owner nothing: each writes to its Lead, in its notes, & the Lead brings the Owner what needs him.
- **ScanCore & HRProtect are Fable's, in every role** but the Quality Manager's, who reads their records & writes none of their code.

## How a version moves

1. **The Lead writes the requirements,** from the product's one work order & every open record that names the product, as SOP-004 *Who plans* asks. Each says how it will be known to be met. They go in Town_Archive's notes before the Builder starts.
2. **The Builder builds them,** without checking again what the order, the records or the requirements found, & marks each candidate with its branch, as Town_Archive's README says, for tags do not push through the sessions' git proxy. It stops before the full suite & says in its status notes that the design is ready, & its Lead asks the Owner to freeze it, as SOP-004 *Design freeze* says. **It runs no full suite & plants no fault, before the freeze or after it.** Its own tests show that its change works. The full suite & the planted faults are a Tester's, on the run the catalog chooses & on the final, [NCR-0106](../RECORDS/NCR/NCR-0106.md).
3. **A Tester runs each candidate,** with the run the catalog chooses, below, & hands over what the suites printed, unedited. No failure is passed over, & none is called flaky without the run that shows it. **A bite is not a candidate until the Builder asks a Tester to run it.** A Builder may mark each bite as it builds. A marked bite that a later candidate holds whole, before a Tester has started on it, is superseded: no Tester runs it, & the Lead judges none of it, [MN-0033](../MEETINGS/MN-0033.md).
4. **The Lead accepts the candidate or sends it back,** naming the requirement each failure or gap misses. It judges from the requirements & the Tester's output, & reads the Builder's notes last.
5. **The final runs the whole suite once,** on the candidate the Lead accepts, as [SOP-005](SOP-005_RELEASE.md) asks of every version. **A final that differs only in words from a candidate whose run was the whole suite** runs the gates alone, which read the documents as well as the code, & that candidate's run stands for the rest. Words are documents, & the comments of a file a program runs. Where a comment changed, the suites the catalog chooses for that file run too, for the gates do not lint every file, [MN-0032](../MEETINGS/MN-0032.md).
6. **An Inspector inspects it** under WI-003. It reads the change & the Lead's requirements first, & the Builder's notes last.
7. **The Quality Manager reads the record** before the Owner releases.

## The catalog, & a related run

Each product keeps a catalog of its tests: for each, what it covers, in its tool register entry under [SOP-007](SOP-007_TEST_AND_TOOL_REGISTRATION.md). A candidate between finals runs:

- **what failed** on the last candidate a Tester ran;
- **what covers what changed** since that candidate, or since the last release where none has run, & everything downstream of it in the code, as far as anything that calls it. So nothing a superseded bite changed goes unrun;
- **a smoke set** the catalog names, which always runs.

A run the catalog cannot choose, because what changed is in no entry, is the whole suite, & the catalog takes the entry it lacked.

## A first article

- **A new product's first release gets a FAIR,** a first article inspection report: its Inspector reads every component in full & tries every claim its documents make, & not only what changed.
- **A partial FAIR** is the first release a product builds on a new model. Its Inspector reads in full every component the release touches. It takes the place of WI-002's calibration release, & the release may carry other work. Canon v5.2.1 & HRConvert2 v4.5.0 are let off it, as MN-0017 says.

## Who a chat is

- **Every chat says who it is,** in the first lines of its first note & in every commit it makes: its role, its product, its model & its effort, & its session. A commit carries them as trailers, `Co-Authored-By: Claude <model>` & `Claude-Session:`.
- **A chair is a role a chat holds for more than one run:** a Lead, a Builder, the Quality Manager, the dependency approval chat, the Owner's Clerk & Town_Crier. Each has an ID in the [register](../REGISTERS/MODELS.md), & the model it was given. A Tester & an Inspector declare themselves in what they write, & take no ID.
- **A chair that changes model is a new chair,** with a new ID, even where it keeps its history. The old ID is retired, & the register says why. So a chair cannot change model quietly: its commits name the new one, & the register names the old.
- **A commit whose declaration is not its chair's,** by model, role or product, is a finding for the Quality Manager. Until a check reads them, the Quality Manager reads the declarations of each final's commits when it writes the Inspector's hand-off.

## What each role may change

- **Each role writes its own files & nobody else's,** as *The team* says: a Builder its product's code & its own notes, a Lead its requirements & acceptances, the Quality Manager this repository's records, rules & tools. A Town_Archive note is written by the chat its README names.
- **A go-ahead given in a chat is not a grant.** Where a chat would change another role's file, it asks the chat that owns it, or the Owner, & the owner of the file makes the change. The Owner may make any change himself.
- **Nothing is granted in conversation.** A role, a new role & a promotion are each a row in the register, which the Owner approves by merging. What a chat is promised or told grants it nothing, & no chair is given more than its role has.

## What this changes

- [AGENTS.md](../AGENTS.md) *Qualify yourself* reads the register's pins, & *Know your role* names the four roles.
- The [Quality Manual](../QUALITY_MANUAL.md), section 3, names the team's roles, & section 7 adds a pin to what only the Owner decides.
- [WI-002](../WI/WI-002_QUALIFIED_MODELS.md)'s table becomes the register's pins, & a pin names one model.
- [WI-003](../WI/WI-003_RELEASE_INSPECTION.md) has the Inspector read the change & the requirements first, & the Builder's notes last.
- Town_Archive's README takes the Lead's & the Tester's notes, by [its pull request #2](https://github.com/zelon88/Town_Archive/pull/2).
