# DR-PyMeshLab

**ID:** DR-PyMeshLab
**Dependency:** PyMeshLab
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts 3D models, as HRConvert2's own build. It lapses by the Owner's decision, [WO-0007](../../WORK_ORDERS/WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md).
**Approved:** 12/10/2026, by the Owner: WO-0003 batch B, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2027
**Facts from:** HRConvert2 v4.4.5, `dbf0116`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | OUTSIDE | – | Its kit installs PyPI's by name, which the approval's own condition refuses. [NCR-0036](../../RECORDS/NCR/NCR-0036.md) |
| HRCloud3 | Model | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               1
    License                                       GPL-3.0
    Source                                        https://github.com/zelon88/PyMeshLab
    Maximum version                               -
    Build                                         89110fec4291ee8b
    Build files                                   -
    Sandbox profile                               pymeshlab 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2027
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own build, installed from the release of its fork at github.com/zelon88/PyMeshLab,
                                                  pinned by SHA-256, & run under the pymeshlab sandbox profile. Any other PyMeshLab is refused, & a tree whose
                                                  manifest still declares a bundled one, as canon's copy does until it takes HRConvert2's Model work, runs
                                                  outside this approval. Approved through 01/01/2027 only. It is not renewed past that date.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, as HRConvert2 builds it: MeshLab's readers & writers as a Python library, from HRConvert2's fork.
    1b Recent CVEs, issues or exploits            MeshLab's readers have a history of published flaws. HRConvert2 runs its own build alone, & runs it under
                                                  the pymeshlab profile.
    1c Development activity & breakage risk       Upstream is active. The fork's release is pinned by hash, & moves only by a change to the manifest.
    1d What it needs to function                  Python 3.14, NumPy, libGL & libOpenGL, the file it reads & a folder to write in. No network & no display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the pymeshlab profile sets RequireSandbox & AddressSpaceLimit, & runs it
                                                  as no root. bisect.sh has not been run on it.
    1f Security options & hardened configuration  The hardening is the build's & the pipeline's, which judges every model before PyMeshLab opens it.
    1g Could another dependency do this better    For stl, ply, off, 3ds & dae, nothing smaller reads as many, & Assimp's build reads the rest.
    1h Origin & supply chain risk                 github.com/zelon88/PyMeshLab, HRConvert2's fork, installed as the wheel its release publishes for the
                                                  machine & checked against the SHA-256 the manifest pins.
    1i Dependency traps for existing installs     Any other PyMeshLab, PyPI's included, is refused, & so is meshlabserver. A host without the build converts
                                                  only what Assimp reads & writes.
    2a System package versus a source build       HRConvert2's own build, from its fork's release.
    2b Build flags, libraries & features          Those of the fork's release.
    2c Minimum version & version edge cases       The build HRCONVERT2_BUILD.txt names, as the manifest requires.
    2d Licensing implications of the build        GPL-3.0.
    3a Distribution method                        A wheel for each machine, from the fork's release, & never bundled.
    3b Download source used                       The releases of github.com/zelon88/PyMeshLab.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models", with pip, --require-hashes.
    3d Inspection of any bundled binary or code   Nothing is bundled. The wheel is checked against its pinned SHA-256 before it is installed.
    3e Sanity check of the build system           The wheels are built from the fork, outside this repository, & each is checked here by its hash.
    3f Build script provided                      No. The wheel is installed, not built.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2027 | `e8ec1d03d7d865c4` | CURRENT |
