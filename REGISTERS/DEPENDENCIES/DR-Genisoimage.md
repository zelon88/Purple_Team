# DR-Genisoimage

**ID:** DR-Genisoimage
**Dependency:** Genisoimage
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Writes ISO images, until xorriso replaces it under [WO-0004](../../WORK_ORDERS/WO-0004_REPLACE_GENISOIMAGE_SYSLINUX.md).
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Archive, Archiver | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The two pipelines, which only write images, & the archive profile are HRConvert2's. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | Archive, Archiver | AUDITED | – | – |
| HRCloud3 | Archive, Archiver | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        mkisofs
    Programs                                      -
    Install type                                  apt
    Package                                       genisoimage
    Minimum version                               1.1
    License                                       GPL-2.0
    Source                                        https://wiki.debian.org/genisoimage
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
    Notes or Conditions                           Final approval. Not renewed after 01/01/2028, as Purple_Team MN-0003 decided, & WO-0004 replaces it with
                                                  xorriso. Approved at 1.1 or later from the distribution's archive, to write ISO images only: Archive & the
                                                  Archiver run mkisofs on files HRConvert2 holds, & nothing asks it to read an image. Its profile does not set
                                                  RequireSandbox, so a host that runs it without a sandbox runs it outside this approval, as the last audit
                                                  directed.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Not for long. cdrkit has made no release since 2010, & here it only writes images from files HRConvert2
                                                  holds.
    1b Recent CVEs, issues or exploits            Neither Debian's tracker nor Ubuntu's lists an open CVE against cdrkit on 12/10/2026.
    1c Development activity & breakage risk       Dead upstream. cdrkit's last release, 1.1.11, came in 2010, & the distributions keep it alive with their own
                                                  patches.
    1d What it needs to function                  The files it reads & the image it writes. No network.
    1e Can it be sandboxed or isolated            Yes. Archive & the Archiver run it under the archive profile, which adds nothing to the Engine's base & does
                                                  not set RequireSandbox, so a container without a sandbox runs it unprotected by default. bisect.sh has not
                                                  been run on it.
    1f Security options & hardened configuration  None of its own. Archive gives it the extracted folder once every link that resolves outside it is removed.
                                                  A bootable image takes HRConvert2's bundled boot files, checked by SHA-256, unless the upload brings boot
                                                  files of its own, which mkisofs then embeds unchecked.
    1g Could another dependency do this better    Yes. xorriso is maintained, writes the same images, & makes them hybrid itself, so it retires Syslinux Utils
                                                  too. WO-0004.
    1h Origin & supply chain risk                 cdrkit, a fork of cdrtools, as each distribution builds it.
    1i Dependency traps for existing installs     Nothing upstream will fix a flaw found in it, so a fix rests on the distributions.
    2a System package versus a source build       The system package. Ubuntu 24.04 carries genisoimage 9:1.1.11-3.5, & Debian 12 carries 9:1.1.11-3.4.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       1.1, the manifest's floor. Every platform carries 1.1.11, the last release.
    2d Licensing implications of the build        GPL-2.0, as the manifest writes it, which the licence gate's list does not hold, so with --Engine Enforce
                                                  GPL Compliant Deps-- on, which ships FALSE, it is refused. It is run as a program & never linked.
    3a Distribution method                        The distribution's package, genisoimage.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `343d2c8764ae1553` | CURRENT |
