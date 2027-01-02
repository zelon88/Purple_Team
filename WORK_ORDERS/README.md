# Work Orders

A work order hands one job to the chat that owns the code. It must stand alone: a chat that has never seen this repository can read it & do the job. [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) says how the next job is chosen.

## An order is a floor, not a ceiling

An order says what must be true when it is done, & the tests that show it. **What else goes into a release, & which release carries an order, are the Owner's to decide,** at any time & by a word.

- **A chat builds what the Owner asks for,** whether or not an order mentions it. It never turns his instruction down, or puts it off, because an order says something else. Where it sees a risk it says so once, with what it would cost, & then does as he decides.
- **One version may carry several orders, & one order may take several versions.** The status notes say which items of which order a version carries. An order is `DONE` when the last of its items has shipped & its tests were seen.
- **Advice on size, timing or sequence is marked as advice.** The Owner may set it aside, & needs no reason.

None of this loosens what every release meets: the freeze, the approvals & the inspection.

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

## Not ours to tell yet

A work order for something [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) says waits is written in Town_Archive, & comes here the day it may be told. Any other is written here.

## Index

| ID | Title | For | Size | Waits for | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [WO-0001](WO-0001_CONVENTION_22_CHECK.md) | A check for convention 22 | Canon | Medium | – | DONE |
| [WO-0002](WO-0002_EDGE_UPDATE_BRANCH.md) | Bleeding Edge updates follow the default branch | Canon | Small | – | DONE |
| [WO-0003](WO-0003_APPROVAL_RENEWAL_2027.md) | Renew the dependency approvals before January 1st, 2027 | Dependency approvals | Large, in 4 batches | – | DONE |
| [WO-0004](WO-0004_REPLACE_GENISOIMAGE_SYSLINUX.md) | Replace Genisoimage & Syslinux Utils with xorriso | Canon | Medium | – | CLOSED |
| [WO-0005](WO-0005_REPLACE_P7ZIP.md) | Replace Debian 12's p7zip-full with 7-Zip proper | Canon | Small to Medium | – | CLOSED |
| [WO-0006](WO-0006_RAR_DECISION.md) | RAR: licence it or stop writing RAR | Canon, after the Owner | Small | – | CLOSED |
| [WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md) | A Model pipeline without MeshLab & PyMeshLab | HRConvert2 & Canon | Large | WO-0012, for canon's half | IN PROGRESS |
| [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md) | One expiry rule & one clock for approvals | Canon | Small to Medium | – | DONE |
| [WO-0009](WO-0009_HEADER_HARDWARE_LINE.md) | A header that makes no hardware claim of its own | Canon | Small | – | READY |
| [WO-0010](WO-0010_MODEL_PIPELINE_GATE.md) | The pipeline library's Model pipeline asks the gate | Canon | Medium | – | DONE |
| [WO-0011](WO-0011_ROOT_SANDBOX_PROC_SYS.md) | A sandbox root builds shows its tool /proc/sys read only | Canon | Small | – | DONE |
| [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) | Canon takes HRConvert2 v4.4.8, & runs what its approvals approve | Canon | Large | – | DONE |
| [WO-0013](WO-0013_NO_SCANNER_SANDBOX_AS_ROOT.md) | HRProtect never builds a scanner's sandbox as root | HRProtect | Large | – | IN PROGRESS |
| [WO-0014](WO-0014_HRDYNO.md) | HRDyno, an application that runs the whole Engine | HRDyno's own chat, then Canon | Large, in 4 parts | WO-0012 | IN PROGRESS |
| [WO-0015](WO-0015_PIPELINE_FALLBACK.md) | When one pipeline fails, the next gets a fair try | HRConvert2 | Medium to Large | – | DONE |
| [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md) | Canon takes the fallback, & approvals get one rule & one clock | Canon | Medium | WO-0015, for item 1. Both public releases, for item 5 | DONE |
| [WO-0017](WO-0017_LOOKING_GLASS.md) | The looking glass, a live view of a running Engine | Canon, then HRProtect for its rows | Medium to Large | – | READY |
| [WO-0018](WO-0018_AFTER_THE_THREE_HOLDS.md) | What the three holds of December 22nd ask for, & who writes it | HRConvert2, Canon & HRCloud3 | Medium | – | DONE |
| [WO-0019](WO-0019_UEFI_IMAGES_THAT_BOOT.md) | A bootable image boots by UEFI | HRConvert2, then Canon | Medium | The Owner's four decisions | READY |
| [WO-0020](WO-0020_CONFIG_UTILITY_READS_AS_PHP_DOES.md) | The configuration utility reads config.php as PHP does | Canon, first in its next version | Small | – | DONE |
| [WO-0021](WO-0021_CANON_NEXT.md) | **Canon's next version:** HRDyno comes in, & what has built up | Canon | Large, in 4 bites | – | DONE |
| [WO-0022](WO-0022_HRCONVERT2_NEXT.md) | **HRConvert2 v4.5.0:** what reading it by hand found, & what v4.4.9 left | HRConvert2 | Large | Canon v5.1.8 & WO-0024 part 1, for the sync alone | DONE |
| [WO-0023](WO-0023_HRCLOUD3_NEXT.md) | HRCloud3's next version: the canon sync, & what v1.1.6 left | HRCloud3 | Medium | WO-0021, for the sync | READY |
| [WO-0024](WO-0024_CANON_AFTER_V518.md) | **Canon after v5.1.8:** five faults of the Engine's, & what v5.1.8 left | Canon | Small, then Medium | – | CLOSED |
| [WO-0025](WO-0025_SANDBOX_IN_A_CONTAINER.md) | In a container, HRProtect & HRCloud3 sandbox, or say that they do not | HRProtect & HRCloud3 | Small | – | READY |
| [WO-0026](WO-0026_HRCONVERT2_V451.md) | **HRConvert2 v4.5.1:** every tool writes in a folder of its own, & a workflow hands on what a scan found | HRConvert2 | Medium | – | IN PROGRESS |
| [WO-0027](WO-0027_CANON_V522.md) | **Canon v5.2.2:** the products' changes to the Engine come home, & what canon's orders left | Canon's team | Large, in 2 bites | HRConvert2 v4.5.1's release, for bite 2 | READY |
| [WO-0028](WO-0028_HARDENED_WEB_SERVICE_DOCUMENTS.md) | Each install document says what a hardened web server service does, Ubuntu 26.04's first | A Tester or the Owner, then HRConvert2, canon & HRCloud3 | Small | – | READY |
| [WO-0029](WO-0029_HRCONVERT2_V452.md) | HRConvert2 v4.5.2: a security update | HRConvert2's team | Small | – | READY |
