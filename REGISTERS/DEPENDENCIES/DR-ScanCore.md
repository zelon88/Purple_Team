# DR-ScanCore

**ID:** DR-ScanCore
**Dependency:** ScanCore
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Scans files, with the definitions HonestRepair writes.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch A, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Scan, ScanCore | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The bundled copy is HRConvert2's byte for byte, v2.0.0's, & the web server's account runs it on uploads under the same profile. |
| HRConvert2 | Scan, ScanCore | AUDITED | – | – |
| HRCloud3 | Scan, ScanCore | NOT RUN | – | – |
| HRProtect | ScanCore | JUDGED | – | 12/25/2026, on v1.1.0's candidate 9, `164dece`, & v1.0.1, `3cf56df`, which each bundle v2.0.0, HRConvert2's file byte for byte, under the scancore profile, which is canon's. v1.0.1 has root run it & build its sandbox. v1.1.0 has its scanners' account run it on root's copies & build the sandbox itself, as the web server's account does in HRConvert2. On a host v1.1.0 refuses a scan it cannot sandbox, & in a container candidate 9 runs it unprotected, outside this approval, as ClamAV's row says. [WO-0013](../../WORK_ORDERS/WO-0013_NO_SCANNER_SANDBOX_AS_ROOT.md). |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  bundled
    Package                                       -
    Minimum version                               2.0
    License                                       GPL-3.0
    Source                                        Bundled at Resources/Pipelines/ScanCore/ScanCore
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               scancore 96fa0a80f53f93b3
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as v2.0.0, the copy bundled at Resources/Pipelines/ScanCore/ScanCore, byte for byte the v2.0.0 tag
                                                  of zelon88/ScanCore, run under the scancore sandbox profile. It finds what its own inspection & the
                                                  definitions its release ships can find, 906 hashes at v2.0.0, & is no substitute for ClamAV's signatures
                                                  where breadth matters. A fresh audit is due with each new version of ScanCore, & whenever third party code
                                                  enters it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. HonestRepair's own scanner, one PHP file with its configuration & two definitions files. It opens a
                                                  file by its structure & matches it against hashes, strings, hosts & names, changes nothing, & connects to
                                                  nothing while it scans.
    1b Recent CVEs, issues or exploits            None published on 12/09/2026. This record said until this audit that it carried no risk, & that is
                                                  withdrawn: it parses zip, gzip, tar & png content itself, in PHP, so a flaw there would be its own. Its own
                                                  check & test pass in canon's suite, 98 cases in the last run.
    1c Development activity & breakage risk       Active, in this project. v2.0.0 is its current tag, & each product carries it. The pipeline reads a verdict
                                                  from its report, & treats any exit status but 0 as a scan that did not happen.
    1d What it needs to function                  PHP 8.0 or later on the command line. zlib for compressed members, which are reported incomplete without it.
                                                  posix only when it runs as root, which it never does in the sandbox. No network while it scans.
    1e Can it be sandboxed or isolated            Yes. The ScanCore pipeline runs it under the scancore profile, with its own folder read only at /res, no
                                                  network, the upload read only & a scratch report its only writable file. This record said until this audit
                                                  that it could not be sandboxed. The profile adds /etc/php read only, for a reason v2.0.0 no longer has: it
                                                  calls no ctype function, & a removal test on 12/09/2026, on Ubuntu 24.04.5 with PHP 8.3.6, found it scans
                                                  correctly without /etc/php. bisect.sh has not been run on it. The profile does not set RequireSandbox.
    1f Security options & hardened configuration  Memory & chunk size are passed with each scan, sized to the Scan ceiling, & its report is held to a size.
                                                  Links are skipped. A decompression bomb is reported infected.
    1g Could another dependency do this better    For breadth of signatures, ClamAV. ScanCore is the default because it ships with the application & needs
                                                  nothing installed, & both are offered.
    1h Origin & supply chain risk                 Written by Justin Grimes at github.com/zelon88/ScanCore, & bundled byte for byte as its v2.0.0 tag. Its
                                                  definitions are published at zelon88/ScanCore_Definitions, & the 906 it ships are each marked
                                                  src=legacy-hashes. An update ScanCore fetches for itself is trusted on its host's certificate alone, & no
                                                  product runs one.
    1i Dependency traps for existing installs     Its definitions are as current as the release that shipped them, because no product updates them in place.
    2a System package versus a source build       Bundled. Nothing is installed.
    2b Build flags, libraries & features          None. It is interpreted PHP.
    2c Minimum version & version edge cases       2.0, the manifest's floor & the version bundled.
    2d Licensing implications of the build        GPL-3.0, the products' own license.
    3a Distribution method                        Bundled at Resources/Pipelines/ScanCore/ScanCore in each product.
    3b Download source used                       github.com/zelon88/ScanCore, at its v2.0.0 tag.
    3c How an installer obtains this version      It arrives with the application & each update of it. Nothing is installed.
    3d Inspection of any bundled binary or code   Each product's copy, & canon's, matched the v2.0.0 tag byte for byte on 12/09/2026. Its own check & test run
                                                  in canon's suite.
    3e Sanity check of the build system           Nothing is built.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `6766375f30988e40` | CURRENT |
