# WO-0005 Replace Debian's p7zip-full with its 7zip package

**ID:** WO-0005
**Status:** CLOSED
**For:** Canon, with the dependency approval chat
**Size:** Small
**Answers:** MN-0003, REL-HRProprietary-v5.1.4 decision 9
**Opened:** 2026-12-10
**Deadline:** before 01/01/2028

## Why

Debian 12 is the Docker image's base, & the image installs 7-Zip under the package name `p7zip-full`. Debian no longer ships the old p7zip fork under that name. Bookworm's `p7zip-full` carries 7-Zip's own code, version 26.02 in bookworm-security, & Debian 13 keeps the name only as a transitional package. Debian's `7zip` package carries the same code & installs it as `7zz`. MN-0003 approves `p7zip-full` once, for 2027, as its final approval. Moving to the `7zip` package before the name is retired keeps the Archive pipeline's only extractor on a package Debian maintains under its own name.

## What to build

1. Install 7-Zip as `7zz`: the `7zip` package where the platform has one, or the official build from 7-zip.org, verified against its published hash. Record which, per platform, including the Docker image, with the version each reports. Debian 13's `7zip` reports 25.01, which is below the current floor of 26.02. Record how that platform is handled.
2. Point `verifiedToolPath('7-Zip')` at it, & keep the minimum version check numeric.
3. The dependency approval chat audits the new artifact, by its exact version, & the Owner approves it.

## Tests

- Every archive fixture the Archive & Extractor suites use still extracts & writes the same files.
- Plant: an installation with only `p7zip-full`. `verifiedToolPath('7-Zip')` must refuse it, because `7zz` is absent. A version check cannot catch this, since that package reports the same version as `7zip`.

## Done means

No supported platform installs `p7zip-full`, & the 7-Zip approval names the new artifact.

2026-12-10, correction. This order first called Debian 12's `p7zip-full` an old, unmaintained fork, & its planted test asked the version check to refuse it. The Purple Team did not check Debian's packages. The HRProprietary builder found that the package carries 7-Zip's own 26.02 code, so that test could not pass. The reason, the size, the first step & the test are corrected. MN-0003's decision is unchanged.

2026-12-31, recorded by the Quality Manager. **Closed into [WO-0027](WO-0027_CANON_V522.md),** canon's one order, by the Owner's word of 11:11 PM EST. It is item 8 of WO-0027's *The Owner's to add, or leave*, & waits for a dependency approval, as before.
