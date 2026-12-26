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

## Approval 5

**Use:** Builds every sandbox the Engine runs a tool in, but Blender's, as canon v5.1.7 & v5.2.1 build them.
**Approved:** 12/25/2026, by the Owner: [#139](https://github.com/zelon88/Purple_Team/pull/139), for HRProprietary v5.1.7 & v5.2.1, HRConvert2 v4.4.9 & HRProtect v1.0.1
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.2.1's final, `93ec4c4`, tree `3d42dcb3f49d`, & v5.1.7, `457427e`, tree `2b193d718aba`, which give the same

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Application, Archive, Archiver, Audio, ClamAV, Data, Document, Drawing, Ebook, Email, Extractor, Graph, Identify, Image, LaTeX, Markup, Metadata, Model, OCR, PDF, SVG, Scad, ScanCore, Stream, Subtitle, Trace, Video | AUDITED | – | 12/25/2026, on v5.1.7, `457427e`, tree `2b193d718aba`, & v5.2.1's final in Town_Archive, `93ec4c4`, tree `3d42dcb3f49d`. Each one's sandbox functions, lifted unchanged, built sandboxes under the Example's profiles, imagemagick, assimp & clamav among them, for the web server's account & for root, with Ubuntu 24.04's 0.9.0-1ubuntu0.3, Ubuntu 22.04's 0.6.1-1ubuntu0.3 & upstream's 0.12.0 & 0.13.1, on a host & in Docker 29: in a container as Docker starts one, in one given the two options the documents name, & in one given `systempaths=unconfined` as well. Given the two options, v5.1.7 built none, & v5.2.1 one that shares the container's /proc, which was looked at from inside beside a process of root's, one of the web server's & another conversion's sandbox. ImageMagick, FFmpeg & LibreOffice converted in v5.2.1's, sharing /proc & with a /proc of its own. The Example's 26 profiles are the same in both. |
| HRConvert2 | Application, Archive, Archiver, Audio, ClamAV, Data, Document, Drawing, Ebook, Email, Extractor, Graph, Identify, Image, LaTeX, Markup, Metadata, Model, OCR, PDF, SVG, Scad, ScanCore, Stream, Subtitle, Trace, Video | AUDITED | – | 12/25/2026, on v4.4.9, `61c7304`, tree `f188aea73749`. Its Engine is stamped v5.1.2ur, & builds every sandbox as canon v5.1.7 does but for one thing: where root builds one it binds no /proc/sys read only, so a tool there could open the host's kernel settings to write. It builds none as root for a file someone sent it, [NCR-0035](../../RECORDS/NCR/NCR-0035.md). Its own functions built the assimp, imagemagick, archive & blender profiles' sandboxes on 0.9.0 & 0.6.1, on a host & in containers, where it builds none given the two options. Its 26 profiles are canon's. |
| HRProtect | Application, ClamAV, Identify, Inspector, ScanCore | AUDITED | – | 12/25/2026, on v1.0.1, `3cf56df`, tree `eaa4b11f500b`, & v1.1.0's candidate 9, `164dece`, tree `be1ab259aa97`. Each Engine & kernel is canon v5.1.7's but for their labels & v1.1.0's Change 19, which offers the Engine's copy of bubblewrap to an account that holds the web server's group, & changes no flag & no choice between the two ways. v1.0.1 has root build every scanner's sandbox, so the scanner is the Engine's own account inside & root outside, with no capability, & /proc/sys is read only: its own functions built both profiles' sandboxes so, on 0.9.0 & 0.6.1. In a container v1.0.1 builds no sandbox, & a scanner then runs unprotected, as root, because its config.php ships `--Require Sandbox On Docker--` FALSE. v1.1.0 has its scanners' account build them, with the flags the web server's account builds canon's with, under its clamav & scancore profiles & three that set RequireSandbox, inspector, archive & generic: its own 1245 checks end to end, & scans of every pipeline, on 0.9.0. Where the kernel restricts unprivileged namespaces, the account builds every sandbox with the Engine's copy & holds the web server's group to run it, which no tool in a sandbox can shed. That was run with the restriction stood in for, because this machine has no AppArmor. [NCR-0035](../../RECORDS/NCR/NCR-0035.md), [WO-0013](../../WORK_ORDERS/WO-0013_NO_SCANNER_SANDBOX_AS_ROOT.md). |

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
    Approved on                                   12/25/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as canon v5.1.7 & v5.2.1 build their sandboxes, & as HRConvert2 v4.4.9 & HRProtect v1.0.1 build
                                                  theirs, which is as v5.1.7 does. The folder an upload is in is bound last, & nothing is mounted beneath /in,
                                                  /out or /work. That order keeps CVE-2026-87766 out of reach where a distribution's package still carries it,
                                                  as Ubuntu's do, so a change to it, or a profile that mounts beneath those folders, needs a fresh audit
                                                  first. The sandbox's own root & /dev are read only. A sandbox has a /proc of its own wherever the kernel
                                                  allows one, & from 0.8 carries --disable-userns there. In v5.2.1, where the kernel refuses one, as in a
                                                  container whose /proc Docker covers in part, a sandbox shares the /proc it stands in, read only, without
                                                  --disable-userns, & -v says so. A tool in that one can read the names, command lines, mounts & connections
                                                  of every process in the container, & so the folder of any conversion running at the same moment, whose name
                                                  is also where that visitor's downloads are staged for a browser to fetch. It can also make a user namespace
                                                  & keep every capability in it. It can read no other process's memory, environment or open files, write
                                                  nothing in /proc & signal no other process. A tool that opens a path a file names, which is why a profile
                                                  sets RequireSandbox, can be pointed at those command lines & mounts without being taken over. That is
                                                  approved for every profile, because v5.1.7 builds no sandbox in such a container, refuses every
                                                  RequireSandbox profile there & runs every other tool unprotected by default. On 0.4 to 0.7, which the
                                                  manifest's floor still admits & Ubuntu 22.04 carries, a sandbox cannot stop a tool making user namespaces
                                                  either way. Where root builds a sandbox, as HRProtect builds every scanner's, the tool's files are root's, &
                                                  /proc/sys is bound read only over its /proc. HRConvert2 v4.4.9 binds no /proc/sys, & builds no sandbox as
                                                  root for a file someone sent it. Never installed or run setuid. A fresh audit is due when Ubuntu ships its
                                                  fix for CVE-2026-87766, when the manifest's floor moves, or when the Engine changes the flags it builds a
                                                  sandbox with, either way, or how it chooses between them.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A small C program that builds a sandbox from unprivileged namespaces, then runs the tool in it & holds
                                                  no privilege of its own, because nothing here installs it setuid. It is the one boundary between a parser &
                                                  the host, so every other approval in these records leans on this one.
    1b Recent CVEs, issues or exploits            CVE-2026-87766, GHSA-pxhw-h44j-8pfx: during setup, a file or folder bubblewrap creates beneath content it
                                                  has already mounted can follow a symlink in that content onto the host. It is fixed in 0.12.0, which Debian
                                                  12 carries as 0.12.0-1~deb12u1. On 12/25/2026 Ubuntu still lists 22.04, 24.04 & 26.04 vulnerable, with no
                                                  fixed package. The Engine is not exposed either way it builds a sandbox: every mount point is made before
                                                  the folder an upload is in is bound, which is always last, & nothing is mounted beneath that folder. A
                                                  shared /proc is the kernel's, bound whole before any of them, & /proc/sys over it where root builds the
                                                  sandbox. CVE-2026-41163 & CVE-2020-5291 affect a setuid bubblewrap alone, which nothing here installs.
                                                  Nothing has been fixed upstream since 0.13.1.
    1c Development activity & breakage risk       Active, with 0.13.1 of October 2026 the newest, & nothing on its main branch since but a --umask option.
                                                  0.12.0 reworked how a sandbox is set up & dropped setuid mode, & Debian 12 went to it from 0.8.0 in one
                                                  update. The Engine's flags built the same sandboxes on 0.6.1, 0.9.0, 0.12.0 & 0.13.1, with a /proc of its
                                                  own & with a shared one. verifySandboxLauncher() proves a sandbox can be built before any tool runs in one,
                                                  so a launcher that can build neither kind is reported by -v, & the settings decide whether a tool runs
                                                  without it.
    1d What it needs to function                  Unprivileged user namespaces, which a kernel may restrict. Ubuntu 23.10 & later grant one only to a program
                                                  under an AppArmor profile that allows it, so on such a host every sandbox runs the Engine's own copy of
                                                  bwrap, under the profile attached to that copy. A container needs --security-opt seccomp=unconfined &
                                                  --security-opt apparmor=unconfined, or what ABOUT_NETWORK_ISOLATION.txt gives in their place from v5.2.1, &
                                                  a /proc of its own needs --security-opt systempaths=unconfined as well. Below 0.7.0 it also needs
                                                  util-linux's mount & unshare, which Prlimit's approval covers. No network, no service & no state of its own.
                                                  It runs the tool it is handed & nothing else.
    1e Can it be sandboxed or isolated            It is the sandbox. limitCommand() holds it & everything beneath it to the resource ceiling of the tool it
                                                  runs. Where no sandbox can be built, a tool whose profile sets RequireSandbox is refused, & any other is
                                                  refused or run unprotected as --Require Sandbox-- decides, or --Require Sandbox On Docker-- in a container,
                                                  which runs it unprotected by default. Docker covers parts of a container's /proc unless it is told not to,
                                                  so with the two options v5.1.7 still builds no sandbox there, & v5.2.1 builds one that shares that /proc.
    1f Security options & hardened configuration  Every sandbox carries --unshare-all, --die-with-parent & --new-session, the system's folders read only, &
                                                  the Engine's own passwd, group & machine-id where it can make them. Its own root & /dev are read only, so a
                                                  tool writes in /tmp, /run, /dev/shm & the folder it was handed, & nowhere else. The network is shared only
                                                  with a call that asks for it, & then with no resolver. With a /proc of its own a sandbox carries
                                                  --unshare-user & --disable-userns from 0.8. Sharing one, from v5.2.1, it carries --unshare-user alone,
                                                  because --disable-userns writes beneath /proc/sys, which is read only there. Seen from inside, either way:
                                                  no capability, no network, & of the host's folders the system's alone, read only. With a /proc of its own,
                                                  no other process, & no user namespace from 0.8. Sharing one, every process in the container, by its name,
                                                  command line, mounts & connections, & the numbers of the descriptors its own account's processes hold, &
                                                  none of their memory, environment or files; & a user namespace, one deep & with no map, in which a program
                                                  keeps every capability it asks for. A tool is handed every descriptor its command was started with. No
                                                  seccomp filter is passed.
    1g Could another dependency do this better    No. It is the sandbox Flatpak relies on, & it needs no service & no privilege. A seccomp filter passed to it
                                                  that refuses new user namespaces, as Flatpak's does, would hold a tool that shares /proc as --disable-userns
                                                  holds one elsewhere, & is worth the work order the audit of 12/10 proposed.
    1h Origin & supply chain risk                 The containers project on GitHub, maintained by Simon McVittie & others, & installed from each
                                                  distribution's signed archive. The Engine's copy is the system's binary, compared by hash whenever -fp or -v
                                                  checks it, & reported BEHIND once the system's binary changes.
    1i Dependency traps for existing installs     On Ubuntu 23.10 & later a sandbox needs the Engine's copy & its AppArmor profile, which --setup
                                                  --install-depends installs, & -fp reports a copy that is MISSING, UNSAFE, NOT RUNNABLE, ORPHANED or BEHIND.
                                                  A fix to the system's bubblewrap reaches no sandbox until --setup --update-depends refreshes the copy. A
                                                  container builds no sandbox unless it was started with the options the documents name. From v5.2.1 a
                                                  container started with them builds one where v5.1.7 built none, so a conversion that was refused there, or
                                                  ran unprotected, runs in a sandbox that shares the container's /proc. Below 0.8 a sandbox cannot stop a tool
                                                  making user namespaces.
    2a System package versus a source build       The system package, because each distribution's archive carries its fixes & the AppArmor profile attaches to
                                                  a copy of it: 0.9.0-1ubuntu0.3 on Ubuntu 24.04, 0.6.1-1ubuntu0.3 on Ubuntu 22.04 & 0.12.0-1~deb12u1 on
                                                  Debian 12. A source build is not needed while the Engine's mount order keeps CVE-2026-87766 out of reach.
    2b Build flags, libraries & features          The distributions' builds. Ubuntu 24.04 installs it without the setuid bit, & nothing here adds one.
    2c Minimum version & version edge cases       The manifest says 0.4. Below 0.7.0 the Engine builds its sandbox inside util-linux's mount & unshare, which
                                                  was run with Ubuntu 22.04's 0.6.1 on a host & in a container. --disable-userns needs 0.8, & CVE-2026-87766
                                                  is fixed in 0.12.0. Raising the floor to 0.8 is proposed to the Owner, & would leave Ubuntu 22.04's 0.6.1
                                                  short of it.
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

## Approval 6

**Use:** Builds the sandbox Blender runs in, as canon v5.1.7 & v5.2.1 build it.
**Approved:** 12/25/2026, by the Owner: [#139](https://github.com/zelon88/Purple_Team/pull/139), for HRProprietary v5.1.7 & v5.2.1 & HRConvert2 v4.4.9
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.2.1's final, `93ec4c4`, tree `3d42dcb3f49d`, & v5.1.7, `457427e`, tree `2b193d718aba`, which give the same

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ModelBlender, Preview | AUDITED | – | 12/25/2026, on v5.1.7, `457427e`, & v5.2.1's final, `93ec4c4`. Blender 4.0.2, given the options `blender.php` gives it, read a model & wrote another under the blender profile, in each one's sandbox with a /proc of its own & in v5.2.1's that shares a container's /proc. Given the two options, v5.1.7 builds none there & refuses Blender. Preview's picture was not drawn. The profile is the same in both. |
| HRConvert2 | ModelBlender, Preview | AUDITED | – | 12/25/2026, on v4.4.9, `61c7304`. Its own functions built Blender's sandbox as canon v5.1.7's do, & Blender 4.0.2 converted a model in it. Given the two options, a container builds none & refuses Blender. |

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
    Approved on                                   12/25/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as canon v5.1.7 & v5.2.1 build the sandbox Blender runs in, & as HRConvert2 v4.4.9 builds it, which
                                                  is as v5.1.7 does, for Blender under the blender profile. The folder an upload is in is bound last, &
                                                  nothing is mounted beneath /in, /out or /work, & the blender profile adds no path, no tmpfs & no mapping to
                                                  root, & sets two variables alone, PYTHONPATH empty & PYTHONNOUSERSITE 1. That order keeps CVE-2026-87766 out
                                                  of reach where a distribution's package still carries it, as Ubuntu's do, so a change to it, or a profile
                                                  that mounts beneath those folders, needs a fresh audit first. With a /proc of its own the sandbox carries
                                                  --disable-userns from 0.8. In v5.2.1, where the kernel refuses a sandbox a /proc of its own, as in a
                                                  container whose /proc Docker covers in part, Blender runs in one that shares that /proc, read only, without
                                                  --disable-userns, where v5.1.7 refuses it. There Blender, or what a scene makes it read, can reach the
                                                  names, command lines, mounts & connections of every process in the container, & so the folder of any
                                                  conversion running at the same moment, whose name is also where that visitor's downloads are staged for a
                                                  browser to fetch. Blender can also make a user namespace & keep every capability in it. It can read no other
                                                  process's memory, environment or open files, write nothing in /proc & signal no other process. Never
                                                  installed or run setuid. A fresh audit is due when Ubuntu ships its fix for CVE-2026-87766, when the
                                                  manifest's floor moves, or when the Engine changes the flags it builds a sandbox with, either way, or how it
                                                  chooses between them.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A small C program that builds a sandbox from unprivileged namespaces, then runs the tool in it & holds
                                                  no privilege of its own, because nothing here installs it setuid. For these two pipelines it is the boundary
                                                  between Blender's readers & the host, & a reader that follows a path a model names reaches only what it
                                                  shows: the system's folders, the Engine's own passwd, group & machine-id, the sandbox's /proc, & the
                                                  conversion's own two folders. A /proc the sandbox shares shows every process in the container.
    1b Recent CVEs, issues or exploits            CVE-2026-87766, GHSA-pxhw-h44j-8pfx: during setup, a file or folder bubblewrap creates beneath content it
                                                  has already mounted can follow a symlink in that content onto the host. It is fixed in 0.12.0, which Debian
                                                  12 carries as 0.12.0-1~deb12u1. On 12/25/2026 Ubuntu still lists 22.04, 24.04 & 26.04 vulnerable, with no
                                                  fixed package. The Engine is not exposed either way it builds a sandbox: every mount point is made before
                                                  the folder an upload is in is bound, which is always last, & nothing is mounted beneath that folder. A
                                                  shared /proc is the kernel's, bound whole before any of them, & /proc/sys over it where root builds the
                                                  sandbox. CVE-2026-41163 & CVE-2020-5291 affect a setuid bubblewrap alone, which nothing here installs.
                                                  Nothing has been fixed upstream since 0.13.1.
    1c Development activity & breakage risk       Active, with 0.13.1 of October 2026 the newest, & nothing on its main branch since but a --umask option.
                                                  0.12.0 reworked how a sandbox is set up & dropped setuid mode, & Debian 12 went to it from 0.8.0 in one
                                                  update. The Engine's flags built the same sandboxes on 0.6.1, 0.9.0, 0.12.0 & 0.13.1, with a /proc of its
                                                  own & with a shared one. verifySandboxLauncher() proves a sandbox can be built before any tool runs in one,
                                                  so a launcher that can build neither kind is reported by -v, & the settings decide whether a tool runs
                                                  without it.
    1d What it needs to function                  Unprivileged user namespaces, which a kernel may restrict. Ubuntu 23.10 & later grant one only to a program
                                                  under an AppArmor profile that allows it, so on such a host every sandbox runs the Engine's own copy of
                                                  bwrap, under the profile attached to that copy. A container needs --security-opt seccomp=unconfined &
                                                  --security-opt apparmor=unconfined, or what ABOUT_NETWORK_ISOLATION.txt gives in their place from v5.2.1, &
                                                  a /proc of its own needs --security-opt systempaths=unconfined as well. Below 0.7.0 it also needs
                                                  util-linux's mount & unshare, which Prlimit's approval covers. No network, no service & no state of its own.
                                                  It runs the tool it is handed & nothing else.
    1e Can it be sandboxed or isolated            It is the sandbox. limitCommand() holds it & Blender beneath it to their limits. The blender profile sets
                                                  RequireSandbox, so Blender is refused where no sandbox can be built, whatever --Require Sandbox or --Require
                                                  Sandbox On Docker says. In a container given the two options that is so in v5.1.7, & v5.2.1 runs Blender in
                                                  a sandbox that shares the container's /proc.
    1f Security options & hardened configuration  Every sandbox carries --unshare-all, --die-with-parent & --new-session, the system's folders read only, &
                                                  the Engine's own passwd, group & machine-id where it can make them, with --unshare-user & --disable-userns
                                                  from 0.8 where it has a /proc of its own, & --unshare-user alone where it shares one. Its own root & /dev
                                                  are read only, so Blender writes in /tmp, /run, /dev/shm & the folder it was handed, & nowhere else. It
                                                  passes the caller's environment on, but for what a profile sets, & the blender profile sets an empty
                                                  PYTHONPATH & PYTHONNOUSERSITE 1 for Blender's Python, which reads both. Sharing a container's /proc, Blender
                                                  is shown every process there, by its name, command line, mounts & connections, & may make a user namespace,
                                                  one deep, & keep every capability in it. No seccomp filter is passed, so a flaw in any reader Blender runs
                                                  meets the whole of the kernel's interface.
    1g Could another dependency do this better    No. The seccomp filter 12/10's audit proposed a work order for matters more for Blender than for most tools
                                                  here, & most where its sandbox shares /proc.
    1h Origin & supply chain risk                 The containers project on GitHub, maintained by Simon McVittie & others, & installed from each
                                                  distribution's signed archive. The Engine's copy is the system's binary, compared by hash whenever -fp or -v
                                                  checks it, & reported BEHIND once the system's binary changes.
    1i Dependency traps for existing installs     On Ubuntu 23.10 & later a sandbox needs the Engine's copy & its AppArmor profile, which --setup
                                                  --install-depends installs, & -fp reports a copy that is MISSING, UNSAFE, NOT RUNNABLE, ORPHANED or BEHIND.
                                                  A fix to the system's bubblewrap reaches no sandbox until --setup --update-depends refreshes the copy. A
                                                  container builds no sandbox unless it was started with the options the documents name, & from v5.2.1 one
                                                  started with them runs Blender where v5.1.7 refused it. Below 0.8 a sandbox cannot stop a tool making user
                                                  namespaces.
    2a System package versus a source build       The system package, because each distribution's archive carries its fixes & the AppArmor profile attaches to
                                                  a copy of it: 0.9.0-1ubuntu0.3 on Ubuntu 24.04, 0.6.1-1ubuntu0.3 on Ubuntu 22.04 & 0.12.0-1~deb12u1 on
                                                  Debian 12. A source build is not needed while the Engine's mount order keeps CVE-2026-87766 out of reach.
    2b Build flags, libraries & features          The distributions' builds. Ubuntu 24.04 installs it without the setuid bit, & nothing here adds one.
    2c Minimum version & version edge cases       The manifest says 0.4. Below 0.7.0 the Engine builds its sandbox inside util-linux's mount & unshare, which
                                                  was run with Ubuntu 22.04's 0.6.1 on a host & in a container. --disable-userns needs 0.8, & CVE-2026-87766
                                                  is fixed in 0.12.0. Raising the floor to 0.8 is proposed to the Owner, & would leave Ubuntu 22.04's 0.6.1
                                                  short of it.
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
| 3 | 12/22/2026 | 01/01/2028 | `7c96c5833dee4123` | RETIRED 12/25/2026, replaced by approval 5 |
| 4 | 12/22/2026 | 01/01/2028 | `197f7d0f0739548a` | RETIRED 12/25/2026, replaced by approval 6 |
| 5 | 12/25/2026 | 01/01/2028 | `4c51857eb4ae2889` | CURRENT |
| 6 | 12/25/2026 | 01/01/2028 | `1f66fd15cc448a3d` | CURRENT |
