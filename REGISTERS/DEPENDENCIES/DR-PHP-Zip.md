# DR-PHP-Zip

**ID:** DR-PHP-Zip
**Dependency:** PHP Zip
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Reads & rewrites a packaged office document before LibreOffice converts it.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Document, OCR | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The code that opens a document is HRConvert2's & opens no other kind of archive. It runs in the web server's account, in a request or a workflow's worker, with no sandbox, as the audit says. |
| HRConvert2 | Document, OCR | AUDITED | – | – |
| HRCloud3 | Document, OCR | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  php-extension
    Package                                       zip
    Minimum version                               -
    License                                       PHP-3.01
    Source                                        https://www.php.net/manual/en/book.zip.php
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               libreoffice 720b1235365abd53
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the zip extension of the platform's PHP, linking the platform's libzip. It runs inside the PHP
                                                  process that converts, the web server's or a workflow's worker, with no sandbox, on every packaged office
                                                  document Document & OCR convert, & reads each part it rewrites whole into memory, with no size check first.
                                                  It rests on the platform's PHP & libzip being kept current. A use that opens any other kind of archive needs
                                                  a fresh audit.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. libzip is mature, but here it parses untrusted uploads inside the converting PHP process.
    1b Recent CVEs, issues or exploits            Neither platform lists an open CVE against its libzip or its PHP's zip extension. libzip 1.12 fixed a slow
                                                  open on crafted colliding names, GHSA-m3wq-j48p-jxwh, rated low, which the platforms' 1.7.3 lacks.
    1c Development activity & breakage risk       Active. The extension ships with every PHP release, & libzip's upstream released 1.12.1 in October 2026.
                                                  Both platforms carry libzip 1.7.3.
    1d What it needs to function                  The document it rewrites, read into the converting process's memory.
    1e Can it be sandboxed or isolated            No. It runs in the converting PHP process, so no profile applies to it. LibreOffice then converts the
                                                  rewritten document under the libreoffice profile.
    1f Security options & hardened configuration  PHP's memory_limit, which --setup writes as 512M for the web server, bounds what a request reads. The code
                                                  checks no part's size before reading it.
    1g Could another dependency do this better    No other dependency does this better, but the same work run in a sandboxed process would take it out of the
                                                  web server's.
    1h Origin & supply chain risk                 The PHP project's extension & nih.at's libzip, as each distribution builds them. The Docker image builds the
                                                  extension itself against Debian 12's libzip.
    1i Dependency traps for existing installs     The extension links the system's libzip, so libzip's fixes arrive with libzip's own package, not PHP's.
    2a System package versus a source build       The system packages. Ubuntu 24.04 carries php8.3-zip 8.3.6-0ubuntu0.24.04.14 with libzip 1.7.3-1.1ubuntu2, &
                                                  Debian 12 carries php8.2-zip 8.2.36-1~deb12u1 with libzip 1.7.3-1. The Docker image, on PHP 8.5's official
                                                  image, builds it against Debian 12's libzip.
    2b Build flags, libraries & features          The distributions', & the official PHP image's in the Docker image.
    2c Minimum version & version edge cases       None in the manifest. It is the platform's PHP's own.
    2d Licensing implications of the build        PHP-3.01 for the extension & BSD-3-Clause for libzip. HRConvert2 is a program PHP runs, & neither licence
                                                  restricts that.
    3a Distribution method                        The distribution's package for its PHP, with libzip as its dependency.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends, as a PHP extension.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built, except in the Docker image, where PHP's own docker-php-ext-install builds it.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `46b89b4cf457862e` | CURRENT |
