# DR-ClamAV

**ID:** DR-ClamAV
**Dependency:** ClamAV
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Scans files, with clamscan.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch A, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ClamAV, Scan | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The two pipelines & the clamav profile are HRConvert2's, & the web server's account scans uploads with clamscan alone, as there. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | ClamAV, Scan | AUDITED | – | – |
| HRCloud3 | ClamAV, Scan | NOT RUN | – | – |
| HRProtect | ClamAV | JUDGED | Package: clamav | 12/25/2026, on v1.1.0's candidate 9, `164dece`, & v1.0.1, `3cf56df`. Each runs the distribution's clamscan under the clamav profile, which is canon's. v1.0.1 has root run it & build its sandbox. v1.1.0 has its scanners' account run it on root's copies & build the sandbox itself, as the web server's account does in HRConvert2: an account with no home, no shell & a group of its own, which holds the web server's group too where the kernel restricts namespaces. On a host v1.1.0 refuses a scan it cannot sandbox. In a container candidate 9 runs it unprotected, outside this approval, because its config.php ships `--Require Sandbox On Docker--` FALSE, & the final ships TRUE, by [MN-0020](../../MEETINGS/MN-0020.md). Ubuntu 24.04's 1.5.5 carries the ten fixes, & Debian 12's 1.4.6 does not. [WO-0013](../../WORK_ORDERS/WO-0013_NO_SCANNER_SANDBOX_AS_ROOT.md). |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        clamscan
    Programs                                      -
    Install type                                  apt
    Package                                       clamav clamav-daemon
    Minimum version                               0.103
    License                                       GPL-2.0
    Source                                        https://www.clamav.net
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               clamav f91a41211c5faada
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved at 1.4 or later. ClamAV has refused 0.103 signatures since 09/30/2025, & its policy allowed 1.0
                                                  signatures only until 11/28/2026, while the manifest's floor of 0.103 still admits both. The 1.4 series is
                                                  patched until 08/15/2027, & after that an installation on it needs 1.5 or a later LTS to stay within this
                                                  approval. Approved for clamscan run under the clamav sandbox profile. A host that runs it unprotected, as a
                                                  container without a sandbox does by default, runs it outside this approval. The ten flaws fixed in 1.4.7 &
                                                  1.5.5 were open in every distribution package on 12/09/2026. The approval holds because the sandbox bounds
                                                  them, & each host takes the fixed package when its distribution ships it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. A scanner has to parse every format it is handed, so it is an attack surface of its own.
                                                  Cisco Talos publishes an advisory for each flaw & patches both supported lines.
    1b Recent CVEs, issues or exploits            Ten are open on every platform the products install from. 1.4.7 & 1.5.5, released 11/18/2026, fix
                                                  CVE-2026-76411, 76414 to 76417, 76421, 76422, 76430, 76515 & 76516, flaws in its readers for CHM, OLE2, XAR
                                                  & PE files among others, one of them an out-of-bounds heap write. On 12/09/2026 Debian 12 lists them
                                                  postponed, & Ubuntu's newest package is 1.5.4. Every advisory before them, CVE-2026-20345's GPT stack write
                                                  among them, is fixed in what Debian 12 & Ubuntu ship. The CVEs this record named until this audit are from
                                                  2023.
    1c Development activity & breakage risk       Active. Patch releases came in March, July, August & November 2026, on both supported lines. ClamAV 1.5
                                                  refuses to start without the certificates in /etc/clamav, which the clamav profile binds. The command line
                                                  the pipeline passes is stable, & the pipeline reads a verdict by exit status & output, & never reads a
                                                  status of 2 as clean.
    1d What it needs to function                  Its signature database in /var/lib/clamav, which freshclam keeps current as a service of the host, outside
                                                  the sandbox. From 1.5, the certificates in /etc/clamav that verify it. About a gigabyte of memory once the
                                                  database is loaded. No network while it scans.
    1e Can it be sandboxed or isolated            Yes. The ClamAV pipeline runs clamscan under the clamav profile, with no network, the upload read only, a
                                                  folder of its own the only writable mount & the Scan type's memory ceiling. The profile adds /var/lib/clamav
                                                  & /etc/clamav read only to the Engine's base. bisect.sh has not been run on it, because bisect.sh is written
                                                  for LibreOffice. A removal test on 12/09/2026, on Ubuntu 24.04.5 with bubblewrap 0.9.0 & ClamAV 1.5.4, found
                                                  both paths necessary. The profile does not set RequireSandbox.
    1f Security options & hardened configuration  Each scan is held to limits sized to the file, --max-filesize, --max-scansize, --max-files & --max-scantime,
                                                  with --alert-exceeds-max, so a file past a limit is reported incomplete & never clean. What it unpacks goes
                                                  to a temporary folder inside the sandbox, emptied whatever happens. clamd is never used.
    1g Could another dependency do this better    Not for breadth of signatures. ScanCore is the default scanner because it ships with the application, &
                                                  ClamAV is offered where its signatures are wanted.
    1h Origin & supply chain risk                 Cisco Talos, github.com/Cisco-Talos/clamav, installed from each distribution's archive. Signatures come from
                                                  database.clamav.net through freshclam, & are verified before they are loaded.
    1i Dependency traps for existing installs     The manifest's floor admits 0.103 & 1.0, which can no longer fetch signatures & would scan against a frozen
                                                  database. HRConvert2's entry installs clamav-daemon too, which starts clamd as a service on Debian & Ubuntu,
                                                  though nothing here uses it. The 1.4 series stops receiving fixes on 08/15/2027.
    2a System package versus a source build       The system package, because each distribution carries its fixes, though behind upstream: neither Debian 12
                                                  nor Ubuntu had shipped 1.4.7 or 1.5.5 on 12/09/2026. Cisco publishes packages & images of its own, & taking
                                                  them would make HonestRepair own every update. That is not proposed.
    2b Build flags, libraries & features          The distributions' builds.
    2c Minimum version & version edge cases       1.4 or later. The manifest's floor is 0.103, & raising it to 1.4 is proposed to the Owner.
    2d Licensing implications of the build        GPL-2.0. It is run as a program & never linked, & the products do not redistribute it.
    3a Distribution method                        The distribution's packages, from the manifest's entry.
    3b Download source used                       Each distribution's own archive, & database.clamav.net for its signatures.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="Virus Scanning" installs the packages, &
                                                  clamav-freshclam, which they bring, fetches the signatures.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `154fedd1a715a0f0` | CURRENT |
