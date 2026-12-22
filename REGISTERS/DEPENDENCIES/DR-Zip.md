# DR-Zip

**ID:** DR-Zip
**Dependency:** Zip
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Writes zip archives.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Archive, Archiver, Extractor | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The pipelines, which only write, & the archive profile are HRConvert2's. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | Archive, Archiver, Extractor | AUDITED | – | – |
| HRCloud3 | Archive, Archiver, Extractor | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        zip
    Programs                                      -
    Install type                                  apt
    Package                                       zip unzip
    Minimum version                               3.0
    License                                       Info-ZIP
    Source                                        http://infozip.sourceforge.net
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               archive 8f7004cad5626eb3
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 3.0 or later from the distribution's archive, to write archives only: the Archiver runs zip -j
                                                  to add each selected file to an archive it started in the same request. Nothing runs unzip, which the
                                                  manifest installs beside it. Its profile does not set RequireSandbox, so a host that runs it without a
                                                  sandbox runs it outside this approval, as the last audit directed.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, for writing. Info-ZIP's zip is old C that its upstream no longer maintains, & the distributions patch
                                                  it.
    1b Recent CVEs, issues or exploits            CVE-2026-130335, a command injection through -T, is fixed in both platforms' security archives, & HRConvert2
                                                  never passes -T. Debian 12 lists CVE-2021-4217 open in unzip, which Ubuntu 24.04 fixes, & nothing here runs
                                                  unzip.
    1c Development activity & breakage risk       Dormant upstream. Zip 3.0 dates from 2008 & UnZip 6.0 from 2009, & the distributions carry every fix since.
    1d What it needs to function                  The file it adds & the archive it writes.
    1e Can it be sandboxed or isolated            Yes. The Archiver runs it under the archive profile, which does not set RequireSandbox. Archive & Extractor
                                                  name it but never run it. bisect.sh has not been run on it.
    1f Security options & hardened configuration  -j stores each file without its path. Nothing else.
    1g Could another dependency do this better    Yes. 7-Zip already writes the Archive pipeline's zips, & writing the Archiver's too would leave nothing
                                                  running Zip.
    1h Origin & supply chain risk                 Info-ZIP's zip & unzip, as each distribution builds them.
    1i Dependency traps for existing installs     The Package installs unzip too, which nothing runs.
    2a System package versus a source build       The system packages. Ubuntu 24.04 carries zip 3.0-13ubuntu0.3 & unzip 6.0-28ubuntu4.1, & Debian 12 carries
                                                  zip 3.0-13+deb12u1 & unzip 6.0-28+deb12u1.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       3.0, the manifest's floor.
    2d Licensing implications of the build        Info-ZIP's own licence, BSD-like & compatible with GPLv3. The licence gate's list does not hold the name, so
                                                  with --Engine Enforce GPL Compliant Deps-- on, which ships FALSE, Zip is refused.
    3a Distribution method                        The distribution's packages, zip & unzip.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `62e6026e4149307a` | CURRENT |
