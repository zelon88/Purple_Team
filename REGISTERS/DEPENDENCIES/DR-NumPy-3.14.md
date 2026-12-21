# DR-NumPy-3.14

**ID:** DR-NumPy-3.14
**Dependency:** NumPy 3.14
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Holds PyMeshLab's arrays.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch B, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.5, `dbf0116`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | OUTSIDE | – | Its kit has no `pymeshlab` sandbox profile. It runs PyMeshLab under `meshlab`. [NCR-0036](../../RECORDS/NCR/NCR-0036.md) |
| HRCloud3 | Model | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               -
    License                                       BSD-3-Clause
    Source                                        https://numpy.org
    Maximum version                               -
    Build                                         4ec851f3d902a534
    Build files                                   -
    Sandbox profile                               pymeshlab 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the newest release PyPI serves for Python 3.14 when the application installs it, 2.5.4 on
                                                  12/10/2026, imported by PyMeshLab inside the pymeshlab sandbox profile & by nothing else. It is fetched by
                                                  name with no pinned hash, so its integrity rests on PyPI & TLS, & pinning it by hash, as PyMeshLab is, is
                                                  proposed. A fresh audit is due if anything but PyMeshLab imports it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A numerical library that reads nothing from an upload itself. PyMeshLab hands it arrays.
    1b Recent CVEs, issues or exploits            None published against NumPy itself in 2026 that this audit found. The CVEs on record are from 2021 &
                                                  earlier.
    1c Development activity & breakage risk       Active: 2.5.0 in June 2026, then patch releases to 2.5.4 in October. 2.5 dropped Python 3.11.
    1d What it needs to function                  Python 3.14 & pip. On arm, pip may build it from source, which takes a long time on a small board.
    1e Can it be sandboxed or isolated            Yes. It runs only inside PyMeshLab's interpreter, under the pymeshlab profile. bisect.sh has not been run on
                                                  it.
    1f Security options & hardened configuration  None of its own. Its exposure is what PyMeshLab passes it.
    1g Could another dependency do this better    No. PyMeshLab requires it.
    1h Origin & supply chain risk                 PyPI, fetched by pip over TLS, by name & unpinned. pip checks no signature on its wheels.
    1i Dependency traps for existing installs     Each install takes whatever PyPI serves that day, so two installs can differ. On arm, a source build runs
                                                  NumPy's build code as root during setup.
    2a System package versus a source build       PyPI's wheel. A source build gains nothing here.
    2b Build flags, libraries & features          PyPI's wheel, or on arm a source build with pip's defaults.
    2c Minimum version & version edge cases       The manifest names no floor. Whatever PyPI serves for Python 3.14, 2.5.4 on 12/10/2026.
    2d Licensing implications of the build        BSD-3-Clause, compatible with GPLv3.
    3a Distribution method                        pip, from PyPI, into the application's Python 3.14.
    3b Download source used                       pypi.org.
    3c How an installer obtains this version      python3.14 -m pip install --upgrade numpy, which --setup --install-depends runs.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           NumPy's own release builds the wheels PyPI serves.
    3f Build script provided                      No.
```

## Approval 2

**Use:** Holds trimesh's arrays.
**Approved:** 12/11/2026, by the Owner: E2 of HRConvert2 v4.4.6, [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRConvert2 | Model | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               -
    License                                       BSD-3-Clause
    Source                                        https://numpy.org
    Maximum version                               -
    Build                                         4ec851f3d902a534
    Build files                                   -
    Sandbox profile                               trimesh 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/11/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the newest release PyPI serves for Python 3.14 when the application installs it, 2.5.5 on
                                                  12/11/2026, imported by trimesh inside the trimesh sandbox profile & by nothing else, from v4.4.6. trimesh
                                                  hands it what an upload holds, so its own parsers read upload text now. It is fetched by name with no pinned
                                                  hash & without --isolated, so its integrity rests on PyPI, TLS & the host's pip configuration, & pinning it by
                                                  hash, as trimesh is, is proposed. A fresh audit is due if anything but trimesh imports it, or when PyPI serves
                                                  a NumPy 3.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. trimesh hands it what an upload holds: the bytes of a binary stl, ply or glb, read as arrays
                                                  of the types each format allows, & the numbers of an ascii stl, ply or off, which its fromstring & array
                                                  conversions parse in C. Before v4.4.6 it read nothing from an upload, because PyMeshLab parsed the file &
                                                  handed it arrays.
    1b Recent CVEs, issues or exploits            None published since 2022. OSV's entries for NumPy are from 2022 & earlier, & each is fixed in releases years
                                                  older than 2.5. OSS-Fuzz carries a project for it.
    1c Development activity & breakage risk       Active: 2.5.0 on 06/21/2026, then a patch release about every month to 2.5.5 on 11/15/2026. 2.5 needs Python
                                                  3.12 or later. trimesh asks only 1.21 or later, so nothing would stop a NumPy 3 at the next update.
    1d What it needs to function                  Python 3.14 & pip, & the OpenBLAS its wheel bundles. On x86_64 & arm64 PyPI serves a wheel for 3.14, & on 32
                                                  bit arm none, so pip builds it there, which takes a long time on a small board. No network & no display when
                                                  it runs.
    1e Can it be sandboxed or isolated            Yes. It runs only inside trimesh's interpreter, under the trimesh profile, with no network & its memory held.
                                                  Its version command imports it outside the sandbox & reads nothing. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own. Its exposure is what trimesh's readers hand it.
    1g Could another dependency do this better    No. trimesh requires it.
    1h Origin & supply chain risk                 PyPI, fetched by pip over TLS, by name & unpinned, & without --isolated, so the host's pip configuration can
                                                  choose another index. PyPI holds a publish attestation for the 2.5.5 wheel an x86_64 host takes, from
                                                  numpy/numpy-release's wheels workflow, & the install checks no hash.
    1i Dependency traps for existing installs     Each install takes whatever PyPI serves that day, so two installs can differ, & --update-depends moves it
                                                  under the pinned trimesh. On 32 bit arm a source build runs NumPy's build code as root during setup. pip
                                                  writes f2py & numpy-config into /usr/local/bin, which nothing here runs.
    2a System package versus a source build       PyPI's wheel. A source build gains nothing here.
    2b Build flags, libraries & features          PyPI's wheel, with the OpenBLAS it bundles, or on 32 bit arm a source build with pip's defaults.
    2c Minimum version & version edge cases       The manifest names no floor. Whatever PyPI serves for Python 3.14, 2.5.5 on 12/11/2026, & trimesh needs 1.21
                                                  or later.
    2d Licensing implications of the build        BSD-3-Clause, compatible with GPLv3.
    3a Distribution method                        pip, from PyPI, into the application's Python 3.14.
    3b Download source used                       pypi.org.
    3c How an installer obtains this version      python3.14 -m ensurepip --upgrade, then python3.14 -m pip install --upgrade numpy, with --prefer-binary on arm
                                                  & arm64, which --setup --install-depends runs.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           NumPy's own release workflow builds the wheels PyPI serves.
    3f Build script provided                      No.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `f8fd3ee579a08970` | CURRENT |
| 2 | 12/11/2026 | 01/01/2028 | `5dca934398a4a3fe` | CURRENT |
