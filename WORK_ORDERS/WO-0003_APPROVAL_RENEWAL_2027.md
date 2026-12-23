# WO-0003 Renew the dependency approvals before January 1st, 2027

**ID:** WO-0003
**Status:** DONE
**For:** The dependency approval chat
**Size:** Large overall, in four batches that each fit a Medium quota. See *Batches*.
**Answers:** Risk R-001
**Opened:** 2026-12-09
**Deadline:** every batch approved & pushed in canon before 2027-01-01
**Measured against:** HRProprietary `main`, & HRConvert2, HRCloud3 & HRProtect at their default branches, on 2026-12-09, with `hrconvert2-approvals.py --states`

## Why

Every dependency approval ever given expires on the same day: **January 1st, 2027.** On that day all of them lapse at once, in every product.

What that does to an installation, from canon's ABOUT_DEPENDENCIES.txt:

- **By default** (`--Require Current Dependency Approvals--` is FALSE), every pipeline keeps running. Each conversion that uses a lapsed approval writes a warning, once per request, & `-v` lists every lapsed record. That is noise, not an outage.
- **For an administrator who turned the setting on**, a pipeline whose record holds a lapsed approval is offered nowhere. Bubblewrap is approved in nearly every pipeline's record, so that is nearly every pipeline. With `--Virus Scanning--` on as well, the scanner's lapsed record means **every upload & conversion is refused.**

The administrators who turned that setting on are the security-minded ones. They are the users who will be hit hardest.

## What exists today, in canon

68 distinct dependencies are named across canon's records.

| State | Count | Dependencies |
| :--- | ---: | :--- |
| Approved in every record that names it | 12 | Assimp, Calibre, Dia, Inkscape, MeshLab, NumPy 3.14, OpenSCAD, PyMeshLab, Python 3.14, Syslinux Utils, Tesseract, pip 3.14 |
| Approved in some records & not audited in others | 13 | 7-Zip, Bubblewrap, ClamAV, FFMPEG, Genisoimage, ImageMagick, LibreOffice, PHP Zip, Poppler Utils, RAR, ScanCore, Tar, Zip |
| Never audited | 43 | APK, APT, Apache, AppArmor Utils, Coreutils, Curl, DNF, Dasel, E2fsprogs, FFprobe, File, Findutils, GXPS Utils, Git, Graphviz, Grep, MAT2, PDFInfo, PDFSeparate, PDFUnite, PHP, PHP Ext Installer, PHP OpenSSL, PHP Pcntl, PHP Posix, PHP Sodium, PHP Zlib, Pacman, Pandoc, Perl, Potrace, Prlimit, Procps, Python 3, Resvg, Shell, Systemd, Util-linux, XeLaTeX, Xvfb, YUM, msgconvert, yq |

Every approval in the first two rows expires on 01/01/2027.

The products agree with canon, with one exception to explain: **HRConvert2's Model record does not name MeshLab**, which canon's & HRCloud3's do.

## Where the work happens

- **Pipeline records are canon's.** Audit in `Resources/Pipelines/*/DEPENDENCY_APPROVALS.txt` in HRProprietary. The products take them at their next canon sync. Do not answer the same audit separately in each product.
- **Application records are each product's.** `Documentation/DEPENDENCY_APPROVALS.txt` holds what the application itself runs. Those are mostly in the never-audited row, & are not due on January 1st.
- **The records are authoritative.** The Engine reads them, & `hrconvert2-approvals.py` says *the manifest is the only source of facts*. If `2026_SUPPLY_CHAIN_AUDIT.xlsx` disagrees with a record, the record wins. Answer one question for the Owner: is the workbook generated from the records, or kept by hand beside them? If by hand, recommend how to generate it.

## Who approves

Approving or renewing a dependency is the **Owner's** decision (Quality Manual, section 7). This chat researches & writes each answer, & marks it as proposed in the status notes. The Owner approves a batch before it is pushed.

## What each renewal records

For each dependency, in its record's existing fields:

