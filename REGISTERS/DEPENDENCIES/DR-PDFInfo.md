# DR-PDFInfo

**ID:** DR-PDFInfo
**Dependency:** PDFInfo
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Counts the pages of a PDF that Image & OCR are about to read.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Image, OCR | AUDITED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`. Its two pipelines were run themselves, under HRConvert2's poppler profile, & the same PDFs & scans gave the same results. |
| HRConvert2 | Image, OCR | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. It counted every PDF ImageMagick's approval 2 names before a page was drawn. A locked PDF & a scan of 1,001 pages were refused, & so was a PDF to every page where PDFInfo was missing. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        pdfinfo
    Programs                                      -
    Install type                                  apt
    Package                                       poppler-utils
    Minimum version                               20.09
    License                                       GPL-2.0
    Source                                        https://poppler.freedesktop.org
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               poppler ac4a1a39bbdefe8a
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 20.09 or later from the distribution's archive, to count a PDF's pages for Image & OCR, through
                                                  readPdfPageCount() alone, which gives it the PDF's path & nothing else. The poppler profile does not set
                                                  RequireSandbox, so that function refuses to ask it where no sandbox was built. A pipeline that gives it a
                                                  password, a web address or another of its options needs a fresh audit. Identify & PDF run it as well, & this
                                                  does not cover them.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It opens a PDF, prints what the PDF says of itself, & draws nothing.
    1b Recent CVEs, issues or exploits            On 12/22/2026 Ubuntu 24.04's 24.02.0-1ubuntu9.11 has seven flaws open, CVE-2026-131842 to 131847 &
                                                  CVE-2026-93653, & Debian 12's 22.12.0-2+deb12u3 has those & more, CVE-2026-107705 among them. As each is
                                                  described, none is in what is asked of it here: they are in drawing a page, in the fonts, pictures &
                                                  functions a page uses, in signatures & forms, in reading from the web, in pdfdetach & pdftohtml, or need a
                                                  password of more than 127 bytes. A flaw in how a PDF is opened would be in reach, & the sandbox is what
                                                  holds one.
    1c Development activity & breakage risk       Very active, with a release every month. The line it prints a count on has not changed between 22.02.0 &
                                                  24.02.0.
    1d What it needs to function                  The PDF. It writes nothing, & has no network. It runs no other program: over 438 jobs it started none.
    1e Can it be sandboxed or isolated            Yes, under the poppler profile, which adds nothing to the Engine's base. The profile does not set
                                                  RequireSandbox, so readPdfPageCount() asks whether a sandbox was built, & counts nothing without one. Image
                                                  & OCR then refuse the PDF, with 8004 & 15018. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own beyond the sandbox.
    1g Could another dependency do this better    No. ImageMagick says how many pages it gave, & this count is there to check that, so it has to come from
                                                  another program.
    1h Origin & supply chain risk                 freedesktop.org's Poppler, installed from each distribution's archive.
    1i Dependency traps for existing installs     Without a count, because PDFInfo is missing or a PDF is locked or damaged, Image gives no picture of every
                                                  page & OCR reads no scan, & the user is told. A single picture asks for the first page alone & needs no
                                                  count.
    2a System package versus a source build       The system package. Ubuntu 24.04 carries 24.02.0 & Debian 12 carries 22.12.0.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       20.09, the manifest's floor, which is Debian 11's & was not run. 22.02.0, from Ubuntu 22.04, & 24.02.0 said
                                                  the same of 41 PDFs, of 1 to 1,001 pages, one of them locked & so without a count.
    2d Licensing implications of the build        GPL-2.0. It is run as a program & never linked.
    3a Distribution method                        The distribution's package, poppler-utils, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends. Each product's own installer was run on a clean Ubuntu 24.04, &
                                                  brought it.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/22/2026 | 01/01/2028 | `b69227ba19eceb6c` | CURRENT |
