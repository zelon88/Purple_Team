# DR-NumPy

**ID:** DR-NumPy
**Dependency:** NumPy
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 2

**Use:** Serves Blender's importers & exporters, inside Blender.
**Approved:** 12/21/2026, by the Owner: [#95](https://github.com/zelon88/Purple_Team/pull/95), for [HOLD-0005](../../RECORDS/HOLDS/HOLD-0005.md) item 1 & [WO-0015](../../WORK_ORDERS/WO-0015_PIPELINE_FALLBACK.md) condition 2
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.9's candidate 1, tree `e988130c6ea3`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | ModelBlender, Preview | JUDGED | – | 12/22/2026, on v5.1.7's candidate 7, tree `761f859780bb`. Its entry is HRConvert2 v4.4.9's byte for byte, under the same profile, & both pipelines' programs are HRConvert2's. Seen on Ubuntu 24.04, from an installation under /var/www/html: without python3-numpy, --check-depends reports it absent, with Python's reason, --update-depends passes it by, the pipeline refuses an fbx, a glb & a gltf with 9102 before Blender starts, & --install-depends installs it. With it, five conversions through the pipeline & its sandbox worked. Canon has Blender read nothing second until it takes the fallback in [WO-0016](../../WORK_ORDERS/WO-0016_CANON_TAKES_THE_FALLBACK.md), so that part of the approval does not reach it yet. |
| HRConvert2 | ModelBlender, Preview | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  apt
    Package                                       python3-numpy
    Minimum version                               1.24
    License                                       BSD-3-Clause
    Source                                        https://numpy.org
    Maximum version                               -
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
    Notes or Conditions                           Approved as the distribution's python3-numpy, 1:1.26.4+ds-6ubuntu1 on Ubuntu 24.04, imported by Blender's
                                                  FBX & glTF add-ons inside the blender sandbox profile, for the ModelBlender & Preview pipelines, & by
                                                  nothing else of these pipelines'. Its version is asked of Blender's own Python, so the NumPy found is the
                                                  one Blender loads, & one Blender cannot import is absent. It parses the arrays an fbx or a glTF holds, &
                                                  from HRConvert2 v4.4.9 those of an fbx, a gltf or a glb the Model pipeline failed on, which Blender reads
                                                  second. A fresh audit is due if anything else in Blender's Python imports it here, or when the manifest's
                                                  floor, its version command or the distribution's release changes.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. Blender's FBX & glTF add-ons import it as they load, & hand it what an upload holds: a
                                                  glTF's accessors, read with frombuffer as the types the format allows, & an fbx's arrays, after zlib has
                                                  inflated them. This NumPy is the system's, & nothing here used it before v4.4.8. As the second reader
                                                  Blender hands it the arrays of a file the Model pipeline failed on, as it hands it any other's.
    1b Recent CVEs, issues or exploits            None published against NumPy since 2022, & each before it is fixed in releases older than 1.26, as read on
                                                  12/21/2026. OSS-Fuzz carries a project for it.
    1c Development activity & breakage risk       Upstream is active, at 2.5 on PyPI, & 1.26.4, of February 2024, was 1.26's last release. Ubuntu keeps
                                                  24.04's 1.26.4 in main, with Canonical's security support, so the package manager keeps it fixed, & its
                                                  version does not move within 24.04.
    1d What it needs to function                  Blender's Python 3.12, & nothing else. No network & no display.
    1e Can it be sandboxed or isolated            Yes. It runs only inside Blender's process, under the blender profile, with no network & its memory held as
                                                  Blender's is. Its version command starts Blender outside the sandbox, from its factory settings, & reads
                                                  nothing an upload holds.
    1f Security options & hardened configuration  None of its own. Its exposure is what the FBX & glTF add-ons hand it.
    1g Could another dependency do this better    No. Blender's FBX & glTF add-ons require it.
    1h Origin & supply chain risk                 Low. It comes from the distribution's signed archive, in main, & is updated with the host.
    1i Dependency traps for existing installs     The blender package does not require it, so a host can hold Blender without it. Then the pipelines refuse
                                                  every pair that reads or writes an fbx, a glb or a gltf, with 9102 or 9208, before Blender runs, & --setup
                                                  --check-depends reports it absent, with the reason Blender's Python gave, such as No module named 'numpy'.
                                                  --setup --update-depends passes it by where it is not installed. Its version is read as major & minor alone.
    2a System package versus a source build       The system package, because Blender's Python is the system's.
    2b Build flags, libraries & features          As the distribution builds it.
    2c Minimum version & version edge cases       The manifest says 1.24, read as major & minor from Blender's own Python. 24.04 carries 1.26.4.
    2d Licensing implications of the build        BSD-3-Clause, compatible with GPLv3.
    3a Distribution method                        The distribution's package, & never bundled.
    3b Download source used                       The host's package archive, main on Ubuntu.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Scenes" installs python3-numpy with the package
                                                  manager where Blender's Python cannot import it, after Blender, which it requires, & believes the install
                                                  only once Blender's Python imports it.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The version command asks Blender's Python, with --python-exit-code 1, to import it & print its version.
                                                  Where the import fails it prints Python's reason & exits 1, so a missing NumPy reads absent, & a present one
                                                  reads its version.
    3f Build script provided                      No, & none is needed.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/19/2026 | 01/01/2028 | `491d0a24569413f1` | RETIRED 12/22/2026, replaced by approval 2 |
| 2 | 12/21/2026 | 01/01/2028 | `a6ddd93cc9445794` | CURRENT |