1. The **exact version** the products install today, & where it comes from. An approved vendor is not the same as an approved artifact. Name what is deployed, so the approval traces to it.
2. **Upstream status**: maintained or not, the latest release, & published advisories or CVEs open at the time of the audit.
3. The **sandbox profile** the pipeline runs it under, & whether `bisect.sh` has confirmed it is least privilege.
4. **Conditions**, if any. An approval may carry them, such as the configuration it was approved under.
5. Expires on **01/01/2028**.

## Embargoed reports

The records are public. Before writing a batch, ask the Owner privately whether any dependency in it is under an embargoed report. If one is, its record says no more than SOP-002 allows until the disclosure date. The renewal may carry a condition, but the condition is written in terms that do not identify the report. This work order names none, deliberately.

## Batches

Do them in this order. The first protects the boundary everything else relies on.

| Batch | Dependencies | Why this order |
| :--- | :--- | :--- |
| **A: Boundary** | Bubblewrap, ScanCore, ClamAV | The sandbox & the scanners. With virus scanning required, these lapsing stops everything. |
| **B: 3D models** | Assimp, MeshLab, PyMeshLab, NumPy 3.14, Python 3.14, pip 3.14, OpenSCAD | Parse untrusted models. |
| **C: Media & documents** | FFMPEG, ImageMagick, Inkscape, LibreOffice, Calibre, Tesseract, Poppler Utils, Dia | Parse untrusted media & documents. |
| **D: Archives** | 7-Zip, RAR, Tar, Zip, PHP Zip, Genisoimage, Syslinux Utils | Unpack untrusted archives. |

**For the 13 in the mixed row:** make each dependency's answer the same in every record that names it, or write in the record why one pipeline's approval differs from another's.

**After January 1st:** the 43 never-audited dependencies do not change state on that day. Triage them in Q1 2027. Parsers of untrusted input come first: Pandoc, Graphviz, Resvg, Potrace, XeLaTeX, MAT2, GXPS Utils, msgconvert, Dasel, yq, File & the PDF tools. Then the system base: APT, Apache, PHP & its extensions, Systemd, Coreutils & the rest.

## Tests

- `hrconvert2-approvals.py --check` in canon reports no lapsed or invalid approval for any dependency in batches A to D.
- `--states` on canon & on each product after its canon sync gives the same state for every dependency the product names.
- Plant a test: set one renewed approval's Expires on to 12/31/2026 in a scratch copy, & see `--check` & `-v` report it as lapsed on January 1st.

## Done means

All four batches are approved by the Owner & pushed in canon before January 1st, the products have taken them, & R-001 is closed in the risk register.

2026-12-10, correction. Item 5's expiry of 01/01/2028 conflicted with canon's step 5c, which this order did not check. MN-0003 adopts the December rule, & WO-0008 makes canon match. Conditions on a renewal name the approval they bind, as MN-0003 notes.

2026-12-11, recorded by the Quality Manager. **Grep joins the Q1 2027 triage**, by the Owner's word in the Purple Team chat: WO-0007 does not hold it (HOLD-0004). It runs only at setup, reading version strings, & reads nothing an upload holds, so it is triaged with the system base, not the parsers.

2026-12-12, recorded by the Quality Manager. **IN PROGRESS.** Canon v5.1.4 carries batches A to D. HRConvert2 (v4.4.5) & HRCloud3 have taken them. HRProtect takes them next week, & the order is DONE then. The Owner's ruling, MN-0005.

2026-12-21, recorded by the Quality Manager. **DONE**, as the Owner ruled in MN-0005. HRProtect v1.0.0, release pull request #9, carries batches A to D, & its `--states` agrees with canon's for all 28 of its dependencies, as [REL-HRProtect-v1.0.0](../RECORDS/RELEASES/REL-HRProtect-v1.0.0.md) saw. Every product has taken them. R-001 stays in the risk register until [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md) gives `--check` one expiry rule: until then it calls the six renewed sections off policy.

2026-12-23, recorded by the Quality Manager. An approval is held through the day it expires on, so the 2026 ones that were not renewed lapse on 2027-01-02, & not on January 1st. [NCR-0013](../RECORDS/NCR/NCR-0013.md) item 5.
