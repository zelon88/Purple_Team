# WO-0006 RAR: licence it or stop writing RAR

**ID:** WO-0006
**Status:** READY
**For:** Canon, after the Owner's decision
**Size:** Small
**Answers:** MN-0003, REL-HRProprietary-v5.1.4 decision 10
**Opened:** 2026-12-10
**Deadline:** before 01/01/2028

## Why

The Archive pipeline writes RAR archives with `rar`, which needs a licence for every server that keeps it. That spends money, so it is the Owner's decision (Quality Manual, section 7). RAR is already optional: the pipeline fetches it outside validity, & an installation without it still converts. 7-Zip extracts RAR without `rar`.

## Options

1. **Stop writing RAR.** Remove RAR as an output format, keep extracting RAR through 7-Zip, & retire the RAR record. No cost.
2. **Licence it.** Document the licence each installation needs, in ABOUT_DEPENDENCIES.txt & the installer's notes, & keep RAR optional.

The Purple Team recommends option 1. Writing RAR is rarely needed, & a format a user cannot legally use without buying something is a poor default for open-source software.

## Done means

The Owner's choice is recorded here, & canon ships it.
