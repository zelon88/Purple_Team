# WO-0019 A bootable image boots by UEFI

**ID:** WO-0019
**Status:** READY
**For:** HRConvert2. Canon takes the pipeline.
**Size:** Medium: a loader to choose, build & have approved, & a test that starts a machine with it
**Waits for:** HRConvert2 v4.4.9, public, & the Owner's four decisions below
**Answers:** [NCR-0062](../RECORDS/NCR/NCR-0062.md), correction 3
**Opened:** 2026-12-22

## Why

HRConvert2 offers six kinds of bootable image. The two that boot by BIOS do so again from v4.4.9. The four for UEFI never have, because the loader in each is an empty file. v4.4.9 refuses them where the archive brings no loader of its own.

Most computers sold today start by UEFI, so these are the kinds a user is likeliest to want. The pipeline has nothing to correct. What is missing is a loader, which is somebody else's program. So this is a choice & an approval, & not a fix.

## Decisions, the Owner's

| # | What | Recommended |
| :---: | :--- | :--- |
| 1 | Which kinds stay | x86-64 & ARM64. The two of 32 bits, `x86` & `arm32`, are retired, because few machines start by 32 bit UEFI, & each kind kept is built, approved & tried again whenever the loader changes |
| 2 | Which loader | GRUB 2, subject to its audit. It reads the ISO's own file system, it is made for every kind above, & Debian & Ubuntu package it |
| 3 | Whether the hybrid, `iso_gpt-boot`, gets one for its UEFI half | Yes. It is offered as a hybrid of both |
| 4 | Which version carries it | The Owner's alone |

**Or none of it:** the four kinds come off `$UserBootableIsoArray` & out of the documents. That is a small change, & closes NCR-0062 as well.

## What to build

1. **The loader images,** by `generateBootloadersForBootableIsoSupport.sh`, from packages it names with their versions, & pinned by SHA-256 as now. The script stops where a loader is missing or empty, & never writes a stub. An image is as large as its loader needs.
2. **An archive's own loader still comes first,** & the kinds offered follow what boots.
3. **What the user meets.** A loader that finds no configuration says so, or gives a prompt. ABOUT_CREATING_BOOTABLE_ISO_IMAGES says what to put in the archive for an operating system to start, by BIOS & by UEFI.
4. **Secure Boot.** Where it is on, a machine refuses a loader that no key it trusts has signed. The document says so, & what a user can do.
5. **The approval,** under [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), of the loader as it is shipped & of what builds it.
6. **Whose programs we ship.** The tree names each loader's version, its licence & where its source is. ISOLINUX 6.04 is shipped already, so it is named the same way.
7. **README.md's line** says what boots & no more. Its words are the Owner's.

## Tests, including the ones that must fail

- Each kind is started in QEMU, with UEFI firmware of its own architecture, from a CD & from a disk: once from an archive that brings nothing, & once from one that brings a menu of its own. The check reads what the loader shows.
- With v4.4.9's images put back, each of those fails.
- The BIOS kinds boot as before.
- The script is handed an empty loader, & stops.

## Done means

An HRConvert2 release carries it, its inspection saw each kind boot, the loader's approval is merged, & the README says no more than was seen.
