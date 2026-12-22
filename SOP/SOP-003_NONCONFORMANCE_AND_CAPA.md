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

## Procedure

1. **Open.** Copy [`RECORDS/NCR/TEMPLATE.md`](../RECORDS/NCR/TEMPLATE.md) to the next free number. If the finding is a vulnerability under embargo, write the stub only, per [WI-001](../WI/WI-001_EMBARGOED_RECORD_STUB.md).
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
