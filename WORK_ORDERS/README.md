# Work Orders

A work order hands one job to the chat that owns the code. It must stand alone: a chat that has never seen this repository can read it & do the job. [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) says how the next job is chosen.

## Lifecycle

| Status | Meaning |
| :--- | :--- |
| `READY` | Written & waiting for quota. |
| `IN PROGRESS` | Handed to a chat. |
| `DONE` | Shipped. The record says in which version & what changed from the order. |
| `CLOSED` | Not done, with the reason. A normal outcome. |

## Size

`Small`, `Medium` or `Large`, matched to the quota classes in SOP-004.

## Shape

Copy this:

```
# WO-0000 Title

**ID:** WO-0000
**Status:** READY
**For:** the chat that owns the code
**Size:** Small / Medium / Large, & what that buys
**Waits for:** what must ship first, where something must
**Answers:** the record or aspiration this comes from
**Opened:** YYYY-MM-DD

## Why
## What to build
## Tests, including the ones that must fail
## Done means
```

## Embargo

A work order for a vulnerability still under disclosure is not written here. It goes to the Owner privately, & a stub follows the rules of [WI-001](../WI/WI-001_EMBARGOED_RECORD_STUB.md).

## Index

| ID | Title | For | Size | Waits for | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [WO-0001](WO-0001_CONVENTION_22_CHECK.md) | A check for convention 22 | Canon | Medium | – | READY |
| [WO-0002](WO-0002_EDGE_UPDATE_BRANCH.md) | Bleeding Edge updates follow the default branch | Canon | Small | – | DONE |
| [WO-0003](WO-0003_APPROVAL_RENEWAL_2027.md) | Renew the dependency approvals before January 1st, 2027 | Dependency approvals | Large, in 4 batches | – | DONE |
| [WO-0004](WO-0004_REPLACE_GENISOIMAGE_SYSLINUX.md) | Replace Genisoimage & Syslinux Utils with xorriso | Canon | Medium | – | READY |
| [WO-0005](WO-0005_REPLACE_P7ZIP.md) | Replace Debian 12's p7zip-full with 7-Zip proper | Canon | Small to Medium | – | READY |
| [WO-0006](WO-0006_RAR_DECISION.md) | RAR: licence it or stop writing RAR | Canon, after the Owner | Small | The Owner | READY |
| [WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md) | A Model pipeline without MeshLab & PyMeshLab | HRConvert2 & Canon | Large | WO-0012, for canon's half | IN PROGRESS |
| [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md) | One expiry rule & one clock for approvals | Canon | Small to Medium | Built with WO-0016 | READY |
| [WO-0009](WO-0009_HEADER_HARDWARE_LINE.md) | A header that makes no hardware claim of its own | Canon | Small | – | READY |
| [WO-0010](WO-0010_MODEL_PIPELINE_GATE.md) | The pipeline library's Model pipeline asks the gate | Canon | Medium | – | DONE |
| [WO-0011](WO-0011_ROOT_SANDBOX_PROC_SYS.md) | A sandbox root builds shows its tool /proc/sys read only | Canon | Small | – | DONE |
| [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) | Canon takes HRConvert2 v4.4.8, & runs what its approvals approve | Canon | Large | HRConvert2's kit | READY |
| [WO-0013](WO-0013_NO_SCANNER_SANDBOX_AS_ROOT.md) | HRProtect never builds a scanner's sandbox as root | HRProtect | Large | – | READY |
| [WO-0014](WO-0014_HRDYNO.md) | HRDyno, an application that runs the whole Engine | HRDyno's own chat, then Canon | Large, in 4 parts | WO-0012 | READY |
| [WO-0015](WO-0015_PIPELINE_FALLBACK.md) | When one pipeline fails, the next gets a fair try | HRConvert2 | Medium to Large | – | READY |
| [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md) | Canon takes the fallback, & approvals get one rule & one clock | Canon | Medium | WO-0012 & WO-0015 | READY |
