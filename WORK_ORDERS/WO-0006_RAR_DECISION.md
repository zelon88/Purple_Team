# WO-0006 RAR: licence it or stop writing RAR

**ID:** WO-0006
**Status:** CLOSED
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

## Closed, 2026-12-21

By the Owner, at 18:23 EST: "Our setup does not install rar. The end user does. Our setup just tells them it's required, and to install it themselves."

So HonestRepair licenses nothing, & RAR output stays as it is, optional. The licence is between whoever installs RAR & RARLAB. The Quality Manager read the code the same day, HRProprietary `fc58f42` & HRConvert2 `12e6fa1`:

- The manifest marks RAR `manual` & not required, so `--install-depends` never installs it. HRConvert2's Docker image installs from the manifest, so it holds none.
- `--setup` prints "This dependency is never installed automatically. Install it by hand from", & RARLAB's address.
- No build script of ours fetches it.

The Purple Team had come to the same view on 2026-12-12, [MN-0005](../MEETINGS/MN-0005.md) item 10, & left this order open. It asked one thing then: that the documentation says RAR needs a licence after RARLAB's trial. `ERROR_DESCRIPTIONS.txt` calls RAR commercial & a trial copy, & does not say that. It is a sentence, in item 8 of [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md). RAR's approval stands.
