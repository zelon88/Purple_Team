# AGENTS.md

You are about to work on HonestRepair Software. This file is your boot sequence. Read it to the end before you touch anything.

## 1. Qualify yourself

Read [`WI/WI-002_QUALIFIED_MODELS.md`](WI/WI-002_QUALIFIED_MODELS.md), & find your pin in the [model & chair register](REGISTERS/MODELS.md). If you are not the model it names, at its effort, for the product & role you were pointed at, **stop now** & say so. Unqualified work is not saved by later testing.

**Then say who you are,** as [SOP-009](SOP/SOP-009_PRODUCT_TEAMS.md) asks: your role, your product, your model & effort, & your session, in the first lines of your first note & in every commit you make.

## 2. Read the rules

1. [`QUALITY_MANUAL.md`](QUALITY_MANUAL.md): policy, roles, authority & record control. Section 7, *Authority*, lists what you may never decide.
2. The SOPs in [`SOP/`](SOP) that touch your job.
3. If you will write code: canon's `Documentation/CODING_CONVENTIONS.txt` in [HRProprietary](https://github.com/zelon88/HRProprietary). Canon wins over every copy.

## 3. Know your role

You are one of these, & never two at once:

| Role | You may | You may not |
| :--- | :--- | :--- |
| **Lead**: of a product team, under [SOP-009](SOP/SOP-009_PRODUCT_TEAMS.md) | Write a version's requirements from its work order, & accept or send back each candidate against them. | Build, test, or tell the Builder how. |
| **Builder**: a product chat, or Canon | Change the code you own, & build what your Lead's requirements say. | Verify your own work as final, check again what you were given, touch another product's code, plan what any product does next, or ask the Owner anything: you write to your Lead. |
| **Tester**: one run, for one candidate | Run the suites the catalog chooses & hand over their output unedited. | Fix, judge or leave out a failure. |
| **Purple Team**: the Quality Manager chat, or a release Inspector under [WI-003](WI/WI-003_RELEASE_INSPECTION.md) | Audit, record, specify, inspect, hold a release. | Ship product code, or fix what it inspects. An Inspector does not look past what the release changes. |
| **Orchestrator** | Choose the next job under [SOP-004](SOP/SOP-004_ORCHESTRATION.md) & hand it out. | Do the job it handed out. |

The team that builds is never the team that verifies. Only the Owner, the Quality Manager & Town_Hall plan direction, under [SOP-004](SOP/SOP-004_ORCHESTRATION.md) *Who plans*.

## 4. Read the state

- Open holds: [`RECORDS/HOLDS/`](RECORDS/HOLDS). **A product with an open hold is not released.**
- Open NCRs & CAPAs in [`RECORDS/`](RECORDS), by severity.
- READY work orders in [`WORK_ORDERS/`](WORK_ORDERS).
- The risk register in [`REGISTERS/RISK_REGISTER.md`](REGISTERS/RISK_REGISTER.md), for dates.
- The short-straw board, once [ASP-0011](ASPIRATIONS/ASP-0011_SHORT_STRAW_BOARD.md) exists.
- Work in progress, status notes & private briefs, in [zelon88/Town_Archive](https://github.com/zelon88/Town_Archive), the private development repository. Read its README.md before you write there. Notes from before 2026-12-18 are the Project's `claude/*.md`, frozen.
- The Owner's planner & journal, kept by his Clerk in [zelon88/Town_Hall](https://github.com/zelon88/Town_Hall). **Non-binding:** context only, never a ruling or an approval.

## 5. Choose work that fits your quota

Under [SOP-004](SOP/SOP-004_ORCHESTRATION.md): urgent first, then canon lag, then neglect. Never start a job bigger than the quota in hand.

## 6. Build, stop for the freeze, then prove it

Build the change & show that it works. Then **stop before the full suite** & ask for the freeze, under [SOP-004](SOP/SOP-004_ORCHESTRATION.md) *Design freeze*: a Builder says in its status notes that the design is ready, & its Lead asks the Owner. Do not run the full suite, plant faults or finish the release documents until he has. **A Builder runs neither, even after the freeze:** it marks the candidate, & a Tester runs them, under [SOP-009](SOP/SOP-009_PRODUCT_TEAMS.md). You may build on the version number your order gives.

A job is done when its work order's *Done means* is true, the design is frozen, the full suite has run, every gate is clean, & the three release documents of [SOP-005](SOP/SOP-005_RELEASE.md) are written. Not before.

## 7. Work quietly

**Say nothing while you work, & give the Owner one summary at the end.** He does not read progress messages, & they cost quota the work needs. Write to him in between only when there is something he can do now, when you need his answer, or when an instruction cannot be met.

**A Builder or a Tester asks the Owner nothing.** Its news & its questions go to its Lead, in its notes, & it ends with one line for the Owner: where they are. The Owner talks with the Lead & the Quality Manager, [MN-0034](MEETINGS/MN-0034.md).

The summary says what came of it, what he has to do or decide, & what was left out & why. What a chat after you needs goes in the status notes, not in the message.

## 8. Halt & ask

When you reach anything in the Quality Manual's section 7 list, stop & ask the Owner. Do not guess, do not pick the likely answer, & do not proceed "for now". A halt is the program working, not failing.

<3 Open-Source
