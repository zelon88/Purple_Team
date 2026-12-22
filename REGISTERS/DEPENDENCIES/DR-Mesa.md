# DR-Mesa

**ID:** DR-Mesa
**Dependency:** Mesa
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Is loaded by Blender in the ModelBlender pipeline, & never draws there.
**Approved:** 12/19/2026, by the Owner: E3 of HRConvert2 v4.4.8, [REL-HRConvert2-v4.4.8](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.8.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ModelBlender | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. Canon runs it for the first time, by HRConvert2's pipeline, which draws nothing. |
| HRConvert2 | ModelBlender | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  apt
    Package                                       libegl1 libegl-mesa0 libgl1-mesa-dri
    Minimum version                               -
    License                                       MIT
    Source                                        https://mesa3d.org
    Maximum version                               -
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
    Notes or Conditions                           Approved as a tool the ModelBlender pipeline never runs. The approvals tool files Mesa here because it is in
                                                  3D Scenes, this pipeline's subsystem. A conversion never opens libEGL_mesa or llvmpipe, as was traced, &
                                                  draws nothing: it maps libgbm, libGL & libGLX as it starts, because Blender links them, & makes no context.
                                                  The Preview pipeline's record holds Mesa's approval to draw. A fresh audit is due if this pipeline is made
                                                  to draw.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Not applicable here, because this pipeline never draws, so Mesa reads nothing of an upload in it. Blender
                                                  maps Mesa's libgbm, & libglvnd's libGL & libGLX, as it starts, because it links them, & opens no display &
                                                  makes no context.
    1b Recent CVEs, issues or exploits            None that reaches this pipeline. The Preview pipeline's record holds Mesa's own.
    1c Development activity & breakage risk       The Preview pipeline's record holds it.
    1d What it needs to function                  Nothing here, because nothing here draws.
    1e Can it be sandboxed or isolated            It never runs here. Blender's process, which maps it, runs under the blender profile.
    1f Security options & hardened configuration  None. It is used as its packages ship it, by the Preview pipeline alone.
    1g Could another dependency do this better    Not applicable here.
    1h Origin & supply chain risk                 The distribution's signed archive, in main. The Preview pipeline's record holds the rest.
    1i Dependency traps for existing installs     --uninstall-depends --subsystem="3D Scenes" removes libegl1 & Mesa, & the package manager removes every
                                                  package that needs them, which on a desktop is most of the desktop. INSTALLATION_INSTRUCTIONS says never to,
                                                  on a host that runs anything else.
    2a System package versus a source build       The system packages, always.
    2b Build flags, libraries & features          As the distribution builds them.
    2c Minimum version & version edge cases       None. The entry asks only that the dynamic linker's cache names libEGL_mesa.so.0.
    2d Licensing implications of the build        MIT, as the manifest says. Compatible with GPLv3.
    3a Distribution method                        The distribution's packages, & never bundled.
    3b Download source used                       The host's package archive.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Scenes" installs libegl1, libegl-mesa0 &
                                                  libgl1-mesa-dri with the package manager, after PHP & Blender.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The version command reads /etc/ld.so.cache with PHP, & fails, naming why, where it holds no
                                                  libEGL_mesa.so.0.
    3f Build script provided                      No, & none is needed.
```

## Approval 2

**Use:** Draws Blender's Workbench pictures for the Preview pipeline.
**Approved:** 12/19/2026, by the Owner: E3 of HRConvert2 v4.4.8, [REL-HRConvert2-v4.4.8](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.8.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Preview | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. Canon runs it for the first time, by HRConvert2's pipeline & profile, whose program draws a scene's material colours with no GPU. Ubuntu 24.04 still carries the version audited. |
| HRConvert2 | Preview | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  apt
    Package                                       libegl1 libegl-mesa0 libgl1-mesa-dri
    Minimum version                               -
    License                                       MIT
    Source                                        https://mesa3d.org
    Maximum version                               -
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
    Notes or Conditions                           Approved as the distribution's libegl1, 1.7.0-1build1, & Mesa's libegl-mesa0 & libgl1-mesa-dri,
                                                  25.2.8-0ubuntu0.24.04.5 on Ubuntu 24.04, with the mesa-libgallium & libllvm20 they bring, for Blender's
                                                  Workbench pictures alone, drawn by llvmpipe through EGL with no surface, under the blender sandbox profile,
                                                  with no GPU device & no display. Holds while Workbench draws a scene's material colours, as the Preview
                                                  program sets, so no image a model carries reaches Mesa. A fresh audit is due if anything else draws with it,
                                                  if the sandbox is given a GPU, or if Workbench is set to draw a model's textures.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        With care. llvmpipe draws in software inside Blender's own process, so the process that parsed the upload
                                                  also runs LLVM's compiler, which compiles Blender's own Workbench shaders, & no shader comes from an upload.
                                                  What an upload reaches in Mesa is the geometry & the colours drawn, & with the material colours Workbench
                                                  uses here, no image. The compiler maps memory it has written as code, which a sandbox with no seccomp filter
                                                  does not forbid, & which a flaw in any reader of the same process could use too.
    1b Recent CVEs, issues or exploits            None open that reaches it. USN-8427-1, of 06/15/2026, fixed CVE-2026-40393 in 24.04's Mesa at
                                                  25.2.8-0ubuntu0.24.04.2, & 24.04 carries 25.2.8-0ubuntu0.24.04.5 on 12/18/2026. libglvnd's CVE-2023-45924 is
                                                  in libGLX's code, which Workbench does not draw through.
    1c Development activity & breakage risk       Mesa is very active, & Ubuntu has moved 24.04's from 24.0.5 to 25.2.8 through its updates, with fixes as
                                                  they come. libglvnd's newest release is 1.7.0, of 09/12/2023.
    1d What it needs to function                  libglvnd's EGL & dispatch, Mesa's EGL & gallium, & LLVM 20, which the packages bring. No display, no GPU &
                                                  no network: EGL draws with no surface.
    1e Can it be sandboxed or isolated            It runs inside Blender's process, under the blender profile, which shows it no GPU device & no display, so
                                                  it draws in software. Workbench took 486 MiB here, & died under a data limit of 512 MiB, where Cycles drew.
                                                  A picture Workbench cannot draw is drawn by Cycles, with a warning.
    1f Security options & hardened configuration  None of its own. Blender asks it for an EGL context with no surface, & the Preview program sets Workbench's
                                                  studio light & material colours.
    1g Could another dependency do this better    No, for Workbench. Cycles draws without it, & is the fallback.
    1h Origin & supply chain risk                 Low. The distribution's signed archive, in main, updated with the host.
    1i Dependency traps for existing installs     --uninstall-depends --subsystem="3D Scenes" removes libegl1 & Mesa, & the package manager removes every
                                                  package that needs them, which on a desktop is most of the desktop. INSTALLATION_INSTRUCTIONS says never to,
                                                  on a host that runs anything else. Mesa requires Blender as well as PHP, so a host whose Blender is refused,
                                                  the Docker image among them, installs none of it.
    2a System package versus a source build       The system packages, always.
    2b Build flags, libraries & features          As the distribution builds them, with llvmpipe on LLVM 20.
    2c Minimum version & version edge cases       None. The entry asks only that the dynamic linker's cache names libEGL_mesa.so.0.
    2d Licensing implications of the build        MIT, as the manifest says. Compatible with GPLv3.
    3a Distribution method                        The distribution's packages, & never bundled.
    3b Download source used                       The host's package archive, main on Ubuntu.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Scenes" installs libegl1, libegl-mesa0 &
                                                  libgl1-mesa-dri with the package manager, after PHP & Blender.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The version command reads /etc/ld.so.cache with PHP, & fails, naming why, where it holds no
                                                  libEGL_mesa.so.0.
    3f Build script provided                      No, & none is needed.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/19/2026 | 01/01/2028 | `c9ce7e16ad5c2aa5` | CURRENT |
| 2 | 12/19/2026 | 01/01/2028 | `bb74d95ef2f4f422` | CURRENT |
