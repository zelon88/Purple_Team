# WO-0005 Replace Debian 12's p7zip-full with 7-Zip proper

**ID:** WO-0005
**Status:** READY
**For:** Canon, with the dependency approval chat
**Size:** Small to Medium
**Answers:** MN-0003, REL-HRProprietary-v5.1.4 decision 9
**Opened:** 2026-12-10
**Deadline:** before 01/01/2028

## Why

On Debian 12, the Docker image's base, "7-Zip" comes from `p7zip-full`, an old fork of 7-Zip that is no longer maintained. The Owner's condition of 11/02 ruled that package out by name. MN-0003 approves it once, for 2027, as its final approval. 7-Zip is the Archive pipeline's only extractor, so every archive format a user uploads depends on it.

## What to build

1. Install 7-Zip from its maintained source, as `7zz`: the `7zip` package where the platform has one, or the official build from 7-zip.org, verified against its published hash. Record which, per platform, including the Docker image.
2. Point `verifiedToolPath('7-Zip')` at it, & keep the minimum version check numeric.
3. The dependency approval chat audits the new artifact, by its exact version, & the Owner approves it.

## Tests

- Every archive fixture the Archive & Extractor suites use still extracts & writes the same files.
- Plant: an installation with only `p7zip-full`. The version check must refuse it.

## Done means

No supported platform installs `p7zip-full`, & the 7-Zip approval names the new artifact.
