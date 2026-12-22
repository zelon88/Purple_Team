# DR-Poppler-Utils

**ID:** DR-Poppler-Utils
**Dependency:** Poppler Utils
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Extracts the text & the pages of a PDF.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | OCR, PDF | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The two pipelines & the poppler profile are HRConvert2's, & the profile does not set RequireSandbox yet. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | OCR, PDF | AUDITED | – | – |
| HRCloud3 | OCR, PDF | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        pdftotext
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
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 20.09 or later from the distribution's archive, run under the poppler sandbox profile. Flaws in
                                                  its PDF readers were open in both platforms' packages on 12/10/2026, & the profile does not set
                                                  RequireSandbox, so a host without a sandbox runs it unprotected, outside this approval. RequireSandbox for
                                                  the poppler profile is proposed.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It parses every PDF it is handed, through readers for fonts, images & encryption.
    1b Recent CVEs, issues or exploits            Debian 12's 22.12.0 lists eight 2026 CVEs open, among them CVE-2026-107705, a stack overflow reached by an
                                                  encrypted PDF, & Ubuntu 24.04's 24.02.0 lists at least seven as vulnerable, CVE-2026-131842 to 131847 &
                                                  CVE-2026-93653. Upstream fixes them in its monthly releases.
    1c Development activity & breakage risk       Very active, with a release every month.
    1d What it needs to function                  The PDF it reads & a folder to write in. No network.
    1e Can it be sandboxed or isolated            Yes. The pipelines run it under the poppler profile, which adds nothing to the Engine's base & does not set
                                                  RequireSandbox, so a host without a sandbox runs it unprotected. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own beyond the sandbox.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 freedesktop.org's Poppler, installed from each distribution's archive.
    1i Dependency traps for existing installs     A container without a sandbox runs it unprotected by default.
    2a System package versus a source build       The system package. Ubuntu 24.04 carries 24.02.0 & Debian 12 carries 22.12.0.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       20.09, the manifest's floor.
    2d Licensing implications of the build        GPL-2.0. It is run as a program & never linked.
    3a Distribution method                        The distribution's package, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `9d6bcd3040606bd7` | CURRENT |
