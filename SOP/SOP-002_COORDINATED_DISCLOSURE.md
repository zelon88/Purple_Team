# SOP-002 Disclosure

**ID:** SOP-002
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner. Written again on 2026-12-23 at his word, [MN-0013](../MEETINGS/MN-0013.md)

## Purpose

Tell people what is wrong in the software they run, as soon as we know it, in words they can act on.

**The Quality Manager's job here is to tell, & not to keep.** Nobody looks through our work for something to hold back.

## Our own products

This is for what we find ourselves. *A report from outside*, below, is for what somebody else brings us.

1. **Record it in full, the day it is known to be so.** An NCR here, in the open: what is wrong, which versions of which products, who it reaches & what that takes, how it was seen, & what to do until a fix is installed. No stub, & no title that says nothing.
2. **Fix it where it was found,** in that product's own copy of the Engine, & write it in the reconciliation file. Another product that has it takes the same lines. Nobody waits for canon, & canon takes it when it reconciles.
3. **Release the fix, & tag it at once,** under [SOP-005](SOP-005_RELEASE.md).
4. **Say it plainly.** The CHANGELOG has its one line of what was wrong, with the record's number. The release page puts it first, with what to do. Neither says *Harden* where something was broken.
5. **An advisory** goes out where somebody who runs the product has to act: a Critical finding, or a way round the sandbox. The Quality Manager writes it, & the Owner publishes it.
6. **The record stays open** until each product that has the fault has released its fix. Its *Products* line says which has.

**A working exploit is never published.** A record says what is wrong, where & how bad it is. It holds no code & no file that does it.

### A report from outside

It comes through the affected repository's **Security** tab, & is the reporter's as much as ours. Each product's `SECURITY.md` promises them a private advisory that is published once the fix has shipped, & we keep that. So its fix is made first of everything, & waits for nothing. The record is written here in full with the advisory, & names whoever reported it, unless they ask not to be named.

### The one exception, which is the Owner's

**A flaw by which a stranger takes over a server with nothing else needed.** His rule of 2026-12-19: the feature is pulled or turned off, nothing is said while the fault can still be used, & it is told in full the day the fix is out.

Whoever finds one tells him the same day. He says that it is one, for that finding alone. A fault the sandbox bounds is not, & neither is one that needs another flaw first.

## Somebody else's software

A flaw we report in a program or library we use is its maintainers' to publish first, because their users are the ones exposed.

1. Report it privately, under [SOP-001](SOP-001_UPSTREAM_DEFECTS.md).
2. **Say in the open what we did about it here:** which dependency, what our product turned off, patched or replaced, & from which version. Only what the flaw is waits.
3. **It waits until they publish, or for 90 days from our report,** whichever comes first, unless the Owner sets another day.

The list of what waits, with each one's day, is in Town_Archive, `NOTES/HonestRepair/EMBARGOES_PRIVATE.md`. Nothing of our own products is on it.

## Supported versions

Security fixes are made for the latest tagged release, the `latest` Docker image & Bleeding Edge, the default branch. Older tags get no backports. Each product's `Documentation/SECURITY.md` says this to the public.

## Controls

| Control | Automated |
| :--- | :--- |
| No finding of ours is kept behind a stub. | Yes: [`embargo_check.py`](../TOOLS/embargo_check.py) fails where a record is marked `EMBARGOED`. |
| Every product that has a fault gets its fix. | Partly: a record's *Products* line, & [`drift_check.py`](../TOOLS/drift_check.py). |
| What we reported elsewhere is told when its day comes. | No. The Quality Manager reads the list at each planning cycle, [SOP-006](SOP-006_PLANNING_AND_QUALITY_CYCLE.md). |
