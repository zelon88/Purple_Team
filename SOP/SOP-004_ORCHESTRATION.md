# SOP-004 Orchestration: choosing the next job

**ID:** SOP-004
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

## Purpose

Write down how the next piece of work is chosen, so the chair can be filled by the Owner today & by someone else, or something else, later, & the products are steered the same way.

## The development cycle

1. **Kits.** A product chat builds an Engine feature it needs, inside its own copy of the Engine. That copy is non-canon & carries an `ur` stamp: unreconciled.
2. **Canon.** The HRProprietary chat merges the kits from every product into the Engine, normalizing them, & stamps a canon release. The reconciliation files keep each kit's intent.
3. **Push back.** Each product takes the canon Engine at its next sync, & its stamp drops the `ur`.

Products move asynchronously. None waits for another.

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

A product team does not finalize a version until the Owner says the design is frozen. Finalizing means stamping the version, running the full suite, & writing the three release documents.

- **Before the freeze**, work is delivered as partials. The Owner can still change the functionality, & nothing is spent on finalizing what is about to change.
- **The freeze is one sentence from the Owner**, such as *"freeze v5.1.5 as it stands"*, & the status notes record it.
- **Finalizing without a freeze** is how a version gets accepted because of what it cost, rather than because it is what was wanted.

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

## Ideas & their lifecycle

An idea, whether it starts as a Discussion, a meeting note or a Purple Team proposal, usually changes a great deal before it is built. That is expected & good. See the lifecycle in [`ASPIRATIONS/README.md`](../ASPIRATIONS/README.md). An aspiration closed unfinished is a normal outcome: it was superseded, overtaken, or wrong, & the record of why is worth keeping.

## What the orchestrator reads

- The short-straw board (planned: [ASP-0011](../ASPIRATIONS/ASP-0011_SHORT_STRAW_BOARD.md)).
- Open NCRs & CAPAs, by severity.
- Work orders with status READY.
- The risk register, for dates such as the January 1st approval expiry.
- The quota in hand.
