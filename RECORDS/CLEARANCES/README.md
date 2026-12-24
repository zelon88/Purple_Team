# Claim Clearances

A public claim about the security or privacy of a HonestRepair product may be made only when a clearance here permits it, in the clearance's words, exactly. The marketing function, Town_Crier, reads these records & edits none.

## The record

`CLR-0000`, numbered in order & never reused. Each holds:

- **Claim:** the claim's ID in Town_Crier's register, such as `CLM-0011`.
- **Status:** `CLEARED`, `SUSPENDED` or `LAPSED`.
- **Verified against:** the product, its version & the commit the Purple Team read.
- **Cleared wording:** the only words that may be published. Nothing may be added or left out, & no other words may be put in their place.
- **Barred wording:** what may not be said, & why.
- **Evidence:** the code, configuration & documents the claim was checked against.

## When a clearance stops

A clearance is `CLEARED` only while all of these hold:

1. **Each release re-confirms it.** When a release of the product is inspected, the Inspector re-checks every clearance of that product (WI-003 step 9), & the release record says re-confirmed or not. A clearance not re-confirmed by a release that has been pushed is `LAPSED`.
2. **Nothing open contradicts it.** An NCR, CAPA or hold that bears on the claim makes it `SUSPENDED` from the day it opens until it closes. The Purple Team marks it.
3. **It is within its year.** Every clearance lapses on 1 January, with tool calibrations & dependency approvals. One given or renewed on or after 1 November lapses on 1 January of the year after next, so the work of November & December counts for the year ahead ([MN-0006](../../MEETINGS/MN-0006.md)). One given earlier in the year lapses on the next 1 January.

A lapsed or suspended claim comes down from public pages until it is cleared again. A dispute over wording goes to the Owner.

## Renewal

Renewal is done in November or December. The Purple Team renews a clearance by re-checking its evidence against the product's latest pushed release, & appends a dated note to the record naming the version & commit it read & the day the clearance next lapses. A release record's re-confirmation may be the re-check. Without that note, a clearance past its 1 January is `LAPSED`.

## When a linked record closes

When an NCR, CAPA or hold linked to a clearance closes, the commit that closes it appends a dated note to the clearance, saying what changes: its status, its wording, its barred wording, or nothing. Town_Crier reads it there.

## A flaw we reported elsewhere

A claim that touches a flaw we reported to another project is *held* here until its day comes, under [SOP-002](../../SOP/SOP-002_COORDINATED_DISCLOSURE.md). A fault of our own is in its record, & the claim is judged against that.
