# DR-File

**ID:** DR-File
**Dependency:** File
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Tells what a copy a scan staged holds, for HRProtect's Identify.
**Approved:** 12/25/2026, by the Owner: [#PRNUM](https://github.com/zelon88/Purple_Team/pull/PRNUM), for HRProtect v1.1.0
**Expires:** 01/01/2028
**Facts from:** HRProtect v1.1.0's candidate 9, `164dece`, tree `be1ab259aa97`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProtect | Identify | AUDITED | – | 12/25/2026, on candidate 9, in the same runner. `--app-scan` had the scanners' account run file 1:5.45-3build1 under the generic profile, as `file -00`, alone & with --mime & --extension, on twelve staged copies: archives, two of them encrypted & one cut short, a program named .jpg, text & EICAR's test file. It named each, & Identify called the program suspicious. Debian 12's 5.44 was not run. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        file
    Programs                                      -
    Install type                                  apt
    Package                                       file
    Minimum version                               5.43
    License                                       BSD-2-Clause
    Source                                        https://www.darwinsys.com/file
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               generic 69f3603a6a70dc54
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/25/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the distribution ships file, 5.43 or later, run by HRProtect's scanners' account for the
                                                  Identify pipeline, in a sandbox under the generic profile, which sets RequireSandbox, on copies a scan
                                                  staged: as file -b, alone & with --mime or --extension, on one, & as file -00, alone & with either, on up to
                                                  200 beneath one folder. It reads the system's own magic database. Identify keeps of what it prints a
                                                  description of at most 300 characters, every control character a space, a type & a list of extensions. A
                                                  magic file an administrator or a user supplies, another option, or another product's use needs a fresh
                                                  audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It reads every file it is handed by its content, which makes it a parser of whatever a scan
                                                  stages.
    1b Recent CVEs, issues or exploits            Debian's tracker lists none open for Debian 12's 5.44 on 12/25/2026, & Ubuntu 24.04 has 5.45. 5.43 fixed
                                                  CVE-2022-48554, a read past a buffer on the stack, which is why it is the floor, & 5.38 fixed
                                                  CVE-2019-18218, a heap overflow reading CDF. Upstream's newest is 5.48, of June 2026.
    1c Development activity & breakage risk       Maintained by Christos Zoulas, with releases in 2026. Every option used is years old.
    1d What it needs to function                  The files it is handed & the system's magic database. No network & no display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the generic profile sets RequireSandbox, & the scanners' account builds
                                                  the sandbox.
    1f Security options & hardened configuration  The sandbox, & its own limits on how far into a file it reads, left at their defaults.
    1g Could another dependency do this better    No. Nothing else names as many kinds of file.
    1h Origin & supply chain risk                 Christos Zoulas's file, from each distribution's signed archive.
    1i Dependency traps for existing installs     None. Nearly every Debian & Ubuntu has it already.
    2a System package versus a source build       The system's: 1:5.45-3build1 on Ubuntu 24.04 & 1:5.44-3 on Debian 12.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       5.43, the manifest's floor, for CVE-2022-48554.
    2d Licensing implications of the build        BSD-2-Clause. It is run as a program & never linked.
    3a Distribution method                        The distribution's package, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends installs the package file where it is missing.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/25/2026 | 01/01/2028 | `a5a7ac326ea59570` | CURRENT |
