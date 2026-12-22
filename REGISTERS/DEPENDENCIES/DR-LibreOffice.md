# DR-LibreOffice

**ID:** DR-LibreOffice
**Dependency:** LibreOffice
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 2

**Use:** Converts office documents, & is never run without a sandbox.
**Approved:** 12/21/2026, by the Owner: [#94](https://github.com/zelon88/Purple_Team/pull/94), for [WO-0012](../../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) item 5
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.1.7's candidate of 12/21/2026, tree `41313d3416e3`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Document, OCR | AUDITED | – | – |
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
    Approved on                                   12/21/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved for headless conversion with --convert-to, under the libreoffice sandbox profile alone, & never
                                                  without a sandbox: the profile sets RequireSandbox, & from HRProprietary v5.1.7 the shared module refuses a
                                                  conversion no sandbox was built for, whatever the profile or the settings say. Run for this audit at
                                                  4:24.2.7-0ubuntu0.24.04.7 on Ubuntu 24.04, & judged from Debian's tracker at 4:7.4.7-1+deb12u14 on Debian
                                                  12. Approved at those or a later version from the distribution's own signed archive. Neither carries the
                                                  fixes upstream has announced since 10/05/2026, & some of those flaws need only that a document is loaded or
                                                  written, so the sandbox is all that stands between them & the host, & taking a release that has the fixes is
                                                  proposed. A fresh audit is due when the source, the package list, the profile or the module's command
                                                  changes, or when anything but Document & OCR runs it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It parses every office format it is handed in C++, & a document can carry macros, embedded
                                                  objects & links. On Ubuntu's 24.2.7 a conversion ran no macro of the document's: a spreadsheet whose cell
                                                  calls one was converted three ways & it never ran, where it ran when the same file was opened with macros
                                                  allowed.
    1b Recent CVEs, issues or exploits            Many, & neither platform is current. Upstream has published 52 advisories in 2026, 31 of them since 11/01,
                                                  the newest, CVE-2026-101931 & 101932, on 12/18. Ubuntu's package is of 09/28/2026 & carries the fixes
                                                  upstream announced on 09/21, & its tracker lists the later ones as needing evaluation. Debian 12's lists 43
                                                  of 2026 open. A conversion does what several of them need: it loads a document, which is where
                                                  CVE-2026-101892, code execution through an ODF form control, & CVE-2026-101929, 101932 & 101933, in reading
                                                  a protected Basic library, are, & it writes one, which is where CVE-2026-87932, an arbitrary file write
                                                  during DOCX export, is. At least five more, CVE-2026-63277, 101353, 104007, 104692 & 104920, go through Java
                                                  or an embedded database.
    1c Development activity & breakage risk       Very active. 26.8.3, of 11/12/2026, is the newest release found, & 26.8 is maintained until 06/13/2027. 26.2
                                                  ended on 11/30/2026. Ubuntu 24.04 carries 24.2.7 & Debian 12 7.4.7, neither of them maintained upstream,
                                                  with fixes backported by each.
    1d What it needs to function                  The file it reads, a folder to write in, & its configuration in /etc/libreoffice & /etc/java. No network &
                                                  no display. No Java, Base or database driver either: 35 conversions, to each of the 21 formats it writes &
                                                  from 14 of those it reads, succeeded with none of them there.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one. The libreoffice profile sets RequireSandbox & adds two folders of /etc &
                                                  two variables to the base sandbox. Seen from inside, as canon's module builds it: an account of the Engine's
                                                  own with no capability, no network & no way to make a user namespace; a copy of the one document, read only;
                                                  & the user's own session folder, which it can write & whose other files it can read & replace. No other
                                                  folder of the application's is shown. Where none could be built the module refused, with error 2004, on a
                                                  host & in a container, with the profile as it is & with RequireSandbox taken out of it. Giving it an empty
                                                  folder to write in, as the Model pipeline gives its tools, would keep that user's other files from it, & is
                                                  proposed.
    1f Security options & hardened configuration  Run with --headless, --convert-to & the output format named, from a new profile folder in the sandbox's own
                                                  /tmp each time. PHP Zip blanks the outside links in a packaged document before it is handed over. A document
                                                  that is not a package is handed over as it is. Each conversion is held to 512 MiB & 600 seconds by default.
    1g Could another dependency do this better    No. Nothing else converts as many office formats.
    1h Origin & supply chain risk                 The Document Foundation, installed from each distribution's signed archive.
    1i Dependency traps for existing installs     A distribution's package runs months behind upstream's security releases. A host that can build no sandbox
                                                  converts no document with it at all, a container started without the options the Dockerfile names among
                                                  them. The two packages the manifest names bring Base, its database drivers &, as a recommendation, a Java
                                                  runtime, which no conversion tried here needed, & asking for Writer, Calc, Impress, Draw & Math alone is
                                                  proposed.
    2a System package versus a source build       The system package today. Three ways would bring the fixes: The Document Foundation's own packages of 26.8,
                                                  pinned by SHA-256 as a copy of ours, at the cost of owning every update after them; for the Docker image,
                                                  Debian 13, whose security archive carries 26.8.3.1; & on Ubuntu 24.04 noble-backports, which carries
                                                  26.2.7.3, without the fixes made only in 26.8 & from a series upstream has ended.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       The manifest's floor of 7.0 is older than either platform's package & than anything upstream maintains. This
                                                  approval covers the versions its conditions name.
    2d Licensing implications of the build        MPL-2.0. It is run as a program & never linked.
    3a Distribution method                        The distribution's packages, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled. Ubuntu's packages were fetched from its archive & matched its signed index, & the
                                                  readings here ran on their files.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `0c20a68a05bd6d15` | RETIRED 12/21/2026, replaced by approval 2 |
| 2 | 12/21/2026 | 01/01/2028 | `2b5ec79bf88d04d9` | CURRENT |
