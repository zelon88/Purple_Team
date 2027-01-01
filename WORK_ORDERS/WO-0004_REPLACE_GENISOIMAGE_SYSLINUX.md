# WO-0004 Replace Genisoimage & Syslinux Utils with xorriso

**ID:** WO-0004
**Status:** CLOSED
**For:** Canon (the HRProprietary chat), with the dependency approval chat for the new approval
**Size:** Medium
**Answers:** NCR-0016 item 9, MN-0003
**Opened:** 2026-12-10
**Deadline:** shipped in canon, & in every product that carries the Archive pipeline, before 01/01/2028

## Why

Genisoimage & Syslinux Utils write the Archive pipeline's ISO images. Their 2027 approval is their **final** one: the Owner's condition of 11/04 says *switch to xorriso*, & MN-0003 records that it binds the approval after the first. Neither is renewed again. If this work is not done by 01/01/2028, the Archive pipeline's ISO output lapses.

## What to build

1. Make ISO images with `xorriso` (as `xorrisofs`, with an isohybrid MBR where the old path called Syslinux's `isohybrid`) in place of `mkisofs` & `isohybrid`, under the same sandbox profile rules. Profile it with `bisect.sh`.
2. Declare xorriso in canon's manifest, & take Genisoimage & Syslinux Utils out of it & out of the Archive record once nothing runs them.
3. The dependency approval chat audits xorriso, & the Owner approves it, before the release that ships it.

## Tests

- An ISO written by the new path mounts & lists the same files the old path's did, & boots where the old one was hybrid.
- Plant: put `mkisofs` back in the command. The suite that checks the tool list in use must fail.

## Done means

No pipeline runs Genisoimage or Syslinux Utils, xorriso is approved, & both old records are marked retired.

2026-12-31, recorded by the Quality Manager. **Closed into [WO-0027](WO-0027_CANON_V522.md),** canon's one order, by the Owner's word of 11:11 PM EST. It is item 8 of WO-0027's *The Owner's to add, or leave*, & waits for a dependency approval, as before.
