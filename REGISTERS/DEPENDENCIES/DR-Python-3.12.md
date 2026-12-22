# DR-Python-3.12

**ID:** DR-Python-3.12
**Dependency:** Python 3.12
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Runs inside Blender.
**Approved:** 12/19/2026, by the Owner: E5 of HRConvert2 v4.4.8, [REL-HRConvert2-v4.4.8](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.8.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ModelBlender, Preview | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. Canon runs it for the first time, inside Blender alone, by HRConvert2's programs & profile. Ubuntu 24.04 still carries 3.12.3-1ubuntu0.19, the build audited. Read again on 12/22/2026, on candidate 7, tree `761f859780bb`: its version command is given --python-exit-code 1, as HRConvert2 v4.4.9's is, & still reads nothing an upload holds. |
| HRConvert2 | ModelBlender, Preview | AUDITED | – | 12/21/2026, on v4.4.9's candidate 1, tree `e988130c6ea3`, for Blender as a second reader, by [#95](https://github.com/zelon88/Purple_Team/pull/95). On an stl, an fbx, a gltf or a glb the Model pipeline failed on, Blender runs the add-ons 1a names, with the modules it names & no other, & its version command, given --python-exit-code 1, still reads nothing an upload holds. Ubuntu 24.04 still carries 3.12.3-1ubuntu0.19, the build audited, so it still holds. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  apt
    Package                                       libpython3.12t64
    Minimum version                               3.12
    License                                       PSF-2.0
    Source                                        https://www.python.org
    Maximum version                               3.13
    Build                                         -
    Build files                                   -
    Sandbox profile                               blender 00d67fdf6a4acafa
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/19/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the distribution's libpython3.12t64 on Ubuntu 24.04, 3.12.3-1ubuntu0.19 or a later update from
                                                  noble-security, audited on amd64, as Blender embeds it to run the ModelBlender & Preview pipelines' own
                                                  programs & the add-ons that read & write every format here but obj, ply & blend. It runs only inside
                                                  Blender's process, under the blender sandbox profile, which gives it an empty PYTHONPATH & PYTHONNOUSERSITE
                                                  1, so it takes no module from a folder the caller's environment names, or from an account's own. Every .pth
                                                  file & module in the system's dist-packages folders reaches it, so what the host installs there runs inside
                                                  every conversion, & this approval does not cover it. A fresh audit is due when Blender is built against
                                                  another Python, when the manifest's window or the blender profile's environment changes, or when a flaw is
                                                  published against a module these add-ons run on an upload & 24.04 does not fix it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        With care. It is the interpreter Blender embeds, & runs the pipelines' programs & the add-ons that read stl,
                                                  fbx, gltf, glb, x3d, wrl, 3ds & dxf, in Blender's own process. The add-ons' own code is Python, which cannot
                                                  read past a buffer's end, so an upload reaches C only in the modules they call, as was traced here: struct
                                                  for stl & 3ds, zlib for an fbx's arrays & a gzipped x3d or wrl, base64 & json for glTF, & pyexpat, on the
                                                  system's expat, for an x3d's XML. It reads the PYTHON variables of its environment & imports site, so a
                                                  folder PYTHONPATH names is searched before its own library, & every .pth file in the system's dist-packages
                                                  folders runs as it starts.
    1b Recent CVEs, issues or exploits            Many in 2026, & 24.04 backports each fix. 3.12.3-1ubuntu0.19, of 12/15/2026, fixed 18, & 0.18, of
                                                  11/25/2026, fixed 7 more, CVE-2026-7210 among them, in the hash salt pyexpat gives expat, which an x3d's XML
                                                  reaches. 0.15, of 06/19/2026, fixed CVE-2026-6100, a use-after-free in the gzip, bz2 & lzma decoders.
                                                  CVE-2026-3446, in which base64 decoding stops at the first padded group, is fixed upstream in 3.13.13 &
                                                  3.14.4, & 24.04's changelog through 0.19 does not carry it. The glTF add-on decodes a data URI with it, & a
                                                  buffer it cut short here ended the conversion, as smaller than the model asks. The tracker lists
                                                  CVE-2026-118444, 118447 & 118448 against python3.12 as needing evaluation, & each is pybddisasm's, which
                                                  nothing here installs. The system's expat, which pyexpat runs on, is 2.6.1-2ubuntu0.9, fixed on 12/07/2026.
    1c Development activity & breakage risk       Upstream gives 3.12 security fixes alone, as source releases, until October 2028. Ubuntu keeps 24.04's
                                                  3.12.3 in main, with Canonical's security support, & backports each fix into it, so its version does not
                                                  move within 24.04, & its fixes come with the host's updates, as 0.19's did on 12/15/2026.
    1d What it needs to function                  Blender, which embeds it, & the libpython3.12-stdlib, libexpat1 & zlib1g it requires. Its add-ons need NumPy
                                                  for fbx & glTF. No network & no display.
    1e Can it be sandboxed or isolated            Yes. It runs only inside Blender's process, under the blender profile, with no network & its memory held as
                                                  Blender's is. The profile gives it an empty PYTHONPATH & PYTHONNOUSERSITE 1: a module in a folder the
                                                  caller's PYTHONPATH named was found here without them, & not with them. Its version command starts Blender
                                                  outside the sandbox, from its factory settings & with a scratch HOME, & reads nothing an upload holds.
    1f Security options & hardened configuration  Blender starts it from its factory settings with --disable-autoexec, & its path holds Blender's own scripts,
                                                  its own library & the system's dist-packages folders. Blender's help offers --python-use-system-env to let
                                                  Python use PYTHONPATH & an account's site-packages, but Ubuntu's build, on the system's Python, reads both &
                                                  the rest of the PYTHON variables without it, as was seen: a module in a PYTHONPATH folder was found, & a
                                                  PYTHONHOME naming nothing stopped its Python starting. So the blender profile empties PYTHONPATH & sets
                                                  PYTHONNOUSERSITE. The rest of the caller's environment still reaches it, which an administrator sets & an
                                                  upload cannot.
    1g Could another dependency do this better    No. Blender's add-ons are Python, & Ubuntu's Blender is built against the system's 3.12. A build of
                                                  Blender's own carries a Python of its own, which would be updated with Blender rather than with the host.
    1h Origin & supply chain risk                 Low. Ubuntu's main, from Debian's python3.12 package, with Canonical's security support, & installed from
                                                  the distribution's signed archive.
    1i Dependency traps for existing installs     Blender requires it, so it is installed with Blender. --uninstall-depends --subsystem="3D Scenes" removes
                                                  it, & the package manager then removes every package that needs it, which on 24.04 includes vim, gdb,
                                                  unbound & LibreOffice's python3-uno where they are installed. Every .pth file & module in
                                                  /usr/lib/python3/dist-packages & /usr/local/lib/python3.12/dist-packages reaches it, so a package installed
                                                  there, by apt or by pip, runs inside every conversion, as a .pth file planted there did here.
    2a System package versus a source build       The system package, because Ubuntu's Blender is built against it.
    2b Build flags, libraries & features          Ubuntu's build: shared, on the system's expat, with computed gotos & without ensurepip, & with Ubuntu's own
                                                  patches, which carry its security fixes.
    2c Minimum version & version edge cases       The manifest says 3.12, & refuses 3.13, read from Blender's own Python as python & its version. Every 24.04
                                                  build reports 3.12.3, so Ubuntu's revision, 0ubuntu0.19 here, is the package manager's to read, not the
                                                  probe's.
    2d Licensing implications of the build        PSF-2.0, compatible with GPLv3. HRConvert2 runs it inside Blender & does not redistribute it.
    3a Distribution method                        The distribution's package, from the manifest's entry, & never bundled.
    3b Download source used                       The host's package archive, main on Ubuntu, with its fixes from noble-security.
    3c How an installer obtains this version      The blender package requires it, so the package manager installs it with Blender, & the application's
                                                  --setup --install-depends --subsystem="3D Scenes" finds it present after Blender, which it requires.
    3d Inspection of any bundled binary or code   Nothing is bundled. Ubuntu's changelogs for 3.12.3-1ubuntu0.19 & for expat 2.6.1-2ubuntu0.9 were read for
                                                  1b.
    3e Sanity check of the build system           The version command asks Blender's Python for its version & prints it, outside the sandbox & from Blender's
                                                  factory settings, & reads nothing an upload holds.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/19/2026 | 01/01/2028 | `85f2d5ae516e9ed4` | CURRENT |
