# DR-Calibre

**ID:** DR-Calibre
**Dependency:** Calibre
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts e-books, as HRConvert2's own copy.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch C, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Ebook | JUDGED | Build: 79c96f2c9248959d; Build files: engine-release-fetch.sh 1e5a975853d68c55 | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. HRConvert2's own copy of 9.13.0, by the same address & SHA-256, for the same pipeline under the same profile. The script that fetches it is HRConvert2's under canon's new name, & differs from it in names & a stamp alone. The distribution's package, which [NCR-0036](../../RECORDS/NCR/NCR-0036.md) named, is gone. |
| HRConvert2 | Ebook | AUDITED | Build: 79c96f2c9248959d; Build files: engine-release-fetch.sh 1e5a975853d68c55 | 12/25/2026, judged to hold for v4.5.0, which takes canon's `engine-release-fetch.sh` in place of `hrconvert2-release-fetch.sh`, as its notes say. Canon v5.1.8's & v5.2.1's are the same file, & differ from candidate 2's in the product's name, the Engine's stamp, three examples & one comment the launcher it writes carries. The manifest's entry changes the script's name alone: the same address & SHA-256 of 9.13.0 for each architecture, under the same profile. A copy of candidate 2 with the name changed gives these facts. v4.4.9 ships its own name. |
| HRCloud3 | Ebook | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        ebook-convert
    Programs                                      -
    Install type                                  apt
    Package                                       -
    Minimum version                               9.13
    License                                       GPL-3.0
    Source                                        https://calibre-ebook.com
    Maximum version                               -
    Build                                         f1ac0b56bb005040
    Build files                                   hrconvert2-release-fetch.sh 440652266cadede8
    Sandbox profile                               calibre 3aa4b9b060cfb547
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own copy of calibre 9.13.0, the release calibre publishes, checked against its
                                                  pinned SHA-256 & run as ebook-convert under the calibre sandbox profile, which never runs without a sandbox.
                                                  The distribution's package is not approved, so a tree whose manifest still declares it, as canon's copy does
                                                  until it takes HRConvert2's v4.4.1 work, runs outside this approval. calibre's release carries its own
                                                  Python, Qt & libraries, so their fixes arrive only when the pin moves, & a fresh audit is due when it does.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. It reads every e-book format, several of them archives that name their own paths.
    1b Recent CVEs, issues or exploits            Every 2026 advisory this audit found was fixed by 9.10 or earlier, & so is fixed in 9.13.0, among them
                                                  CVE-2026-25635's path traversal through CHM, CVE-2026-26065's through PDB & CVE-2026-53511's code execution
                                                  through metadata. 9.14 fixed flaws in the Content Server, which is never run here. The newest release is
                                                  9.18, of 11/06/2026.
    1c Development activity & breakage risk       Very active, with a release every few weeks.
    1d What it needs to function                  The file it reads & a folder to write in, & libEGL & libOpenGL from the host for its Qt. No network & no
                                                  display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the calibre profile sets RequireSandbox. bisect.sh has not been run on
                                                  it.
    1f Security options & hardened configuration  None of its own beyond the sandbox.
    1g Could another dependency do this better    No. Nothing else converts as many e-book formats.
    1h Origin & supply chain risk                 calibre's own release, from download.calibre-ebook.com, checked against the SHA-256 the manifest pins before
                                                  it is unpacked.
    1i Dependency traps for existing installs     The distribution's package is never run, & Debian 12's 6.13.0 carries 2026 flaws. The copy needs a route to
                                                  calibre's download host & xz to unpack it.
    2a System package versus a source build       calibre's own release, because the distributions carry versions years behind it.
    2b Build flags, libraries & features          calibre's own release build.
    2c Minimum version & version edge cases       9.13, the manifest's floor & the pin.
    2d Licensing implications of the build        GPL-3.0. It is run as a program & never linked.
    3a Distribution method                        calibre's release, fetched & unpacked on each host, & never bundled.
    3b Download source used                       download.calibre-ebook.com.
    3c How an installer obtains this version      The application's --setup --install-depends runs hrconvert2-release-fetch.sh for ebook-convert.
    3d Inspection of any bundled binary or code   Nothing is bundled. The release is checked against its pinned SHA-256.
    3e Sanity check of the build system           calibre's own.
    3f Build script provided                      No. The release is fetched, not built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `ba966e2183a9bd27` | CURRENT |
