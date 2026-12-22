# DR-ImageMagick

**ID:** DR-ImageMagick
**Dependency:** ImageMagick
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 2

**Use:** Converts, traces & identifies images, & draws a PDF's pages for OCR, as HRConvert2's own build.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Identify, Image, OCR, Trace | AUDITED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`, assembled as its Example. The build script & the four policies are HRConvert2's, & the four pipelines' code is that of its candidate 9. It was run itself: 313 conversions, traces & identifications gave HRConvert2's pictures pixel for pixel, & 102 conversions of PDFs & 32 readings by OCR gave candidate 9's results. |
| HRConvert2 | Identify, Image, OCR, Trace | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. 313 conversions, traces & identifications of real files, 102 conversions of PDFs with every picture held to its page as Poppler draws it, & scans of 1 to 1,000 pages. Each picture was its own page. A gif or a webp cuts a page larger than the first to the first one's size, which is the pipeline's to correct & not ImageMagick's. 67 jobs on 64 bit arm, from candidate 9, worked as well, with the same pages. |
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
    Build files                                   build-imagemagick-v7.sh c50f3b629e447024
    Sandbox profile                               imagemagick 44c5466766de8b36, tesseract 945a64c8b948ecd1
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own build of 7.1.2-38 alone, at commit 66f4398441a0cdc08324962a98b0c472f7df0cee,
                                                  which Documentation/Build/build-imagemagick-v7.sh pins, with ImageMagick's secure policy. Each pipeline's
                                                  own policy covers that one in its sandbox. The imagemagick profile holds Identify, Image & Trace, the
                                                  tesseract profile holds OCR's pages, & neither ever runs without a sandbox. An installed 7.1.2-36 is not
                                                  covered: 13 published flaws are open in it, & of a PDF read whole it gives the first page & says nothing. A
                                                  fresh audit is due when the pin moves, when a pipeline's policy lets more through, or when a pipeline stops
                                                  holding what it gives to the number of pages a PDF has.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It reads well over 200 formats, & its policy is what keeps a coder or a delegate from doing
                                                  more than converting. Image, OCR & Trace also name the one decoder each file is read with. From 7.1.2-38 a
                                                  rule that names a format covers the other names its module has, so the policies the four pipelines carry
                                                  refuse more than they did, & nothing a pipeline needs.
    1b Recent CVEs, issues or exploits            No advisory published by 12/22/2026 is open in 7.1.2-38. 7.1.2-37 & 7.1.2-38 fixed the 13 published with
                                                  them on 12/6/2026 & 12/13/2026, among them CVE-2026-151153 & CVE-2026-151767, & ImageMagick's issue 9124, by
                                                  which 7.1.2-36 read one page of any PDF. CVE-2026-157208, published on 12/22/2026, is of an older fix taken
                                                  without the part that makes it work. 7.1.2-38 has both parts, & refused each of 300 damaged bzip2 pictures.
                                                  ImageMagick's main branch holds seven more security fixes that no release has. It has not published them, so
                                                  this says no more of them. Its issue 9215 is open in 7.1.2-38, as it was in 7.1.2-36: a lossy JPEG XL that
                                                  carries a colour profile of its own comes out too dark. Main has fixed it.
    1c Development activity & breakage risk       Very active, with a release most weeks, & a release can break what worked. 7.1.2-36 did, was reported two
                                                  days later, & was approved here three weeks after that. So an audit reads what has been reported against a
                                                  release & fixed since, not its advisories alone. The pin moves by changing the tag & its commit together.
    1d What it needs to function                  The file it reads, a folder to write in & its configuration in /usr/local/etc/ImageMagick-7. No network. To
                                                  read a PDF it runs Ghostscript's gs, which the manifest declares & which has an approval of its own. Its
                                                  configuration names some thirty programs more. Every program started by 438 jobs of these four pipelines was
                                                  written down, & it started none of them.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one. The imagemagick & the tesseract profiles both set RequireSandbox, give
                                                  it no network, & put the pipeline's own policy over the installed one. Both were read again as v4.4.9 &
                                                  v5.1.7 have them. bisect.sh has not been run on it.
    1f Security options & hardened configuration  Built --with-security-policy=secure, ImageMagick's restrictive policy for untrusted files, with a quantum
                                                  depth of 8, _FORTIFY_SOURCE=3, the stack protector & full RELRO. The script looks for each in what it
                                                  installed, & found each. OCR's own policy lets a scan have 1,000 pages, where it was 128: one of 1,000 came
                                                  whole & in order, & one of 1,001 was refused before a page was drawn. The policies of Identify, Image &
                                                  Trace have not changed.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 github.com/ImageMagick/ImageMagick, fetched at its tag & built only where the tag still names the pinned
                                                  commit. The tag is not signed, so the commit is what the script holds it to.
    1i Dependency traps for existing installs     A server that has 7.1.2-36 keeps it, because the manifest reads its version as 7.1 & no dependency command
                                                  builds an installed one again. The script, run by hand over a 7.1.2-36, replaced it & its policy. The secure
                                                  policy refuses some formats a default build reads. A build takes a long time on a small board.
    2a System package versus a source build       A source build, because Debian 12 & Ubuntu 24.04 carry ImageMagick 6.
    2b Build flags, libraries & features          HEIC, AVIF, JPEG XL, JPEG 2000, WebP, OpenEXR & camera raw on, the secure policy, a quantum depth of 8 &
                                                  shared libraries, without Ghostscript's library. Each format was read from real files, & each but camera raw
                                                  was written & read back by another project's own tool.
    2c Minimum version & version edge cases       7.1, the manifest's floor, & 7.1.2-38 as built. 7.1.2-36 is the one release that loses a PDF's pages.
    2d Licensing implications of the build        The ImageMagick License, which is Apache-2.0 in form & compatible with GPLv3.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       github.com/ImageMagick/ImageMagick, by tag & commit.
    3c How an installer obtains this version      The application's --setup --install-depends runs build-imagemagick-v7.sh where no ImageMagick 7.1 is
                                                  installed. Where one is, an administrator runs the script by hand.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The script refuses a tag that no longer names the pinned commit, & removes nothing until it has. Given a
                                                  commit one digit wrong, it stopped & left the installed ImageMagick as it was.
    3f Build script provided                      Yes. Documentation/Build/build-imagemagick-v7.sh.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `6de981917506d3a7` | RETIRED 12/22/2026, replaced by approval 2 |
| 2 | 12/22/2026 | 01/01/2028 | `a644e618ef1be7c2` | CURRENT |
