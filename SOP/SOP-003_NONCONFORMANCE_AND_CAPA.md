# SOP-003 Nonconformance & Corrective / Preventive Action

**ID:** SOP-003
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner

## Purpose

Fix the problem, then fix whatever let the problem through.

## When to open an NCR

Any of these opens a nonconformance report in [`RECORDS/NCR/`](../RECORDS/NCR):

- a defect that reached a tagged release, a pushed branch or canon;
- documentation that says the product does something it does not;
- drift between canon & an application that nobody declared;
- a failed check that someone overrode or ignored;
- a procedure in this repository that was not followed, or could not be.

A defect caught before it left a working tree is ordinary development & needs no NCR.

## Disposition

**The Quality Manager gives every finding of an inspection or an audit a disposition before any chat builds for it.** A machine shop does the same with a part out of tolerance: whoever made it & whoever measured it do not decide what becomes of it. An aerospace shop calls that its material review board.

| Disposition | When | Who decides |
| :--- | :--- | :--- |
| **Correct now** | It is one of the four things that can hold a release, in [WI-003](../WI/WI-003_RELEASE_INSPECTION.md). The correction is the smallest one that takes the fault away. | The Quality Manager |
| **Correct the words** | The product does what we mean it to, & a line promises more. The line comes down to what is so. **No code is written to keep a promise nobody meant to make.** | The Quality Manager. The Owner, where the line is a claim to the public |
| **Next version** | It is older than the release & no worse in it. It goes into a work order the same day. | The Quality Manager writes the order. What goes into a version is the Owner's |
| **Leave as it is** | It is not worth correcting, & the record says why. | The Owner |

- **What we support is the measure.** A finding that asks for a platform, a disk or a size beyond the [Quality Manual](../QUALITY_MANUAL.md)'s *What we support* is a wish, & not a nonconformance.
- **The Quality Manager writes what releases a hold,** from its dispositions, in the hold itself. Where the Quality Manager & the Inspector disagree on a ground, both reasons go in the hold & the Owner decides.
- **An older fault that loses users' files, or exposes their data, accounts or machines,** goes to the Owner the day it is found, whatever its disposition.

## Procedure

1. **Open.** Give it its disposition, above. Copy [`RECORDS/NCR/TEMPLATE.md`](../RECORDS/NCR/TEMPLATE.md) to the next free number. If the finding is a vulnerability under embargo, write the stub only, per [WI-001](../WI/WI-001_EMBARGOED_RECORD_STUB.md).
2. **Contain.** Stop it spreading: say which products & versions are affected, & what users should do meanwhile. If an unreleased version carries it, place a hold under the Quality Manual, section 7.
3. **Correct.** Fix the instance. The chat that owns the code makes the fix. **A note that says which version will carry it puts it in a work order the same day,** because whoever builds that version reads its orders, & not the notes of every record ([NCR-0048](../RECORDS/NCR/NCR-0048.md)).
4. **Find the escape.** Ask why the defect happened, & then why no control caught it. The second answer is usually the more useful one.
5. **Act.** Open a CAPA in [`RECORDS/CAPA/`](../RECORDS/CAPA) when the escape needs a new or changed control. *Corrective* stops this defect coming back in this product. *Preventive* stops the same kind of defect in the other products.
6. **Verify.** The new control must be seen to fail against the old, defective state: a planted fault, a negative test, or an upgrade test that shows the old behaviour. A control that has never failed is not trusted.
7. **Close.** An NCR closes when the fix has shipped in every affected product & its CAPA, if any, is verified. If no automated control is possible, the record says why. Work the closure leaves to be done outside the record, such as a document still to write, becomes a work order or a new NCR first, & the closure names it. A closed record holds nothing open.

## Severity

| Level | Meaning |
| :--- | :--- |
| Critical | Users' data, accounts or machines are exposed. Usually also under [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md). |
| Major | The product does the wrong thing, or the documentation misleads, with no direct exposure. |
| Minor | Cosmetic, or confined to the development process. |
