# DR-Tesseract

**ID:** DR-Tesseract
**Dependency:** Tesseract
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Reads the text in a picture.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | OCR | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The `tesseract` profile sets RequireSandbox now, which [NCR-0036](../../RECORDS/NCR/NCR-0036.md) said it did not. The pipeline is HRConvert2's, & loads the distribution's models alone. |
| HRConvert2 | OCR | AUDITED | – | – |
| HRCloud3 | OCR | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        tesseract
    Programs                                      -
    Install type                                  apt
    Package                                       tesseract-ocr tesseract-ocr-eng
    Minimum version                               4.0
    License                                       Apache-2.0
    Source                                        https://github.com/tesseract-ocr/tesseract
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               tesseract 27adf5547b6183f3
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 4.0 or later from the distribution's archive, run under the tesseract sandbox profile, which
                                                  never runs without a sandbox, with only the models the distribution installs, read only. Every open flaw
                                                  this audit found is reached through a crafted .traineddata model, which an upload cannot supply here, & a
                                                  pipeline that loads a model from anywhere else needs a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It reads pixels, & the code that reads its models is where the 2026 flaws are.
    1b Recent CVEs, issues or exploits            Upstream's 2026 advisories are flaws in reading a .traineddata model, several of them heap writes, some
                                                  fixed in 5.5.3 & 5.5.4 & some with no release. Debian 12's 5.3.0 lists 14 open, & Ubuntu 24.04's 5.3.4 has
                                                  fixed some & lists others open. The models here are the distribution's, read only.
    1c Development activity & breakage risk       Active. 5.5.4 is current, & both distributions carry 5.3.
    1d What it needs to function                  The image it reads, a folder to write in, & its models in /usr/share/tesseract-ocr & /usr/share/tessdata.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the tesseract profile sets RequireSandbox. bisect.sh has not been run on
                                                  it.
    1f Security options & hardened configuration  None of its own beyond the sandbox, & the models read only.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 The tesseract-ocr project, installed from each distribution's archive with its English model.
    1i Dependency traps for existing installs     A model added to the host from anywhere else is trusted as the distribution's are.
    2a System package versus a source build       The system package. Ubuntu 24.04 carries 5.3.4 & Debian 12 carries 5.3.0.
    2b Build flags, libraries & features          The distributions'.
    2c Minimum version & version edge cases       4.0, the manifest's floor.
    2d Licensing implications of the build        Apache-2.0, compatible with GPLv3.
    3a Distribution method                        The distribution's packages, tesseract-ocr & tesseract-ocr-eng.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `b98f4fbf1e91bc32` | CURRENT |
