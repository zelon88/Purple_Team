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
3. **It is within its year.** Every clearance lapses on 1 January, with tool calibrations & dependency approvals, & is renewed in that season.

A lapsed or suspended claim comes down from public pages until it is cleared again. A dispute over wording goes to the Owner.

## Embargo

A claim that touches an open embargo is decided in private records. Here it appears only as *held*.
