# DR-Tesseract

**ID:** DR-Tesseract
**Dependency:** Tesseract
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 2

**Use:** Reads the text in a picture.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | OCR | AUDITED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`. The pipeline & the profile are HRConvert2's, & the same scans of up to 200 pages & the same pictures gave the same text. |
| HRConvert2 | OCR | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. It read scans of 1 to 1,000 pages, every page in order, & a picture in each type OCR takes. |
| HRCloud3 | OCR | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        tesseract
    Programs                                      -
    Install type                                  apt
    Package                                       tesseract-ocr tesseract-ocr-eng
    Minimum version                               4.0
    License                                       Apache-2.0
    Source                                        https://github.com/tesseract-ocr/tesseract
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               tesseract 945a64c8b948ecd1
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 4.0 or later from the distribution's archive, run under the tesseract profile, which never runs
                                                  without a sandbox, with only the models the distribution installs, read only. A picture a stranger made can
                                                  reach faults that neither platform has fixed, so the sandbox & OCR's time limit are what hold it. A pipeline
                                                  that loads a model from anywhere else, or runs it under another profile, needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, inside its sandbox. It reads pictures & models in C++, & 2026 has found faults in both.
    1b Recent CVEs, issues or exploits            This corrects approval 1, which said that every open flaw needs a crafted model. Upstream's 5.5.5, of
                                                  11/26/2026, fixes nine security advisories, & 5.5.6, of 12/19/2026, many more faults: by its maker's word,
                                                  crashes, memory errors & endless loops that a crafted picture reaches as well as a crafted model. Debian
                                                  12's 5.3.0 & Ubuntu 24.04's 5.3.4 are older than both. Debian also lists 14 flaws in reading a model, which
                                                  no upload can supply here, & those Ubuntu calls fixed are fixed for Ubuntu Pro's subscribers alone.
    1c Development activity & breakage risk       Very active. 5.5.6 is current, two releases came in the last month, & both distributions carry 5.3.
    1d What it needs to function                  The picture, a folder to write in, & its models in /usr/share/tesseract-ocr & /usr/share/tessdata. No
                                                  network. It reads a picture by what it holds & not by its name, so a TIFF of several pages named png is read
                                                  too. It runs no other program: over 438 jobs it started none.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the tesseract profile sets RequireSandbox. From v4.4.9 & v5.1.7 that
                                                  profile also sets three variables, for the ImageMagick that draws OCR's pages under it, & Tesseract reads
                                                  none of them. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own beyond the sandbox, the time limit & the models read only.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 The tesseract-ocr project, installed from each distribution's archive with its English model.
    1i Dependency traps for existing installs     A model added to the host from anywhere else is trusted as the distribution's are.
    2a System package versus a source build       The system package: 5.3.4-1build5 on Ubuntu 24.04 & 5.3.0-2 on Debian 12. A source build would bring 5.5.6's
                                                  fixes, at the cost of owning every update after it.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       4.0, the manifest's floor, which was not run. 4.1.1, from Ubuntu 22.04, & 5.3.4 read the same words from the
                                                  same picture as a jpg, a png, a gif, a webp & a bmp.
    2d Licensing implications of the build        Apache-2.0, compatible with GPLv3.
    3a Distribution method                        The distribution's packages, tesseract-ocr & tesseract-ocr-eng.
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
| 1 | 12/10/2026 | 01/01/2028 | `b98f4fbf1e91bc32` | RETIRED 12/22/2026, replaced by approval 2 |
| 2 | 12/22/2026 | 01/01/2028 | `a4ab506545413c8b` | CURRENT |
