# DR-Ghostscript

**ID:** DR-Ghostscript
**Dependency:** Ghostscript
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Draws a PDF's pages for ImageMagick, for the Image & OCR pipelines.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Image, OCR | AUDITED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`, whose manifest says 9.53 & has to say 10.0, as HRConvert2's does. Its two pipelines were run themselves, & the same PDFs & scans of up to 200 pages gave the same results. |
| HRConvert2 | Image, OCR | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. It drew every PDF ImageMagick's approval 2 names, & scans of up to 1,000 pages. Without it a PDF is refused & the user is told, & every other picture converts. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        gs
    Programs                                      -
    Install type                                  apt
    Package                                       ghostscript
    Minimum version                               10.0
    License                                       AGPL-3.0
    Source                                        https://www.ghostscript.com
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               imagemagick 44c5466766de8b36, tesseract 945a64c8b948ecd1
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 10.0 or later from the distribution's archive, to draw a PDF & nothing else, started by
                                                  ImageMagick inside the sandbox that holds ImageMagick, under the imagemagick & the tesseract profiles, which
                                                  never run without one. Only with the distribution's fix for CVE-2026-125396, which gets past -dSAFER & is
                                                  published with its method: 10.02.1~dfsg1-0ubuntu7.10 on Ubuntu 24.04 & 10.0.0~dfsg-11+deb12u9 on Debian 12
                                                  are the first to have it. A pipeline that hands it PostScript, EPS or XPS needs a fresh audit, & so does one
                                                  that runs it anywhere else.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        With care. PostScript is a programming language, & -dSAFER, Ghostscript's own guard, has been got past many
                                                  times. ImageMagick always gives it, but the sandbox is what is relied on: no network, the host's system
                                                  folders to read, & nothing to write in but the conversion's own folder & what goes with the sandbox. Neither
                                                  pipeline hands it a PostScript program.
    1b Recent CVEs, issues or exploits            Two are open on both platforms on 12/22/2026: CVE-2026-112922, a read past a buffer in mesh shading, which a
                                                  PDF can reach, & CVE-2026-110133, in an old font reader that runs only where FreeType is turned off, which
                                                  nothing here does. Debian has postponed both, & Ubuntu has yet to judge them. Both platforms have fixed
                                                  CVE-2026-125396, CVE-2026-101258, CVE-2026-103226 & CVE-2026-39919. Ghostscript 10.08.1, of 12/09/2026, is a
                                                  security release of about a hundred changes, many in how it reads a PDF & none given a CVE, & both
                                                  platforms' packages are older. So a flaw in reading a PDF is taken to be there, & the sandbox is what holds
                                                  it.
    1c Development activity & breakage risk       Active, with 10.08.1 the newest. What is asked of it here is old & steady: one page of a PDF, drawn as a
                                                  PNG. A release can leave out a drawing device, as 10.08.0 did with some old ones, & ImageMagick asks for one
                                                  by name. 10.08.1 still has it.
    1d What it needs to function                  The PDF, its own fonts & resources beneath /usr, & a folder to write in. No network. It runs no other
                                                  program: over 438 jobs it started none.
    1e Can it be sandboxed or isolated            Yes, & it always is. It has no profile of its own, because ImageMagick starts it inside its own sandbox: the
                                                  imagemagick profile's for Image & the tesseract profile's for OCR. Both set RequireSandbox. bisect.sh has
                                                  not been run on it.
    1f Security options & hardened configuration  -dSAFER, which ImageMagick always gives it, & a page at a time by -dFirstPage & -dLastPage, but where Image
                                                  reads a PDF of more than 128 pages whole. Both pipelines name the decoder a file is read with, & their
                                                  policies refuse to read PostScript, EPS & XPS. Seen with harmless PostScript under 17 pictures' & PDF's
                                                  names, & in 3 files made to pass for a PDF: Ghostscript was started for one of them alone, a whole PDF with
                                                  PostScript behind its header, & drew the PDF's page & nothing else.
    1g Could another dependency do this better    Perhaps. Poppler's pdftoppm draws a PDF's pages without a PostScript interpreter, from a package that is
                                                  installed already. It has open flaws of its own, & this audit did not compare the two.
    1h Origin & supply chain risk                 Artifex Software, which also sells it under another licence. It reaches a host through the distribution's
                                                  signed archive.
    1i Dependency traps for existing installs     A server that ran Images or OCR without it refused every PDF & did not say why, NCR-0047. From v4.4.9 &
                                                  v5.1.7 -v & --check-depends name it where it is missing, & a conversion says so with 8006 or 15017.
    2a System package versus a source build       The system package, because each distribution brings its security fixes: 10.02.1~dfsg1-0ubuntu7.10 on Ubuntu
                                                  24.04 & 10.0.0~dfsg-11+deb12u9 on Debian 12. A source build would bring 10.08.1's fixes, at the cost of
                                                  owning every update after it.
    2b Build flags, libraries & features          The distributions'. ImageMagick runs the program & is built without its library.
    2c Minimum version & version edge cases       10.0. ImageMagick draws a page through the png16malpha device, which Ghostscript's ordinary build has had
                                                  since 10.0.0. With Ubuntu 22.04's own 9.55.0 every PDF was refused while -v said OK, unless 9.55.0 was there
                                                  before ImageMagick was built, because that build asks the host's Ghostscript what it can do. 47 pages of 11
                                                  PDFs were drawn alike, to less than one level of 255 on average, by Ubuntu 24.04's 10.02.1 & by 10.0.0 built
                                                  from its source, which is the version Debian 12 packages.
    2d Licensing implications of the build        AGPL-3.0 or later. The products run it as a program, & do not link to it, change it or bundle it. A Docker
                                                  image that holds Debian's package hands it on, as it does Debian's other packages, under that package's own
                                                  licence.
    3a Distribution method                        The distribution's package, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends. Each product's own installer was run on a clean Ubuntu 24.04, &
                                                  brought it.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/22/2026 | 01/01/2028 | `86e4796a7da23300` | CURRENT |
