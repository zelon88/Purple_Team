# DR-Bubblewrap

**ID:** DR-Bubblewrap
**Dependency:** Bubblewrap
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Builds every sandbox the Engine runs a tool in, but Blender's.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch A, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRCloud3 | Application | CARRIED | – | – |
| HRCloud3 | Archive, Archiver, Audio, ClamAV, Data, Document, Drawing, Ebook, Email, Extractor, Graph, Identify, Image, LaTeX, Markup, Metadata, Model, OCR, PDF, SVG, Scad, ScanCore, Stream, Subtitle, Trace, Video | NOT RUN | – | – |
| HRProtect | Application, ClamAV, ScanCore | CARRIED | – | Its Engine binds `/proc/sys` read only where root builds the sandbox, & is canon's otherwise: [NCR-0035](../../RECORDS/NCR/NCR-0035.md) |

```text
  Facts this approval was given for
    Manifest                                      Resources/Engine/depends.php
    Binary                                        bwrap
    Programs                                      -
    Install type                                  apt
    Package                                       bubblewrap
    Minimum version                               0.4
    License                                       LGPL-2.0
    Source                                        https://github.com/containers/bubblewrap
    Maximum version                               -
    Build                                         -
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the Engine builds its sandboxes at v5.1.1. The folder an upload is in is bound last, & nothing
                                                  is mounted beneath /in, /out or /work. That order keeps CVE-2026-87766 out of reach while the distributions'
                                                  packages carry it, so a change to it, or a profile that mounts beneath those folders, needs a fresh audit
                                                  first. Holds at 0.8 or later, where every sandbox carries --disable-userns. On 0.4 to 0.7, which the
                                                  manifest's floor still admits & Ubuntu 22.04 carries, a sandbox cannot stop a tool making user namespaces.
                                                  Never installed or run setuid. A fresh audit is due when a distribution ships the fix for CVE-2026-87766,
                                                  when the manifest's floor moves, or when the Engine changes the flags every sandbox carries.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A small C program that builds a sandbox from unprivileged namespaces, then runs the tool in it & holds
                                                  no privilege of its own, because nothing here installs it setuid. It is the one boundary between a parser &
                                                  the host, so every other approval in these records leans on this one.
    1b Recent CVEs, issues or exploits            One is open on every platform the products install from. CVE-2026-87766, GHSA-pxhw-h44j-8pfx: during setup,
                                                  a file or folder bubblewrap creates beneath content it has already mounted can follow a symlink in that
                                                  content onto the host. It is fixed in 0.12.0. On 12/09/2026 Debian 12 lists it ignored for 0.8.0-2+deb12u1,
                                                  & Ubuntu withdrew its fix from 22.04, 24.04 & 26.04 in USN-8779-2 after the fix broke Flatpak. The Engine is
                                                  not exposed as it builds sandboxes at v5.1.1: every mount point is made before the folder an upload is in is
                                                  bound, which is always last, & nothing is mounted beneath that folder. CVE-2026-41163 & CVE-2020-5291 affect
                                                  a setuid bubblewrap alone, which nothing here installs.
    1c Development activity & breakage risk       Active. 0.11.1 was released in March 2026, 0.11.2 in April, 0.12.0 in August, 0.13.0 in September & 0.13.1
                                                  in October. 0.11.2 deprecated setuid mode. Every flag the Engine passes has been there since 0.8. The risk
                                                  is the distributions' own: Ubuntu's fix for CVE-2026-87766 broke Flatpak & was withdrawn, & a fix shipped
                                                  again may resolve links differently. verifySandboxLauncher() proves a sandbox can be built before any tool
                                                  runs in one, so a launcher that can no longer build one is reported by -v, & the settings decide whether a
                                                  tool runs without it.
    1d What it needs to function                  Unprivileged user namespaces, which a kernel may restrict. Ubuntu 23.10 & later grant one only to a program
                                                  under an AppArmor profile that allows it, so on such a host every sandbox runs the Engine's own copy of
                                                  bwrap, under the profile attached to that copy. A container needs the options the Dockerfile names. It needs
                                                  no network, no service & no state of its own.
    1e Can it be sandboxed or isolated            It is the sandbox. limitCommand() holds it & everything beneath it to the resource ceiling of the tool it
                                                  runs. Where no sandbox can be built, a tool whose profile sets RequireSandbox is refused, & any other is
                                                  refused or run unprotected as --Require Sandbox-- decides, or --Require Sandbox On Docker-- in a container,
                                                  which runs it unprotected by default.
    1f Security options & hardened configuration  Every sandbox carries --unshare-all, --die-with-parent & --new-session, the system's folders read only, an
                                                  empty /tmp & /run, & the Engine's own passwd, group & machine-id where it can make them. --unshare-user &
                                                  --disable-userns are added where the launcher builds them, which is 0.8 & later. The network is shared only
                                                  with a call that asks for it, & then with no resolver. No seccomp filter is passed, though this record said
                                                  one was until this audit.
    1g Could another dependency do this better    No. It is the sandbox Flatpak relies on, & it needs no service & no privilege. A seccomp filter passed to it
                                                  would narrow what a tool may ask of the kernel, & is worth a work order of its own.
    1h Origin & supply chain risk                 The containers project on GitHub, maintained by Simon McVittie & others, & installed from each
                                                  distribution's signed archive. The Engine's copy is the system's binary, compared by hash whenever -fp or -v
                                                  checks it, & reported BEHIND once the system's binary changes.
    1i Dependency traps for existing installs     On Ubuntu 23.10 & later a sandbox needs the Engine's copy & its AppArmor profile, which --setup
                                                  --install-depends installs, & -fp reports a copy that is MISSING, UNSAFE, NOT RUNNABLE, ORPHANED or BEHIND.
                                                  A fix to the system's bubblewrap reaches no sandbox until --setup --update-depends refreshes the copy. A
                                                  container builds no sandbox unless it was started with the options the Dockerfile names. Below 0.8 a sandbox
                                                  cannot stop a tool making user namespaces.
    2a System package versus a source build       The system package, because each distribution's archive carries its fixes & the AppArmor profile attaches to
                                                  a copy of it. A source build of 0.13.1 would close CVE-2026-87766 on every platform at the cost of owning
                                                  every update after it, & is not needed while the Engine's mount order keeps that flaw out of reach.
    2b Build flags, libraries & features          The distributions' builds. Ubuntu 24.04 installs it without the setuid bit, & nothing here adds one.
    2c Minimum version & version edge cases       The manifest says 0.4. --disable-userns needs 0.8, & CVE-2026-87766 is fixed in 0.12.0. Raising the floor to
                                                  0.8 is proposed to the Owner, & would leave Ubuntu 22.04's 0.6.1 short of it.
    2d Licensing implications of the build        LGPL-2.0 or later. It is run as a program & never linked, & the products do not redistribute it.
    3a Distribution method                        The distribution's package, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends installs it, & on a host that restricts user namespaces copies
                                                  it to /usr/local/libexec/<application>/bwrap & loads the AppArmor profile attached to that copy. --setup
                                                  --update-depends refreshes the copy.
    3d Inspection of any bundled binary or code   Nothing is bundled. The copy is compared by hash with the system's binary whenever -fp or -v checks it.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## Approval 3

**Use:** Builds every sandbox the Engine runs a tool in, but Blender's, from HRConvert2 v4.4.9 & HRProprietary v5.1.7.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Application, Archive, Archiver, Audio, ClamAV, Data, Document, Drawing, Ebook, Email, Extractor, Graph, Identify, Image, LaTeX, Markup, Metadata, Model, OCR, PDF, SVG, Scad, ScanCore, Stream, Subtitle, Trace, Video | AUDITED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`, assembled as its Example. The same 26 sandboxes on the same four versions, & 28 conversions & operations by its own dispatcher on 0.9.0. The code that builds a sandbox is HRConvert2's, but for binding `/proc/sys` read only where root builds it, which was run as root. |
| HRConvert2 | Application, Archive, Archiver, Audio, ClamAV, Data, Document, Drawing, Ebook, Email, Extractor, Graph, Identify, Image, LaTeX, Markup, Metadata, Model, OCR, PDF, SVG, Scad, ScanCore, Stream, Subtitle, Trace, Video | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. Each of the 26 profiles' sandboxes was built & looked at from inside on Ubuntu 22.04's 0.6.1, Ubuntu 24.04's 0.9.0 & upstream's 0.12.0 & 0.13.1, by the web server's account & by root. 41 conversions & operations, through every tool but RAR & Calibre, worked on the first three, & so did Ubuntu's own Calibre in the calibre profile. Debian's archive could not be reached, so 0.12.0 was built from its tag. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Engine/depends.php
    Binary                                        bwrap
    Programs                                      -
    Install type                                  apt
    Package                                       bubblewrap
    Minimum version                               0.4
    License                                       LGPL-2.0
    Source                                        https://github.com/containers/bubblewrap
    Maximum version                               -
    Build                                         -
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the Engine builds its sandboxes in canon v5.1.7 & HRConvert2 v4.4.9. The folder an upload is in
                                                  is bound last, & nothing is mounted beneath /in, /out or /work. That order keeps CVE-2026-87766 out of reach
                                                  where a distribution's package still carries it, as Ubuntu's do, so a change to it, or a profile that mounts
                                                  beneath those folders, needs a fresh audit first. The sandbox's own root & /dev are read only. Holds at 0.8
                                                  or later, where every sandbox carries --disable-userns. On 0.4 to 0.7, which the manifest's floor still
                                                  admits & Ubuntu 22.04 carries, a sandbox cannot stop a tool making user namespaces. Never installed or run
                                                  setuid. A fresh audit is due when Ubuntu ships its fix for CVE-2026-87766, when the manifest's floor moves,
                                                  or when the Engine changes the flags every sandbox carries.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A small C program that builds a sandbox from unprivileged namespaces, then runs the tool in it & holds
                                                  no privilege of its own, because nothing here installs it setuid. It is the one boundary between a parser &
                                                  the host, so every other approval in these records leans on this one.
    1b Recent CVEs, issues or exploits            CVE-2026-87766, GHSA-pxhw-h44j-8pfx: during setup, a file or folder bubblewrap creates beneath content it
                                                  has already mounted can follow a symlink in that content onto the host. It is fixed in 0.12.0, which Debian
                                                  12 took whole on 12/21/2026, as 0.12.0-1~deb12u1. Ubuntu still lists 22.04, 24.04 & 26.04 vulnerable, after
                                                  USN-8779-2 withdrew its fix. The Engine is not exposed on either: every mount point is made before the
                                                  folder an upload is in is bound, which is always last, & nothing is mounted beneath that folder.
                                                  CVE-2026-41163 & CVE-2020-5291 affect a setuid bubblewrap alone, which nothing here installs.
    1c Development activity & breakage risk       Active, with 0.13.1 of October 2026 the newest. 0.12.0 reworked how a sandbox is set up & dropped setuid
                                                  mode, & Debian 12 went to it from 0.8.0 in one update, so a server or an image that takes its updates has it
                                                  already. The Engine's flags built the same sandbox on 0.9.0, 0.12.0 & 0.13.1. verifySandboxLauncher() proves
                                                  a sandbox can be built before any tool runs in one, so a launcher that can no longer build one is reported
                                                  by -v, & the settings decide whether a tool runs without it.
    1d What it needs to function                  Unprivileged user namespaces, which a kernel may restrict. Ubuntu 23.10 & later grant one only to a program
                                                  under an AppArmor profile that allows it, so on such a host every sandbox runs the Engine's own copy of
                                                  bwrap, under the profile attached to that copy. A container needs the options the Dockerfile names. Below
                                                  0.7.0 it also needs util-linux's mount & unshare, which Prlimit's approval covers. No network, no service &
                                                  no state of its own. It runs the tool it is handed & nothing else.
    1e Can it be sandboxed or isolated            It is the sandbox. limitCommand() holds it & everything beneath it to the resource ceiling of the tool it
                                                  runs. Where no sandbox can be built, a tool whose profile sets RequireSandbox is refused, & any other is
                                                  refused or run unprotected as --Require Sandbox-- decides, or --Require Sandbox On Docker-- in a container,
                                                  which runs it unprotected by default.
    1f Security options & hardened configuration  Every sandbox carries --unshare-all, --die-with-parent & --new-session, the system's folders read only, &
                                                  the Engine's own passwd, group & machine-id where it can make them. Its own root & /dev are read only, so a
                                                  tool writes in /tmp, /run, /dev/shm & the folder it was handed, & nowhere else. --unshare-user &
                                                  --disable-userns are added where the launcher builds them, which is 0.8 & later. The network is shared only
                                                  with a call that asks for it, & then with no resolver. Seen from inside each of the 26 profiles' sandboxes:
                                                  no capability, no network, no way to make a user namespace from 0.9.0, & of the host's folders the system's
                                                  alone, read only. No seccomp filter is passed.
    1g Could another dependency do this better    No. It is the sandbox Flatpak relies on, & it needs no service & no privilege. A seccomp filter passed to it
                                                  would narrow what a tool may ask of the kernel, & is worth a work order of its own.
    1h Origin & supply chain risk                 The containers project on GitHub, maintained by Simon McVittie & others, & installed from each
                                                  distribution's signed archive. The Engine's copy is the system's binary, compared by hash whenever -fp or -v
                                                  checks it, & reported BEHIND once the system's binary changes.
    1i Dependency traps for existing installs     On Ubuntu 23.10 & later a sandbox needs the Engine's copy & its AppArmor profile, which --setup
                                                  --install-depends installs, & -fp reports a copy that is MISSING, UNSAFE, NOT RUNNABLE, ORPHANED or BEHIND.
                                                  A fix to the system's bubblewrap reaches no sandbox until --setup --update-depends refreshes the copy. A
                                                  container builds no sandbox unless it was started with the options the Dockerfile names. Below 0.8 a sandbox
                                                  cannot stop a tool making user namespaces.
    2a System package versus a source build       The system package, because each distribution's archive carries its fixes & the AppArmor profile attaches to
                                                  a copy of it: 0.9.0-1ubuntu0.3 on Ubuntu 24.04 & 0.12.0-1~deb12u1 on Debian 12. A source build is not needed
                                                  while the Engine's mount order keeps CVE-2026-87766 out of reach.
    2b Build flags, libraries & features          The distributions' builds. Ubuntu 24.04 installs it without the setuid bit, & nothing here adds one.
    2c Minimum version & version edge cases       The manifest says 0.4. Below 0.7.0 the Engine builds its sandbox inside util-linux's mount & unshare, which
                                                  was run on Ubuntu 22.04 with its own 0.6.1. --disable-userns needs 0.8, & CVE-2026-87766 is fixed in 0.12.0.
                                                  Raising the floor to 0.8 is proposed to the Owner, & would leave Ubuntu 22.04's 0.6.1 short of it.
    2d Licensing implications of the build        LGPL-2.0 or later, & from 0.12.0, which Debian 12 has, LGPL-2.1 or later. It is run as a program & never
                                                  linked, & the products do not redistribute it.
    3a Distribution method                        The distribution's package, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends installs it, & on a host that restricts user namespaces copies
                                                  it to /usr/local/libexec/<application>/bwrap & loads the AppArmor profile attached to that copy. --setup
                                                  --update-depends refreshes the copy.
    3d Inspection of any bundled binary or code   Nothing is bundled. The copy is compared by hash with the system's binary whenever -fp or -v checks it.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## Approval 4

