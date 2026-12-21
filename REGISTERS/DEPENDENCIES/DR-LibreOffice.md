# DR-LibreOffice

**ID:** DR-LibreOffice
**Dependency:** LibreOffice
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts office documents.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Document, OCR | CARRIED | – | – |
| HRConvert2 | Document, OCR | AUDITED | – | – |
| HRCloud3 | Document, OCR | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        soffice
    Programs                                      -
    Install type                                  apt
    Package                                       libreoffice libreoffice-java-common
    Minimum version                               7.0
    License                                       MPL-2.0
    Source                                        https://www.libreoffice.org
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               libreoffice 720b1235365abd53
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved for headless conversion under the libreoffice sandbox profile alone, which never runs without a
                                                  sandbox. The distribution packages carry flaws that LibreOffice 26.2.7 & 26.8.2 fixed in November 2026, some
                                                  of them reached by converting a document, so the sandbox is what bounds them, & taking The Document
                                                  Foundation's own 26.8 release as HRConvert2's own copy, as Calibre's is taken, is proposed. A fresh audit is
                                                  due when the packages take those fixes or the source changes.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It parses every office format it is handed, & macros & embedded objects are code a document
                                                  carries.
    1b Recent CVEs, issues or exploits            Upstream's November 2026 advisories, fixed in 26.2.7 & 26.8.2, include code execution reached by conversion
                                                  or export, among them CVE-2026-87932, a file write during DOCX export. Debian 12's 7.4.7 lists 41 2026 CVEs
                                                  open, & Ubuntu 24.04's 24.2.7 lists several as needing evaluation. HRConvert2 offers no Base document, which
                                                  narrows CVE-2026-84443.
    1c Development activity & breakage risk       Very active. 26.8.3 is current, & 26.2 reached its end on 11/30/2026. Ubuntu 24.04 carries 24.2.7 & Debian
                                                  12 carries 7.4.7, with fixes backported by each.
    1d What it needs to function                  The file it reads, a folder to write in, & its configuration in /etc/libreoffice & /etc/java. No network &
                                                  no display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the libreoffice profile sets RequireSandbox. bisect.sh ran against it in
                                                  canon on 12/09/2026, & its stages are not in order of width, so it shows which stages convert rather than
                                                  proving the profile minimal.
    1f Security options & hardened configuration  Run with --convert-to, which implies headless, & the output format named, in a sandbox with no network.
    1g Could another dependency do this better    No. Nothing else converts as many office formats.
    1h Origin & supply chain risk                 The Document Foundation, installed from each distribution's archive.
    1i Dependency traps for existing installs     A distribution's package runs months behind upstream's security releases. A host that leaves the sandbox off
                                                  has nothing between those flaws & the host.
    2a System package versus a source build       The system package today. The Document Foundation publishes its own packages of 26.8, & taking them would
                                                  close the November flaws at the cost of owning every update after them.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       7.0, the manifest's floor.
    2d Licensing implications of the build        MPL-2.0. It is run as a program & never linked.
    3a Distribution method                        The distribution's packages, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `0c20a68a05bd6d15` | CURRENT |
