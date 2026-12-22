# DR-Inkscape

**ID:** DR-Inkscape
**Dependency:** Inkscape
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts SVG drawings.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | SVG | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The pipeline is HRConvert2's, & so is the profile, which never runs it without a sandbox. |
| HRConvert2 | SVG | AUDITED | – | – |
| HRCloud3 | SVG | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        inkscape
    Programs                                      -
    Install type                                  apt
    Package                                       inkscape
    Minimum version                               1.2
    License                                       GPL-3.0
    Source                                        https://inkscape.org
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               inkscape 3603401ce00b7bb1
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 1.2 or later from the distribution's archive, run under the inkscape sandbox profile, which
                                                  never runs without a sandbox, because an SVG can name a file on the host. That is what bounds CVE-2026-4980
                                                  on a host whose package lacks its fix, as Ubuntu 24.04's does without Ubuntu Pro.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It renders SVG, which can name other files, & its extensions run Python.
    1b Recent CVEs, issues or exploits            CVE-2026-4980, a host file read through XInclude, is fixed in Debian 12's security update, 1.2.2-2+deb12u1,
                                                  & in 1.3 & later upstream. Ubuntu 24.04 fixes it in 1.2.2-2ubuntu12+esm1, through Ubuntu Pro alone, so its
                                                  ordinary package does not. CVE-2025-15523 affects macOS alone.
    1c Development activity & breakage risk       Active. 1.4.4 is the current stable release, of May 2026, & 1.5 is in development.
    1d What it needs to function                  The file it reads, a folder to write in, & its data in /usr/share/inkscape & /etc/inkscape. No network & no
                                                  display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the inkscape profile sets RequireSandbox. bisect.sh has not been run on
                                                  it.
    1f Security options & hardened configuration  None of its own beyond the sandbox.
    1g Could another dependency do this better    No. Nothing else here converts between as many vector formats.
    1h Origin & supply chain risk                 The Inkscape project, installed from each distribution's archive.
    1i Dependency traps for existing installs     A host without the fix keeps the XInclude read, & the sandbox is then all that bounds it.
    2a System package versus a source build       The system package. Ubuntu 24.04 & Debian 12 both carry 1.2.2.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       1.2, the manifest's floor.
    2d Licensing implications of the build        GPL-3.0. It is run as a program & never linked.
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
| 1 | 12/10/2026 | 01/01/2028 | `da46bf230c76c8dc` | CURRENT |
