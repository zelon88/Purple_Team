# DR-Blender

**ID:** DR-Blender
**Dependency:** Blender
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 2

**Use:** Converts 3D scenes & models, & draws a picture of one.
**Approved:** 12/21/2026, by the Owner: [#95](https://github.com/zelon88/Purple_Team/pull/95), for [WO-0015](../../WORK_ORDERS/WO-0015_PIPELINE_FALLBACK.md) condition 2
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 1, tree `e988130c6ea3`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ModelBlender, Preview | JUDGED | – | 12/21/2026, on v5.1.7's candidate 4, tree `41313d3416e3`. Canon runs HRConvert2 v4.4.8's ModelBlender & Preview programs byte for byte, with the same facts & profile, & its gate programs judge as v4.4.8's do. It runs Blender first on the 4 pairs the two model pipelines share & second on none, until it takes the fallback in [WO-0016](../../WORK_ORDERS/WO-0016_CANON_TAKES_THE_FALLBACK.md), so what approval 2 adds for a second reader does not reach it yet. CVE-2026-144472 reaches it as it reaches HRConvert2. |
| HRConvert2 | ModelBlender, Preview | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        blender
    Programs                                      -
    Install type                                  apt
    Package                                       blender
    Minimum version                               4.0
    License                                       GPL-2.0-or-later
    Source                                        https://www.blender.org
    Maximum version                               4.1
    Build                                         -
    Build files                                   -
    Sandbox profile                               blender 00d67fdf6a4acafa
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/21/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the distribution's blender package, 4.0.2+dfsg-1ubuntu8 on Ubuntu 24.04, audited on amd64, run
                                                  only by the ModelBlender & Preview pipelines' own programs, through buildBlenderCommand() with --background,
                                                  --factory-startup, --disable-autoexec & -noaudio, under the blender sandbox profile, which never runs it
                                                  without a sandbox. It is approved to read obj, ply, stl, fbx, gltf, glb, x3d, wrl, 3ds & dxf, to write every
                                                  format blenderFormats() lists, & to draw with Workbench or Cycles. It is not approved to read blend.
                                                  Blender's reader of a blend carries published flaws that 4.0.2 is given no fix for, CVE-2026-119722 among
                                                  them, & Blender's developers ask that a blend be trusted as a script is, so a blend upload is outside this
                                                  approval, though a blend Blender writes is not. From HRConvert2 v4.4.9 it is also the second reader of pairs
                                                  the Model pipeline converts first, & reads a file there only where the Model pipeline failed on it, gated &
                                                  sandboxed as a first reader is. It is approved as the second reader of an stl, an fbx, a gltf & a glb, but
                                                  not to write a glb from a gltf or a gltf from a glb, where its image readers would decode the pictures a
                                                  glTF carries, & never of an obj or a ply, which it reads with its own readers, in C++. A gltf or glb is read
                                                  only behind the gltf gate program from v4.4.8 on, & an obj, ply, stl or 3ds only behind the gate program its
                                                  pipeline names for it. An x3d or wrl is read only by a program that keeps the X3D add-on from handing a
                                                  texture to ImageMagick through a shell. Holds while --Enable Per Conversion Limits-- is TRUE, the default,
                                                  so a scope or a data limit holds Blender to the Model memory: with it FALSE nothing does. Blender's Python
                                                  is the distribution's Python 3.12, which has a section of its own in this record. A fresh audit is due when
                                                  the package's version, either pipeline's program, the blender profile, the formats Blender is handed or the
                                                  pairs it reads second change, or when a flaw is published against a reader it approves.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        In part. A 3D suite in C & C++ that runs once per conversion or picture, from its factory settings, in the
                                                  background & with --disable-autoexec, so a registered script & a Python driver are skipped, as was seen, &
                                                  only a driver Blender's own check calls safe is evaluated. It reads obj & ply with its own C++ readers, &
                                                  stl, fbx, gltf, glb, x3d, wrl, 3ds & dxf with Python add-ons on the distribution's Python 3.12, with NumPy
                                                  for fbx & glTF. Several follow a path a model names, to a texture, an Inline, a material library or a
                                                  buffer, so what they reach is what the sandbox shows, which is the system's own files & nothing of the
                                                  application's. An image a model carries is decoded by Blender's image readers, chosen by its first bytes
                                                  whatever the model calls it, where the fbx reader asks for one, where a glTF is written, & wherever Cycles
                                                  draws one. A blend is Blender's own memory written out, & reading one reaches every structure Blender has.
                                                  As the second reader it is handed whatever file the Model pipeline failed on, & whoever made the file can
                                                  arrange that, so it reads such a file as it reads any other.
    1b Recent CVEs, issues or exploits            Several, & none is fixed in 4.0.2. CVE-2026-119722, a heap out-of-bounds access in the blend reader's
                                                  read_struct() that can run code, & CVE-2026-119720 & 119721, out-of-bounds reads in the same reader, are
                                                  fixed in 4.5.15 & 5.2.3, & CVE-2026-60103, in its SDNA parsing, on 5.3's branch. CVE-2026-119718, an
                                                  overflow in reading the point cache a blend names, is fixed in 4.5.15 & 5.2.3 too. CVE-2026-119719 is in the
                                                  thumbnailer, which nothing here runs. On 12/18/2026 Ubuntu's tracker shows 24.04's 4.0.2 affected by
                                                  CVE-2026-60103 & 119722 with no fix, & Debian shows bookworm's & trixie's vulnerable. Each is in the reader
                                                  of a blend, which this approval leaves out. CVE-2026-144472, published on 12/03/2026 & fixed in 5.2.1, is a
                                                  heap out-of-bounds read in Blender's own JPEG 2000 reader, imb_load_jp2_stream(), which reads each of a
                                                  picture's components at the size of its first. A picture a model carries reaches it wherever Blender decodes
                                                  one, as 1a says, so an upload can. It reads past a buffer & writes nothing, inside the sandbox. Debian shows
                                                  bookworm's & trixie's vulnerable to it as well, & on 12/21/2026 24.04 still carries 4.0.2+dfsg-1ubuntu8,
                                                  with no update. None is published against its readers of obj, ply, stl, fbx, gltf, x3d, 3ds or dxf. Its
                                                  images are read through OpenImageIO 2.4.17 & OpenEXR 3.1.5, from 24.04's universe, where OpenEXR's 2026
                                                  fixes reach 24.04 only through Ubuntu Pro, & a JPEG 2000 picture through 24.04's OpenJPEG, 2.5.0-2ubuntu0.6,
                                                  in main.
    1c Development activity & breakage risk       Upstream is very active: 5.3 is current, since 11/10/2026, & 4.5 & 5.2 are its long term releases, supported
                                                  to 07/2027 & 07/2028. 4.0 was never one, & has had no release since 4.0.2 in December 2023. Ubuntu last
                                                  rebuilt 24.04's package on 04/08/2024, with no change, & it sits in universe's release pocket with no update
                                                  since. So 4.0.2 is what every 24.04 host runs, with no fix coming, until the manifest takes another release.
                                                  The programs here were written & tried against 4.0.2 alone, which is why 4.1 is refused. From 4.2 Blender
                                                  ships only its core add-ons, & those for x3d, 3ds & dxf moved to its extensions site, so a later release
                                                  needs them installed apart.
    1d What it needs to function                  The distribution's blender package & the libraries it brings, FFmpeg's, OpenImageIO's, OpenEXR's, OpenVDB's,
                                                  Embree's & OpenColorIO's among them, the system's Python 3.12, NumPy for fbx & glTF, & Mesa for Workbench
                                                  alone. No display, no GPU & no network. It runs sh -c xdg-user-dir DOCUMENTS as it starts, to find a
                                                  documents folder, & needs a writable HOME & /tmp, which the sandbox gives it. Here a small model took 190
                                                  MiB to convert, 486 MiB to draw with Workbench & 281 MiB with Cycles. The product chat measured Workbench
                                                  failing under 1 GiB of address space.
    1e Can it be sandboxed or isolated            Yes, & it never runs without one. The blender profile sets RequireSandbox, & an empty PYTHONPATH &
                                                  PYTHONNOUSERSITE for its Python, & nothing else, so Blender runs as the Engine's own account with no
                                                  network, the system's folders read only, the folder it reads bound read only & holding a copy of the upload
                                                  alone, & an empty folder to write into, from which only the output leaves. A scope's ceiling, or a data
                                                  limit where no scope can be made, holds it to the Model memory, 2048 MiB by default, while --Enable Per
                                                  Conversion Limits-- is TRUE, & with it FALSE nothing holds its memory. The time limit holds each run to 300
                                                  seconds by default. A 101 KB blend whose nodes build a grid took 1270 MiB & wrote an 899 MB stl in 51
                                                  seconds here, so what Blender writes is bounded by the time limit alone. A gzipped x3d or wrl & an fbx's
                                                  compressed arrays are inflated whole, with no ceiling of their own. Workbench died under a data limit of 512
                                                  MiB here, where Cycles drew. Where it reads second, every attempt at the conversion shares one window of
                                                  time, --Maximum Fallback Runtime-- times the Model type's limit, 2 by default, & each command still stops at
                                                  its own.
    1f Security options & hardened configuration  --background, --factory-startup, --disable-autoexec & -noaudio, a blend refused before anything opens it,
                                                  Freestyle turned off before a picture is drawn, & each program handed as --python-expr, with its paths after
                                                  --, each escaped. Only a driver Blender's check calls safe runs, & a registered script never does. Its
                                                  Python reads the variables of the environment it is handed, PYTHONPATH among them, because Ubuntu builds it
                                                  on the system's Python, & the sandbox passes the caller's environment on, so the blender profile gives it an
                                                  empty PYTHONPATH & PYTHONNOUSERSITE 1. The X3D add-on hands any .gif it finds to ImageMagick's convert
                                                  through /bin/sh, as was seen, & no option of its own turns that off, so the program gives it a picture
                                                  conversion that hands each path back as it is, before an x3d or a wrl is read, & then the add-on ran none.
                                                  The DXF add-on's ACIS export, which writes files beside the drawing, is off by default, & the program leaves
                                                  it so.
    1g Could another dependency do this better    For x3d, wrl, 3ds & dxf, & for carrying a model's animation across fbx & glTF, nothing here does it at all:
                                                  Assimp's build leaves those readers out & trimesh has none. For obj, ply, stl, fbx & glTF, Assimp & trimesh
                                                  already do, & the pipeline leaves those pairs to them first, & to Blender second only for stl, fbx & glTF,
                                                  where they failed. A Blender of Blender's own build, at 4.5 or 5.2, would carry the blend reader's fixes, &
                                                  5.2 the JPEG 2000 reader's, at the cost of owning every update after it.
    1h Origin & supply chain risk                 Ubuntu's universe, from Debian's package, kept by the Debian Multimedia team, & installed from the
                                                  distribution's signed archive. Universe has no security support from Canonical but Ubuntu Pro's, & Ubuntu
                                                  has shipped no update to 4.0.2 since 24.04 was released, nor a fix for any of its 2026 flaws. The
                                                  packaging's patches change install paths & the build, & none fixes a flaw. Blender's developers fix only the
                                                  current release & the two long term ones, so none comes for 4.0.
    1i Dependency traps for existing installs     Debian 12 carries 3.4.1 & Ubuntu 22.04 3.0.1, & the manifest refuses both, so such a host, the Docker image
                                                  among them, converts & draws nothing with Blender, & installs none of 3D Scenes, because NumPy & Mesa
                                                  require it. The repository's config.php, which the image takes, names no format only Blender reads. An
                                                  installation upgraded to v4.4.8 offers no format only Blender reads until its config.php's model lists name
                                                  it, by hand. Installing it brings dozens of libraries, FFmpeg's & OpenVDB's among them. Its Python is the
                                                  system's, so an upgrade of python3.12, or a package installed into the system's Python, changes what its
                                                  add-ons run with. Where 3D Scenes is installed, Blender is the second reader of the pairs this approval
                                                  names with no setting changed, because the default model lists name stl, fbx, gltf & glb.
    2a System package versus a source build       The system package, because Blender is a large build of many libraries, & Ubuntu 24.04 carries 4.0.2. A
                                                  build of 4.5 or 5.2 from Blender's own releases would carry the blend reader's fixes, at the cost of owning
                                                  its updates.
    2b Build flags, libraries & features          Debian's build: Cycles with Embree on amd64, OpenVDB on amd64, FFmpeg, OpenImageIO, OpenEXR, OpenJPEG,
                                                  libwebp, OpenColorIO & OpenSubdiv, on the system's Python 3.12 rather than its own. No Open Shading
                                                  Language, so no shader script runs, & no USD, Alembic, Collada, OpenImageDenoise or OpenXR. Its add-ons are
                                                  4.0's: FBX 5.8.13, glTF 4.0.44, STL 1.1.3, X3D 2.3.1, 3DS 2.4.8 & DXF 0.9.8.
    2c Minimum version & version edge cases       4.0, & below 4.1, which the manifest refuses, as its VersionPattern reads blender --version. Ubuntu 24.04's
                                                  4.0.2+dfsg-1ubuntu8 is the one release the programs were tried against. Debian 12's 3.4.1, Ubuntu 22.04's
                                                  3.0.1 & Ubuntu 26.04's 5.0.1 are refused.
    2d Licensing implications of the build        GPL-2.0-or-later, with parts of Cycles under Apache-2.0, as Debian's copyright file says. Compatible with
                                                  GPLv3. HRConvert2 runs it as a separate program & does not redistribute it.
    3a Distribution method                        The distribution's package, from the manifest's entry, & never bundled.
    3b Download source used                       The host's package archive, universe on Ubuntu.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Scenes" installs blender with the package
                                                  manager, & blender --version is read against the manifest's window.
    3d Inspection of any bundled binary or code   Nothing is bundled. Ubuntu's source for 4.0.2+dfsg-1ubuntu8 was read where an answer rests on it: the image
                                                  readers, the OBJ importer, the thumbnailer & the packaging's patches.
    3e Sanity check of the build system           Debian's & Ubuntu's build of the package, with Blender's own CMake. The version command is blender
                                                  --version, which runs outside the sandbox & reads nothing an upload holds.
    3f Build script provided                      No. Nothing is built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/19/2026 | 01/01/2028 | `6d68c75c153a4549` | RETIRED 12/21/2026, replaced by approval 2 |
| 2 | 12/21/2026 | 01/01/2028 | `9e83fee93d712245` | CURRENT |