**Use:** Builds the sandbox Blender runs in, from HRConvert2 v4.4.9 & HRProprietary v5.1.7.
**Approved:** 12/22/2026, by the Owner: [#109](https://github.com/zelon88/Purple_Team/pull/109), for HRConvert2 v4.4.9 & HRProprietary v5.1.7
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 10, tree `fae6ea2a3cf0`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ModelBlender, Preview | JUDGED | – | 12/22/2026, on v5.1.7's candidate 11, tree `68607fdebe7e`. The blender profile & the code that builds the sandbox for the web server's account are HRConvert2's, & both pipelines are those of its candidate 9. Canon's own ran for ModelBlender, on 0.9.0. |
| HRConvert2 | ModelBlender, Preview | AUDITED | – | 12/22/2026, on v4.4.9's candidate 10, tree `fae6ea2a3cf0`. A model converted & a picture drawn by Blender 4.0.2, on bubblewrap 0.6.1, 0.9.0 & 0.12.0. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Engine/depends.php
    Binary                                        bwrap
    Programs                                      -
    Install type                                  apt
    Package                                       bubblewrap
    Minimum version                               0.4
    License                                       LGPL-2.0
    Source                                        https://github.com/containers/bubblewrap
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               blender 00d67fdf6a4acafa
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the Engine builds its sandboxes in canon v5.1.7 & HRConvert2 v4.4.9, for Blender under the
                                                  blender profile. The folder an upload is in is bound last, & nothing is mounted beneath /in, /out or /work,
                                                  & the blender profile adds no path, no tmpfs & no mapping to root, & sets two variables alone, PYTHONPATH
                                                  empty & PYTHONNOUSERSITE 1. That order keeps CVE-2026-87766 out of reach where a distribution's package
                                                  still carries it, as Ubuntu's do, so a change to it, or a profile that mounts beneath those folders, needs a
                                                  fresh audit first. Holds at 0.8 or later, where every sandbox carries --disable-userns. Never installed or
                                                  run setuid. A fresh audit is due when Ubuntu ships its fix for CVE-2026-87766, when the manifest's floor
                                                  moves, or when the Engine changes the flags every sandbox carries.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A small C program that builds a sandbox from unprivileged namespaces, then runs the tool in it & holds
                                                  no privilege of its own, because nothing here installs it setuid. For these two pipelines it is the boundary
                                                  between Blender's readers & the host, & a reader that follows a path a model names reaches only what it
                                                  shows: the system's folders, the Engine's own passwd, group & machine-id, the sandbox's own /proc, & the
                                                  conversion's own two folders.
    1b Recent CVEs, issues or exploits            CVE-2026-87766, GHSA-pxhw-h44j-8pfx: during setup, a file or folder bubblewrap creates beneath content it
                                                  has already mounted can follow a symlink in that content onto the host. It is fixed in 0.12.0, which Debian
                                                  12 took whole on 12/21/2026, as 0.12.0-1~deb12u1. Ubuntu still lists 22.04, 24.04 & 26.04 vulnerable, after
                                                  USN-8779-2 withdrew its fix. The Engine is not exposed on either: every mount point is made before the
                                                  folder an upload is in is bound, which is always last, & nothing is mounted beneath that folder.
                                                  CVE-2026-41163 & CVE-2020-5291 affect a setuid bubblewrap alone, which nothing here installs.
    1c Development activity & breakage risk       Active, with 0.13.1 of October 2026 the newest. 0.12.0 reworked how a sandbox is set up & dropped setuid
                                                  mode, & Debian 12 went to it from 0.8.0 in one update, so a server or an image that takes its updates has it
                                                  already. The Engine's flags built the same sandbox on 0.9.0, 0.12.0 & 0.13.1. verifySandboxLauncher() proves
                                                  a sandbox can be built before any tool runs in one, so a launcher that can no longer build one is reported
                                                  by -v, & the settings decide whether a tool runs without it.
    1d What it needs to function                  Unprivileged user namespaces, which a kernel may restrict. Ubuntu 23.10 & later grant one only to a program
                                                  under an AppArmor profile that allows it, so on such a host every sandbox runs the Engine's own copy of
                                                  bwrap, under the profile attached to that copy. A container needs the options the Dockerfile names. Below
                                                  0.7.0 it also needs util-linux's mount & unshare, which Prlimit's approval covers. No network, no service &
                                                  no state of its own. It runs the tool it is handed & nothing else.
    1e Can it be sandboxed or isolated            It is the sandbox. limitCommand() holds it & Blender beneath it to their limits. The blender profile sets
                                                  RequireSandbox, so Blender is refused where no sandbox can be built, whatever --Require Sandbox or --Require
                                                  Sandbox On Docker says.
    1f Security options & hardened configuration  Every sandbox carries --unshare-all, --die-with-parent & --new-session, the system's folders read only, &
                                                  the Engine's own passwd, group & machine-id where it can make them, with --unshare-user & --disable-userns
                                                  from 0.8. Its own root & /dev are read only, so Blender writes in /tmp, /run, /dev/shm & the folder it was
                                                  handed, & nowhere else. It passes the caller's environment on, but for what a profile sets, & the blender
                                                  profile sets an empty PYTHONPATH & PYTHONNOUSERSITE 1 for Blender's Python, which reads both. No seccomp
                                                  filter is passed, so a flaw in any reader Blender runs meets the whole of the kernel's interface.
    1g Could another dependency do this better    No. The seccomp filter 12/10's audit asked a work order for matters more for Blender than for most tools
                                                  here.
    1h Origin & supply chain risk                 The containers project on GitHub, maintained by Simon McVittie & others, & installed from each
                                                  distribution's signed archive. The Engine's copy is the system's binary, compared by hash whenever -fp or -v
                                                  checks it, & reported BEHIND once the system's binary changes.
    1i Dependency traps for existing installs     On Ubuntu 23.10 & later a sandbox needs the Engine's copy & its AppArmor profile, which --setup
                                                  --install-depends installs, & -fp reports a copy that is MISSING, UNSAFE, NOT RUNNABLE, ORPHANED or BEHIND.
                                                  A fix to the system's bubblewrap reaches no sandbox until --setup --update-depends refreshes the copy. A
                                                  container builds no sandbox unless it was started with the options the Dockerfile names. Below 0.8 a sandbox
                                                  cannot stop a tool making user namespaces.
    2a System package versus a source build       The system package, because each distribution's archive carries its fixes & the AppArmor profile attaches to
                                                  a copy of it: 0.9.0-1ubuntu0.3 on Ubuntu 24.04 & 0.12.0-1~deb12u1 on Debian 12. A source build is not needed
                                                  while the Engine's mount order keeps CVE-2026-87766 out of reach.
    2b Build flags, libraries & features          The distributions' builds. Ubuntu 24.04 installs it without the setuid bit, & nothing here adds one.
    2c Minimum version & version edge cases       The manifest says 0.4. Below 0.7.0 the Engine builds its sandbox inside util-linux's mount & unshare, which
                                                  was run on Ubuntu 22.04 with its own 0.6.1. --disable-userns needs 0.8, & CVE-2026-87766 is fixed in 0.12.0.
                                                  Raising the floor to 0.8 is proposed to the Owner, & would leave Ubuntu 22.04's 0.6.1 short of it.
    2d Licensing implications of the build        LGPL-2.0 or later, & from 0.12.0, which Debian 12 has, LGPL-2.1 or later. It is run as a program & never
                                                  linked, & the products do not redistribute it.
    3a Distribution method                        The distribution's package, from the manifest's entry.
    3b Download source used                       Each distribution's own archive.
    3c How an installer obtains this version      The application's --setup --install-depends installs it, & on a host that restricts user namespaces copies
                                                  it to /usr/local/libexec/<application>/bwrap & loads the AppArmor profile attached to that copy. --setup
                                                  --update-depends refreshes the copy.
    3d Inspection of any bundled binary or code   Nothing is bundled. The copy is compared by hash with the system's binary whenever -fp or -v checks it.
    3e Sanity check of the build system           The distribution's.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `30789e29fc943edb` | CURRENT |
| 2 | 12/19/2026 | 01/01/2028 | `19e4f6cb6c0437b8` | RETIRED 12/22/2026, replaced by approval 4 |
| 3 | 12/22/2026 | 01/01/2028 | `7c96c5833dee4123` | CURRENT |
| 4 | 12/22/2026 | 01/01/2028 | `197f7d0f0739548a` | CURRENT |
