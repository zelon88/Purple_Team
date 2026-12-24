# WI-001 Writing an Embargoed Record Stub

**ID:** WI-001
**Status:** SUPERSEDED
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11 to 2026-12-23
**Superseded by:** [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md), by the Owner's word in [MN-0013](../MEETINGS/MN-0013.md). Our own findings are recorded in full, so no record is a stub

Use this when a record concerns a vulnerability still under coordinated disclosure ([SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md)).

## Steps

1. Write the full record somewhere private first: a draft security advisory on the affected repository, or a document the Owner holds.
2. Create the stub in this repository using only the lines below. Nothing else is allowed, not even a comment.
3. Run `python3 TOOLS/embargo_check.py`. It must pass before you commit.
4. Read the **Title** one more time. The check cannot judge it. It must not name the attack, the weakness, the component or the header involved.

## The stub

```
# NCR-0000

> Embargoed. Details will be published here when the owner releases them.

**ID:** NCR-0000
**Title:** Security finding (embargoed)
**Status:** EMBARGOED
**Opened:** YYYY-MM-DD
**Owner:** Justin Grimes (zelon88)
**Products:** every affected product, each marked fixed or open
**Private record:** where the full record is held, without a link to it
**Release condition:** the owner's decision, or a date
**Linked:** other record IDs
```

## Allowed lines

A heading that is the record ID alone, the `> Embargoed.` notice exactly as shown, blank lines, & the fields **ID**, **Title**, **Status**, **Opened**, **Owner**, **Products**, **Private record**, **Release condition** & **Linked**.
