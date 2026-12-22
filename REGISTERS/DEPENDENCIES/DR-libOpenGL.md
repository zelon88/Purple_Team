# DR-libOpenGL

**ID:** DR-libOpenGL
**Dependency:** libOpenGL
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Is loaded by Calibre.
**Approved:** 12/11/2026, by the Owner: E3 of HRConvert2 v4.4.6, [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Ebook | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. Canon's copy of Calibre is HRConvert2's now, & loads it under the same profile. Nothing else of canon's asks for it. |
| HRConvert2 | Ebook | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  apt
    Package                                       libopengl0
    Minimum version                               -
    License                                       MIT
    Source                                        https://gitlab.freedesktop.org/glvnd/libglvnd
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               calibre 3aa4b9b060cfb547
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/11/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as libglvnd's libopengl0, the host distribution's package, 1.7.0-1build1 on Ubuntu 24.04 & 1.6.0-1 on
                                                  Debian 12, the Docker image's, for the Qt in HRConvert2's own copy of Calibre, which runs under the calibre
                                                  sandbox profile & never without a sandbox. A fresh audit is due if HRConvert2 declares it for anything else,
                                                  or if a conversion is made to draw with it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. libOpenGL.so.0 is libglvnd's OpenGL dispatch library, which the Qt in Calibre's release links & the
                                                  dynamic linker loads with it. It holds no reader of anything a user uploads, & the sandbox gives Calibre no
                                                  display & no GPU device to draw with.
    1b Recent CVEs, issues or exploits            None that reaches it. CVE-2023-45924 is in libglvnd's GLX code, which is libGLX's & not libOpenGL.so.0's, &
                                                  Debian lists it unimportant & Ubuntu disputed. Nothing here opens a GLX display.
    1c Development activity & breakage risk       libglvnd changes rarely: its newest release is 1.7.0, of 09/12/2023. The package manager keeps each
                                                  distribution's current.
    1d What it needs to function                  libGLdispatch, which its package brings. No display, no GPU & no network.
    1e Can it be sandboxed or isolated            It runs inside Calibre's process, so the calibre profile holds it as it holds Calibre: in the sandbox, with no
                                                  network, no display & no GPU device, as the Engine's own account. Its version command reads the dynamic
                                                  linker's cache with PHP, & loads nothing.
    1f Security options & hardened configuration  None. It is used as its package ships it.
    1g Could another dependency do this better    Not without another build of Qt, which Calibre's release links it by name. Calibre's own Linux install guide
                                                  names libopengl0 with libegl1 for a server.
    1h Origin & supply chain risk                 Low. It comes from the distribution's signed archive, as every apt dependency does, & is updated with the
                                                  host.
    1i Dependency traps for existing installs     From v4.4.6 it is Ebooks' alone, so --uninstall-depends --subsystem=Ebooks removes libopengl0, & the package
                                                  manager removes every package that needs it with it, which on a desktop is most of the desktop, &
                                                  --subsystem="3D Models" no longer removes it. Calibre answers its version without loading Qt, so its version
                                                  check passes without libOpenGL.so.0, & each e-book conversion fails with 30000, naming it.
    2a System package versus a source build       The system package, always. It is libopengl0 on Debian & Ubuntu.
    2b Build flags, libraries & features          As the distribution builds it.
    2c Minimum version & version edge cases       None. The entry asks only that the dynamic linker's cache names libOpenGL.so.0, alone or at the end of a path.
                                                  Ubuntu 24.04 carries 1.7.0-1build1 & Debian 12, the Docker image's, 1.6.0-1.
    2d Licensing implications of the build        MIT, with Khronos headers under Apache-2.0, as libglvnd's copyright file says. Compatible with GPLv3.
    3a Distribution method                        The distribution's package, & never bundled.
    3b Download source used                       The host's package archive.
    3c How an installer obtains this version      sudo php convertCore.php --setup --install-depends --subsystem=Ebooks. The Dependency Core installs libopengl0
                                                  with the package manager before Calibre, & looks for libOpenGL.so.0 in /etc/ld.so.cache.
    3d Inspection of any bundled binary or code   Nothing is bundled. Calibre's build bundles its own Qt & leaves libglvnd to the host.
    3e Sanity check of the build system           The version command reads /etc/ld.so.cache with PHP, & exits non zero, naming why, where it holds no
                                                  libOpenGL.so.0. Python 3.14's ctypes opened it until v4.4.1.
    3f Build script provided                      No, & none is needed, because it is the distribution's package.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/11/2026 | 01/01/2028 | `bef0ca047bb14819` | CURRENT |
