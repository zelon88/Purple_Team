# DR-Tar

**ID:** DR-Tar
**Dependency:** Tar
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Writes tar archives, & unpacks the Engine's updates & the sources a build fetches.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Application, Archive, Archiver | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The two pipelines are HRConvert2's & only write with it. Root unpacks the Engine's update & the sources a build fetches, by the code HRConvert2's Engine carries too. |
| HRConvert2 | Application, Archive, Archiver | AUDITED | – | – |
| HRCloud3 | Application | CARRIED | – | – |
| HRCloud3 | Archive, Archiver | NOT RUN | – | – |
| HRProtect | Application | JUDGED | Sandbox profile: archive 69f3603a6a70dc54 | 12/25/2026, on v1.1.0's candidate 9, `164dece`, & v1.0.1, `3cf56df`. HRProtect has no Archive pipeline, & its manifest builds nothing from a fetched release. Root runs tar for the Engine's update alone, by the lines of setupCore.php HRConvert2's Engine carries, outside any sandbox, as the approval names. The archive profile v1.1.0 adds is Identify's, for 7-Zip, & tar never runs under it. v1.0.1 has no such profile. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Engine/depends.php
    Binary                                        tar
    Programs                                      -
    Install type                                  system
    Package                                       tar
    Minimum version                               1.30
    License                                       GPL-3.0
    Source                                        https://www.gnu.org/software/tar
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
    Notes or Conditions                           Approved as the host's own GNU tar, 1.30 or later, which HRConvert2 never installs. The Archive pipeline
                                                  only writes archives with it, under the archive profile. It extracts in two places, both as root: the
                                                  Engine's update, outside any sandbox, unpacking the release it then installs, & the build scripts, unpacking
                                                  the sources they fetch. A pipeline that extracts an upload with tar needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It is mature & closely watched, & HRConvert2 unpacks with it only archives it already trusts.
    1b Recent CVEs, issues or exploits            Three flaws were published in 2026: CVE-2026-5704, a member a listing does not show, CVE-2026-18508, links
                                                  escaping --one-top-level, & CVE-2026-18477, in incremental restores. Ubuntu 24.04's 1.35+dfsg-3ubuntu0.5
                                                  fixes all three, & Debian 12 lists all three open. HRConvert2 never lists an archive with tar or uses either
                                                  option, so none is reached.
    1c Development activity & breakage risk       Maintained by the GNU project. 1.35, from July 2023, is still the latest release, & the distributions carry
                                                  the fixes since.
    1d What it needs to function                  The files it reads & the folder it writes to.
    1e Can it be sandboxed or isolated            In the Archive pipeline, yes, under the archive profile, which does not set RequireSandbox. The Archiver
                                                  names it but writes its tars with 7-Zip. The update runs it as root outside any sandbox, because what it
                                                  unpacks is the code the update installs, so a tarball able to exploit tar could as well install itself.
                                                  bisect.sh has not been run on it.
    1f Security options & hardened configuration  The update passes --no-same-owner & --no-same-permissions, so a tarball cannot hand a file to another
                                                  account, & unpacks into a fresh folder only root can change.
    1g Could another dependency do this better    No. It is the system's own archiver.
    1h Origin & supply chain risk                 The GNU project's tar, as each distribution builds it.
    1i Dependency traps for existing installs     Its Type is system, so HRConvert2 never installs, upgrades or removes it, & a host's tar is as current as
                                                  the host keeps it.
    2a System package versus a source build       The system package, never installed by HRConvert2. Ubuntu 24.04 carries 1.35+dfsg-3ubuntu0.5 & Debian 12
                                                  carries 1.34+dfsg-1.2+deb12u1.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       1.30, the manifest's floor.
    2d Licensing implications of the build        GPL-3.0. It is run as a program & never linked.
    3a Distribution method                        The distribution's package, present on every host.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      It is already installed. Nothing in HRConvert2 installs it.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `ef0d22e38ff3b4e7` | CURRENT |
