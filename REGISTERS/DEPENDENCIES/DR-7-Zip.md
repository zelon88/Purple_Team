# DR-7-Zip

**ID:** DR-7-Zip
**Dependency:** 7-Zip
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Reads & writes archives for Archive, Extractor, Identify & the Archiver.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch D, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Archive, Archiver, Extractor, Identify | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. The four pipelines, the archive profile & `build-7zip.sh` are HRConvert2's, which the audit read, & the web server's account runs it on a user's archives, as there. A host requires the sandbox by default & a container does not, & without one it runs outside this approval. |
| HRConvert2 | Archive, Archiver, Extractor, Identify | AUDITED | – | – |
| HRCloud3 | Archive, Archiver, Extractor, Identify | NOT RUN | – | – |
| HRProtect | Identify | JUDGED | Package: p7zip-full; Source: https://www.7-zip.org; Build: -; Build files: -; Sandbox profile: archive 69f3603a6a70dc54 | 12/25/2026, on v1.1.0's candidate 9, `164dece`. Its scanners' account runs a distribution's 7-Zip, 26.02 or later, as this approval allows, & builds none: `7z l -slt -bd` with a password that is never right, to list an archive & never to unpack one, under an archive profile that sets RequireSandbox, for at most a minute & 4 MiB of what it prints. It ran so with 26.06 in place of Ubuntu 24.04's 23.01, which is below the floor & is not run, & named two encrypted archives. On Debian 12 it runs Debian's 26.02. CVE-2026-125742 & CVE-2026-149744, which 26.06 fixed there, are in the LZX decoder, which 7-Zip creates only to unpack a cabinet, & never to list one. Debian 12's was not run. A build of its own, or another floor, changes these facts. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        7z
    Programs                                      -
    Install type                                  apt
    Package                                       p7zip-full p7zip-rar
    Minimum version                               26.02
    License                                       LGPL-2.1
    Source                                        https://github.com/ip7z/7zip
    Maximum version                               -
    Build                                         e3fba46dee8796f9
    Build files                                   build-7zip.sh dc321305543861f9
    Sandbox profile                               archive 8f7004cad5626eb3
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own build of 26.06, made by build-7zip.sh from the source its Fallback pins by
                                                  SHA-256, & as a distribution's build of 7-Zip itself at 26.02 or later. The p7zip-full package, which on
                                                  Debian 12 carries 7-Zip 26.02, has its final approval here: it is not renewed after 01/01/2028, as
                                                  Purple_Team MN-0003 decided, & WO-0005 replaces it. It reads untrusted archives under the archive profile,
                                                  which does not set RequireSandbox, so a host that runs it without a sandbox runs it outside this approval.
                                                  RequireSandbox for the archive profile is proposed.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Not on its own. Its many format handlers, in C & C++, are a steady source of memory-safety flaws, so it is
                                                  approved only inside the sandbox.
    1b Recent CVEs, issues or exploits            26.01 fixed eight memory-safety flaws, among them CVE-2026-48095, a heap overflow in the NTFS handler, &
                                                  26.02 fixed CVE-2026-14266, a heap overflow in the XZ decoder. 26.03 to 26.06 each fixed vulnerabilities
                                                  they do not name, & the one they name, CVE-2026-58052, concerns Windows' Mark of the Web. No advisory
                                                  against 26.06 was found on 12/10/2026.
    1c Development activity & breakage risk       Very active. Igor Pavlov released 26.01 in April 2026 & 26.06 in November, four releases between.
    1d What it needs to function                  The archive it reads & the folder it writes to. No network & no display.
    1e Can it be sandboxed or isolated            Yes. Archive, Extractor, Identify & the Archiver run it under the archive profile, which adds nothing to the
                                                  Engine's base & does not set RequireSandbox, so a container without a sandbox runs it unprotected by
                                                  default. An extraction mounts the folder holding the archive read only & an empty folder writable. bisect.sh
                                                  has not been run on it.
    1f Security options & hardened configuration  None of its own that HRConvert2 relies on. Archive & Extractor list an archive first, refuse one over
                                                  --Maximum Extracted Size-- or --Maximum Extracted Files--, stop an extraction that grows past them, &
                                                  extract with -aou & -p-. Archive then removes every link that resolves outside what was extracted, &
                                                  Extractor keeps regular files alone.
    1g Could another dependency do this better    No. It reads more formats than any other tool here, & the own build keeps it current where the distributions
                                                  lag.
    1h Origin & supply chain risk                 Igor Pavlov's 7-Zip. The own build fetches its tarball from github.com/ip7z/7zip or 7-zip.org, & refuses it
                                                  unless it matches the SHA-256 the manifest pins.
    1i Dependency traps for existing installs     Ubuntu 24.04's package carries 23.01, below the floor, so the own build runs there. Debian 12 carries 26.02
                                                  only in its security archive, so which copy a Debian 12 host runs depends on its package. The own build
                                                  needs a compiler & a route to GitHub or 7-zip.org.
    2a System package versus a source build       HRConvert2's own build wherever the distribution's falls below 26.02, as Ubuntu 24.04's does. Debian 12's
                                                  security archive carries 7-Zip 26.02 under the old name, as p7zip-full 16.02+really26.02+dfsg-0+deb12u1, & a
                                                  host with it installed runs that instead.
    2b Build flags, libraries & features          build-7zip.sh builds 7zz with 7-Zip's own GCC makefile, which adds -fPIC & -z noexecstack & no other
                                                  hardening, so the rest comes from the host's compiler. Ubuntu 24.04's turns on all five flags the last audit
                                                  made mandatory, as measured on 12/10/2026. Debian 12's does not. Adding them to build-7zip.sh is proposed.
    2c Minimum version & version edge cases       26.02, the manifest's floor, set by CVE-2026-14266. The own build is 26.06. Raising the floor to 26.06 is
                                                  proposed, so a distribution's copy carries what 26.03 to 26.06 fixed.
    2d Licensing implications of the build        LGPL-2.1, with some parts BSD-3-Clause & its RAR decoder under the unRAR restriction, which forbids using
                                                  that code to make a RAR compressor. HRConvert2 runs it as a program & never links it.
    3a Distribution method                        Source tarballs, such as 7z2606-src.tar.xz, & each distribution's package.
    3b Download source used                       GitHub's release of ip7z/7zip, or 7-zip.org's copy of the same tarball. An administrator may supply the
                                                  tarball as DEPENDENCY_SOURCE instead, & it is checked the same way.
    3c How an installer obtains this version      The application's --setup --install-depends, which builds its own where the distribution's falls below the
                                                  floor.
    3d Inspection of any bundled binary or code   Nothing is bundled. The source is upstream's, & only its checksum is checked here.
    3e Sanity check of the build system           build-7zip.sh refuses a tarball whose SHA-256 differs, & a program that does not report the version it was
                                                  asked for.
    3f Build script provided                      Yes, Documentation/Build/build-7zip.sh.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `61388f26b0495ef5` | CURRENT |
