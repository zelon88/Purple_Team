# DR-ImageMagick

**ID:** DR-ImageMagick
**Dependency:** ImageMagick
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts, traces & identifies images, & splits pages for OCR, as HRConvert2's own build.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Identify, Image, OCR, Trace | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The `imagemagick` profile sets RequireSandbox now, which [NCR-0036](../../RECORDS/NCR/NCR-0036.md) said it did not, & the build, its policy & the four pipelines are HRConvert2's. |
| HRConvert2 | Identify, Image, OCR, Trace | AUDITED | – | – |
| HRCloud3 | Identify, Image, OCR, Trace | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        magick
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               7.1
    License                                       ImageMagick
    Source                                        https://imagemagick.org
    Maximum version                               -
    Build                                         7de17f6e39127b81
    Build files                                   build-imagemagick-v7.sh a7be734b39657f24
    Sandbox profile                               imagemagick 0cb7b00d0362483e
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own build of 7.1.2-36, at the commit Documentation/Build/build-imagemagick-v7.sh
                                                  pins, with ImageMagick's secure policy, run under the imagemagick sandbox profile, which never runs without
                                                  a sandbox. A fresh audit is due when the pin moves.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It reads well over a hundred formats, & its policy is what keeps a coder or a delegate from
                                                  doing more than converting.
    1b Recent CVEs, issues or exploits            Every 2026 advisory this audit found was fixed by 7.1.2-32 or earlier, among them CVE-2026-56379, a command
                                                  injection through SVG fixed in 7.1.2-15, & CVE-2026-109282, fixed in 7.1.2-32. None was found against
                                                  7.1.2-36 on 12/10/2026.
    1c Development activity & breakage risk       Very active, with a release most weeks. The pin moves by changing the tag & its commit together.
    1d What it needs to function                  The file it reads, a folder to write in, & its configuration in /etc/ImageMagick-7.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the imagemagick profile sets RequireSandbox. bisect.sh has not been run
                                                  on it.
    1f Security options & hardened configuration  Built --with-security-policy=secure, ImageMagick's restrictive policy for untrusted files, with a quantum
                                                  depth of 8.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 github.com/ImageMagick/ImageMagick, fetched at its tag & built only where the tag still names the pinned
                                                  commit.
    1i Dependency traps for existing installs     The secure policy refuses some formats a default build reads. A build takes a long time on a small board.
    2a System package versus a source build       A source build, because Debian 12 & Ubuntu 24.04 carry ImageMagick 6.
    2b Build flags, libraries & features          HEIC, AVIF, JPEG XL, JPEG 2000, OpenEXR & camera raw on, the secure policy, a quantum depth of 8 & shared
                                                  libraries.
    2c Minimum version & version edge cases       7.1, the manifest's floor, & 7.1.2-36 as built.
    2d Licensing implications of the build        The ImageMagick License, which is Apache-2.0 in form & compatible with GPLv3.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       github.com/ImageMagick/ImageMagick, by tag & commit.
    3c How an installer obtains this version      The application's --setup --install-depends runs build-imagemagick-v7.sh.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The script refuses a tag that no longer names the pinned commit, & removes nothing until it has.
    3f Build script provided                      Yes. Documentation/Build/build-imagemagick-v7.sh.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `6de981917506d3a7` | CURRENT |
