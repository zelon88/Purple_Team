# DR-OpenSCAD

**ID:** DR-OpenSCAD
**Dependency:** OpenSCAD
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Renders OpenSCAD models.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch B, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Scad | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The pipeline & the openscad profile are HRConvert2's. Debian's tracker lists no open flaw in it, & none was published since the audit, so no fresh one is due. |
| HRConvert2 | Scad | AUDITED | – | – |
| HRCloud3 | Scad | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        openscad
    Programs                                      -
    Install type                                  apt
    Package                                       openscad
    Minimum version                               2021.01
    License                                       GPL-2.0
    Source                                        https://openscad.org
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               openscad c3ec80f7d41d5fe6
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 2021.01 from the distribution's archive, run under the openscad sandbox profile. Upstream's last
                                                  release is of 01/31/2021, & its fixes since reach only development snapshots, so a flaw published now may
                                                  reach no distribution package. A fresh audit is due if one is published.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It evaluates a .scad program, which is code an upload carries, & renders what it describes.
    1b Recent CVEs, issues or exploits            None open in Debian's tracker on 12/09/2026, which lists CVE-2020-28599, CVE-2020-28600, CVE-2022-0496 &
                                                  CVE-2022-0497 as resolved.
    1c Development activity & breakage risk       Development continues in snapshots, & the newest stable release is still 2021.01, so the package changes
                                                  only by distribution patches.
    1d What it needs to function                  Its library under /usr/share/openscad, & processor & memory in proportion to the model. No network.
    1e Can it be sandboxed or isolated            Yes. The Scad pipeline runs it under the openscad profile, with /usr/share/openscad read only. The profile
                                                  does not set RequireSandbox, though a .scad file can name a file on the host through include & import.
                                                  bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own beyond the sandbox & the resource ceiling.
    1g Could another dependency do this better    No. Nothing else renders .scad.
    1h Origin & supply chain risk                 The OpenSCAD project, installed from each distribution's archive.
    1i Dependency traps for existing installs     A snapshot may change the language. The pipeline is approved on 2021.01 alone.
    2a System package versus a source build       The system package, because no newer stable release exists.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       2021.01, the manifest's floor & the only stable release in five years.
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
| 1 | 12/10/2026 | 01/01/2028 | `d1b2e8095f83d44d` | CURRENT |
