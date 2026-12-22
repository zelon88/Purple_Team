# DR-Dia

**ID:** DR-Dia
**Dependency:** Dia
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts diagrams.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Drawing | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The pipeline is HRConvert2's, & so is the profile, which never runs it without a sandbox. No release fixes either flaw yet, so no fresh audit is due. |
| HRConvert2 | Drawing | AUDITED | – | – |
| HRCloud3 | Drawing | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        dia
    Programs                                      -
    Install type                                  apt
    Package                                       dia
    Minimum version                               0.97
    License                                       GPL-2.0
    Source                                        https://wiki.gnome.org/Apps/Dia
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               dia dfa6229542d016bd
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 0.97 or later from the distribution's archive, run under the dia sandbox profile, which never
                                                  runs without a sandbox. Two flaws reached by a .dia or a .wpg upload had no fix in any release on
                                                  12/10/2026, so the sandbox is what bounds them, & refusing wpg input until one ships is proposed. A fresh
                                                  audit is due when a fix is released.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It parses .dia project files & imports several vector formats, & is maintained slowly.
    1b Recent CVEs, issues or exploits            CVE-2026-77652, a heap overflow in the WPG importer, & CVE-2026-77658, a stack overflow from a .dia file's
                                                  network bus object, which was confirmed on upstream's master on 08/21/2026. Debian 12 lists both postponed,
                                                  with no fix in any release. The Drawing pipeline accepts both formats.
    1c Development activity & breakage risk       Slow. Development continues on GNOME's GitLab, & the distributions carry snapshots of it.
    1d What it needs to function                  The file it reads, a folder to write in, & its data in /usr/share/dia. No network & no display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the dia profile sets RequireSandbox. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own beyond the sandbox.
    1g Could another dependency do this better    Not for .dia. Nothing else reads it.
    1h Origin & supply chain risk                 GNOME's Dia, installed from each distribution's archive.
    1i Dependency traps for existing installs     Fixes arrive only as distribution snapshots, so an open flaw can stay open for a long time.
    2a System package versus a source build       The system package. Ubuntu 24.04 carries 0.98+git20240130 & Debian 12 carries 0.97.3+git20220525.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       0.97, the manifest's floor.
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
| 1 | 12/10/2026 | 01/01/2028 | `f561721eda63891c` | CURRENT |
