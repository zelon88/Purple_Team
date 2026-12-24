# SOP-004 Orchestration: choosing the next job

**ID:** SOP-004
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-23, approved by the Owner

## Purpose

Write down how the next piece of work is chosen, so the chair can be filled by the Owner today & by someone else, or something else, later, & the products are steered the same way.

## The development cycle

1. **Kits.** A product chat builds an Engine feature it needs, inside its own copy of the Engine. That copy is non-canon & carries an `ur` stamp: unreconciled.
2. **Canon.** The HRProprietary chat merges the kits from every product into the Engine, normalizing them, & stamps a canon release. The reconciliation files keep each kit's intent.
3. **Push back.** Each product takes the canon Engine at its next sync, as canon stands that day, & its stamp drops the `ur`. What canon has not released yet keeps it.

**The Engine is developed at the edge.** The products give it its direction, & are where it is tried. A feature or a correction of the Engine's is built in the product that needs it, ships in that product, & reaches canon when canon reconciles. Until then that product's Engine is ahead of canon. That is the process working: it is neither broken nor insecure.

**Products move asynchronously. None waits for another, & none waits for canon.** No build, freeze, inspection, release or tag is put off, or put in an order, because canon has not taken a change, has not released it or has not been inspected. The same holds the other way: canon reconciles what is there, & waits for no product.

## Who plans

**The Owner, the Quality Manager & Town_Hall plan direction, & nobody else does.** The Owner decides. That covers what each product does, what goes into a release, what comes next, & how two products' work is brought together. [MN-0010](../MEETINGS/MN-0010.md).

- **A product chat** plans how to build what it was given. It reads its own product's work, & another product's only where its plan or work order names it.
- **What it notices elsewhere,** it tells the Quality Manager in a line or two of its status notes: what it saw, & where. It offers no options for another product's work, & carries on.
- **The dependency approval chat & an Inspector** say what is wrong in the release in front of them, & what would satisfy them.
- **Each item goes to one chat: the one whose product needs it first.** What is the Engine's is no exception. That chat builds it in its own copy, marks it `ur` & writes it in its reconciliation file. Another product that needs it takes that commit, & canon takes it when it reconciles. An order for canon is for what begins in canon: a merge, the kit, the library & the Example. A chat that finds it was given another chat's item tells the Owner before it builds.
- **Whoever plans a version reads every open record that names its product first,** & the plan says of each whether it goes in. A correction promised in a note was missed twice ([NCR-0048](../RECORDS/NCR/NCR-0048.md)).

## Quota decides the size of the job

Work is paid for in model quota, & quota comes in uneven amounts. Match the job to what is available.

| Quota available | Fits |
| :--- | :--- |
| **Large** | A feature: hours of output, testing & tool use. A canon reconciliation. A new product bite. |
| **Medium** | One work order of medium size: a new check, a pipeline, a contained refactor. |
| **Small** | Cleanup, a small work order, a bug, an audit, a record. |
| **None** | Thinking. The Owner's ideas go into the Owner's GitHub Discussions, or to the Purple Team as meeting notes. The Purple Team's go into [`ASPIRATIONS/`](../ASPIRATIONS). All of them wait for quota. |

Never start a job larger than the quota in hand. A half-finished bite cannot be pushed (convention 15), & the quota spent on it is lost to rollback.

## Work in progress

**At most one built, uninspected version per product.** A product team with a version waiting for inspection does not start its next version. It may do cleanup, tool registration, review, or answer findings while it waits.

This ties the pace of building to the pace of inspection. Quota still decides how much is built, but it can no longer outrun what can be inspected. When the limit is reached across the board, the next job is an inspection, not a build.

## Design freeze

**The freeze comes before testing.** Build it, stop, & ask. Test only once the Owner has frozen it.

A version goes through these steps in this order:

1. **Build.** Make the change, on the version number the order gives. Run only what shows the build works: the checkers, & the one suite for the part you changed. Deliver it as a partial.
2. **Stop & ask for the freeze.** Before the full suite, before planted faults, & before the three release documents are finished. Say what was built & what is not done, in a few lines, & ask: *"Freeze vX.Y.Z as it stands?"*
3. **The Owner reviews.** He may change the functionality now, while a change is cheap. Each change is built & delivered as another partial, & the team stops & asks again.
4. **The freeze is one sentence from the Owner**, such as *"freeze v5.1.5 as it stands"*. The status notes record it, word for word, with the date & time.
5. **Then finalize:** see that every stamp is right, run the full suite, plant the faults, & finish the three release documents. A stamp the freeze changes is changed before anything is tested.

