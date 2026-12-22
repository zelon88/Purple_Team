# DR-RAR

**ID:** DR-RAR
**Dependency:** RAR
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Writes RAR archives.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Archive, Archiver, Extractor | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The pipelines, which only write, & the archive profile are HRConvert2's, & nothing of canon's installs it. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | Archive, Archiver, Extractor | AUDITED | – | – |
| HRCloud3 | Archive, Archiver, Extractor | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        rar
    Programs                                      -
    Install type                                  manual
    Package                                       rar
    Minimum version                               5.0
    License                                       Proprietary
    Source                                        https://www.rarlab.com/rar/rarlinux-arm64-7.01.tar.gz
    Maximum version                               -
    Build                                         bf52d296eb908c24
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
    Notes or Conditions                           Approved at 5.0 or later, as RARLAB's release installed by the administrator, to write archives only:
                                                  Archive & the Archiver run rar a on files HRConvert2 holds, & nothing asks it to read an archive it did not
                                                  write. Its profile does not set RequireSandbox, so a host that runs it without a sandbox runs it outside
                                                  this approval, as the last audit directed. A server that keeps it past RARLAB's 40-day trial needs a
                                                  licence. A use that reads, tests or repairs an archive needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        No. It is closed source, so nothing about its code can be reviewed. Here it only ever writes archives from
                                                  files HRConvert2 holds.
    1b Recent CVEs, issues or exploits            CVE-2026-14191, an out of bounds heap write in the RAR5 recovery volume reader, affects every RAR before
                                                  7.23. Debian 12's 7.01 lists it open & postponed. Writing an archive does not read recovery volumes.
    1c Development activity & breakage risk       Active. 7.23 is RARLAB's current release, & 7.30 is in beta.
    1d What it needs to function                  The files it archives & the folder it writes to. No network.
    1e Can it be sandboxed or isolated            Yes. Archive & the Archiver run it under the archive profile, which adds nothing to the Engine's base & does
                                                  not set RequireSandbox, so a container without a sandbox runs it unprotected by default. Extractor names it
                                                  but never runs it. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own beyond the sandbox.
    1g Could another dependency do this better    No. Only RARLAB's own programs write RAR archives.
    1h Origin & supply chain risk                 RARLAB's closed binary, from rarlab.com, or a distribution's repackaging of it.
    1i Dependency traps for existing installs     Nothing installs or updates it, so a host keeps whatever version was put there. The arm entries point an
                                                  administrator at 7.01.
    2a System package versus a source build       A binary, never built, which the administrator installs. Ubuntu 24.04's multiverse rar carries 7.00, Debian
                                                  12's non-free rar carries 7.01, & RARLAB's current release is 7.23.
    2b Build flags, libraries & features          Nothing can be set. It is a closed binary.
    2c Minimum version & version edge cases       5.0, the manifest's floor. Every release before 7.23 carries CVE-2026-14191, which writing an archive does
                                                  not reach.
    2d Licensing implications of the build        Proprietary. RARLAB's licence allows 40 days of trial use, then needs a purchased licence, & forbids
                                                  redistributing it, so it is never bundled.
    3a Distribution method                        RARLAB's tarball for each architecture, or a distribution's non-free package.
    3b Download source used                       rarlab.com, or Debian's non-free & Ubuntu's multiverse archives.
    3c How an installer obtains this version      By hand. --install-depends never installs it, & the manifest's Source says where to get it.
    3d Inspection of any bundled binary or code   Not possible. It is a closed binary.
    3e Sanity check of the build system           None. Nothing is built.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `6d9ec95d87737400` | CURRENT |
