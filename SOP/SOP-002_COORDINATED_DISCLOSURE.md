# SOP-002 Disclosure

**ID:** SOP-002
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-25, approved by the Owner in his comment on #141. First approved 2026-12-11, as *Coordinated Disclosure & Quiet Fixes*.

## Purpose

"Your job is disclosure. Not concealment." The Owner, 12/23. What is wrong in what people run is told to them in full, the day it is known, so they can act on it.

## Scope

Every vulnerability in a HonestRepair product or in a dependency one runs, whether a reporter sends it to us or we find it ourselves.

## Supported versions

Security fixes are made for the latest tagged release, the `latest` Docker image & Bleeding Edge, the default branch. Older tags get no backports. Each product's `Documentation/SECURITY.md` states this to the public.

## Procedure

1. **Receive.** Reports arrive through the affected repository's **Security** tab. Every report is accepted & answered. A finding of our own is treated the same way.
2. **Record it in full,** here, the day it is known: what is wrong, where, how bad it is, which versions have it, & what a user can do. No record is a stub. Only what *Not ours to tell yet* names waits.
3. **Fix it where it is.** The product that has it fixes it & ships, without waiting for canon or for another product. Where the Engine has it, canon takes the fix when it reconciles, & the reconciliation record names the code that changed.
4. **Say it plainly.** The fix ships at once. Its CHANGELOG entry says what was wrong & what a user should do.
5. **Track adoption.** The record's **Products** field lists every affected product. It stays open until each one has shipped the fix or is recorded as not exposed.
6. **Advise.** The Quality Manager drafts the security advisory, & the Owner publishes it.
7. **Credit.** Reporters are credited publicly once the fix ships, unless they ask not to be.

## Not ours to tell yet

Three kinds wait, each until its day. Nothing else does.

| It is | It waits | Meanwhile it is kept |
| :--- | :--- | :--- |
| A flaw serious enough to take over the server. The Owner's rule of 12/19. | Until it is fixed. It is told in full the day its fix ships. | In Town_Archive, written the day it is found, & the Owner is told that day. He says whether it is one. |
| A flaw we report to another project. | Until its maintainers publish it, unless the Owner sets another day. | In our report to them, & in Town_Archive. |
| A report from outside. | As its product's `SECURITY.md` promises the reporter: until the fix has shipped. | In its private advisory. |

## Rules

- A working exploit is never published. A record says what is wrong, where & how bad it is, & holds no code or file that does it.
- Publishing an advisory, & whether a flaw takes over the server, are the Owner's decisions.

## Controls

| Control | Automated |
| :--- | :--- |
| A fault of ours is kept from the people who run it. | No. Whoever finds it records it that day, & an Inspector's record holds every finding, by [WI-003](../WI/WI-003_RELEASE_INSPECTION.md). |
| Every affected product adopts the fix. | Partly: [`drift_check.py`](../TOOLS/drift_check.py) shows which applications lag canon. |