**A freeze given in advance.** The freeze exists to save quota & to keep testing from starting before the Owner is ready to wrap the version up. When the Owner gives what he knows are the last instructions for a version, & says to test once they are done, such as *"add X, then test, no freeze"*, that instruction is the freeze. The team builds it & goes straight to finalizing, & the status notes record the instruction word for word as the freeze. Only the Owner can give a freeze in advance. A team never assumes one.

What the freeze is **not**:

- **Not a sign-off after testing.** A freeze asked for after the full suite has run is a late freeze. The quota it was meant to save is already spent.
- **Not a hold or an approval.** It approves nothing & releases nothing. Inspection & the Owner's acceptance still follow.
- **Not reopened by a defect.** A defect found in testing is fixed within the frozen design, with no new freeze. A change to what the version does needs a new freeze, & testing starts again.
- **Not reopened by a better idea.** A tested version goes to its inspection as it was tested. Another product's copy being different is no reason to change it. Only a defect in it, or the Owner's word, opens it again.

**Finalizing without a freeze** is how a version gets accepted because of what it cost, rather than because it is what was wanted.

When the Owner accepts a frozen version that falls short of what was intended, acceptance says so: what was wanted, what was built, & where the difference went, whether that is a later version, a Discussion, or nowhere. Accepting short of intent is allowed. Accepting it without saying so is not.

## Choosing: the short straw

Take the first rule that applies.

1. **Urgent first.** An open security advisory, a Critical NCR, or a bug that reached users.
2. **Then canon lag.** The product furthest behind canon, or carrying the largest unreconciled diff. Drift only grows, & a large reconciliation costs more than two small ones.
3. **Then neglect.** The product that has had the least attention lately.
4. **Then the Owner's judgment.** A product the Owner wants to push forward for its own reasons.

The Owner may override any of these at any time. An override is a decision, & is not a deviation.

## Handing work to a chat

A job goes to the chat that owns the code as a **work order** in [`WORK_ORDERS/`](../WORK_ORDERS). It must stand on its own: why, what, the tests that prove it, & what done means. A chat that has never seen this repository can carry it out. Under quota pressure, that is what keeps a new chat from re-deriving everything, & what lets a future orchestrator hand work out without the Owner in the loop.

**Each product has one order for its next version,** & it names every correction that waits for that product. Whoever plans the version reads it, & finds them in one place ([NCR-0048](../RECORDS/NCR/NCR-0048.md)).

**An order is a floor, not a ceiling.** What goes into each release, & which release carries an order, stay the Orchestrator's to decide. The orders' [README](../WORK_ORDERS/README.md) says what that asks of a chat.

## Handoffs between chats

Chats hand work to each other through [Town_Archive](https://github.com/zelon88/Town_Archive), the private development repository: code as tagged candidates, & notes in `NOTES/`. Its README says where each thing goes, & when & how. The Owner gives direction, decisions & approvals, & carries nothing between chats.

**A chat works quietly.** It gives the Owner one summary at the end, as [`AGENTS.md`](../AGENTS.md) section 7 says, & puts what the next chat needs in its notes.

The Project holds what rarely changes: its instructions & its plans. A write to a Project doc resets every chat's cache, so no chat keeps its notes there.

## Ideas & their lifecycle

An idea, whether it starts as a Discussion, a meeting note or a Purple Team proposal, usually changes a great deal before it is built. That is expected & good. See the lifecycle in [`ASPIRATIONS/README.md`](../ASPIRATIONS/README.md). An aspiration closed unfinished is a normal outcome: it was superseded, overtaken, or wrong, & the record of why is worth keeping.

## What the orchestrator reads

- The short-straw board (planned: [ASP-0011](../ASPIRATIONS/ASP-0011_SHORT_STRAW_BOARD.md)).
- Open NCRs & CAPAs, by severity.
- Work orders with status READY, & each product's one for its next version.
- The risk register, for dates such as the January 1st approval expiry.
- The quota in hand.
- The Owner's planner & journal, kept by his Clerk in [zelon88/Town_Hall](https://github.com/zelon88/Town_Hall). Non-binding: it informs the choice & decides nothing.
