# DR-Syslinux-Utils

**ID:** DR-Syslinux-Utils
**Dependency:** Syslinux Utils
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Makes an ISO image start from a USB stick, until xorriso replaces it under [WO-0004](../../WORK_ORDERS/WO-0004_REPLACE_GENISOIMAGE_SYSLINUX.md).
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Archive | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The pipeline, which runs isohybrid alone & on an image just written, & the archive profile are HRConvert2's. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | Archive | AUDITED | – | – |
| HRCloud3 | Archive | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        isohybrid
    Programs                                      -
    Install type                                  apt
    Package                                       syslinux-utils
    Minimum version                               0.12
    License                                       GPL-2.0
    Source                                        https://wiki.syslinux.org
    Maximum version                               -
    Build                                         bfa14fd3cd6b4930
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
    Notes or Conditions                           Final approval. Not renewed after 01/01/2028, as Purple_Team MN-0003 decided, & WO-0004 replaces it with
                                                  xorriso. Approved from the distribution's archive, for isohybrid alone, which Archive runs with --uefi on a
                                                  hybrid image mkisofs has just written from HRConvert2's bundled boot files. Its profile does not set
                                                  RequireSandbox, so a host that runs it without a sandbox runs it outside this approval, as the last audit
                                                  directed.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, for this use. isohybrid reads the boot catalog & boot image of an image HRConvert2 built, & writes a
                                                  master boot record & partition tables into it.
    1b Recent CVEs, issues or exploits            Neither platform lists an open CVE that affects it. Ubuntu marks CVE-2016-20013 ignored & CVE-2021-43519 not
                                                  affected for its syslinux.
    1c Development activity & breakage risk       Dormant. Its last stable release, 6.03, came in 2014, & the distributions carry a 2019 snapshot of 6.04.
    1d What it needs to function                  The image it rewrites, & nothing else. No network.
    1e Can it be sandboxed or isolated            Yes. Archive runs it under the archive profile, which does not set RequireSandbox, so a container without a
                                                  sandbox runs it unprotected by default. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own. The pipeline runs it only on the hybrid format, iso_gpt-boot, whose boot files are always
                                                  HRConvert2's bundled ones.
    1g Could another dependency do this better    Yes. xorriso writes a hybrid image itself, which retires this. WO-0004.
    1h Origin & supply chain risk                 The Syslinux project's isohybrid, as each distribution builds it.
    1i Dependency traps for existing installs     It is packaged for x86 alone, so an arm host cannot write a hybrid image, & says so.
    2a System package versus a source build       The system package. Ubuntu 24.04 carries syslinux-utils 3:6.04~git20190206.bf6db5b4+dfsg1-3ubuntu3, & Debian
                                                  12 carries 3:6.04~git20190206.bf6db5b4+dfsg1-3.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       0.12, the manifest's floor.
    2d Licensing implications of the build        GPL-2.0, as the manifest writes it, which the licence gate's list does not hold, so with --Engine Enforce
                                                  GPL Compliant Deps-- on, which ships FALSE, it is refused. It is run as a program & never linked.
    3a Distribution method                        The distribution's package, syslinux-utils.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `e208a9fb32723262` | CURRENT |
