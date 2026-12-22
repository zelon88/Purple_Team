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

## Approval 4

**Use:** Holds trimesh's arrays, from a pinned wheel, or on 32 bit arm from a pinned source.
**Approved:** 12/22/2026, by the Owner: [#98](https://github.com/zelon88/Purple_Team/pull/98), for [WO-0012](../../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) item 5
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.1.7's candidate 7, tree `761f859780bb`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | AUDITED | – | 12/22/2026, on v5.1.7's candidate 7, tree `761f859780bb`, whose installer does not do yet what 3c says. It runs x86_64's command on every architecture: on arm64 & on 32 bit arm pip refused that wheel & nothing was installed. What is approved is each architecture's own command, & v5.1.7 has to run it before it is final. No product here starts on a 32 bit PHP yet, so 32 bit arm's command was run by itself. |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               2.5.5
    License                                       BSD-3-Clause
    Source                                        https://numpy.org
    Maximum version                               2.6
    Build                                         8955fd5a07a4904b
    Build files                                   -
    Sandbox profile                               trimesh 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as NumPy 2.5.5 alone, on each architecture by the command the manifest gives it. On x86_64 & arm64
                                                  it is the wheel PyPI serves for Python 3.14, by its address & pinned SHA-256:
                                                  c48960d420e90cf305cb1fde0d4e6082cc90512cda87a9acf0b6e04e91cf4abe on x86_64 &
                                                  cc6eb7502facce90349b4097a26821af224aaa0ab36e78304711cdb544352882 on arm64. On 32 bit arm, where PyPI has no
                                                  wheel, pip builds it from PyPI's source, 5cddc243c75114ba845f01b1f87aca1572dbf7b6c2d88636ed3e1d2bccd7f1bf,
                                                  with packaging 26.4, pyproject-metadata 0.12.1, meson-python 0.22.1 & Cython 3.3.2, each by its wheel's
                                                  address & pinned SHA-256, the copy of meson the source carries, & the distribution's own ninja & compilers.
                                                  Imported by trimesh inside the trimesh sandbox profile & by nothing else. trimesh hands it what an upload
                                                  holds, so its own parsers read upload text. A fresh audit is due when a pin moves, when anything else is
                                                  built with it, or if anything but trimesh imports it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, with care. trimesh hands it what an upload holds: the bytes of a binary stl, ply or glb, read as arrays
                                                  of the types each format allows, & the numbers of an ascii stl, ply or off, which its fromstring & array
                                                  conversions parse in C.
    1b Recent CVEs, issues or exploits            None open. PyPI's own record lists no advisory against 2.5.5 on 12/22/2026, nor against the four 32 bit arm
                                                  builds it with or the meson its source carries, & Debian's tracker lists none for ninja. OSV's entries for
                                                  NumPy are from 2022 & earlier, each fixed in releases years older. OSS-Fuzz carries a project for it.
    1c Development activity & breakage risk       Active: a patch release about every month, 2.5.5 on 11/15/2026 the newest, & 2.6.0 at its release candidate.
                                                  The manifest refuses 2.6, so a release no audit has seen is never installed. On 32 bit arm NumPy's own
                                                  checks build it & run its tests on Ubuntu 24.04, but its draft platform policy, NEP 57, names that platform
                                                  nowhere, so a later release may stop building there.
    1d What it needs to function                  Python 3.14, & on x86_64 & arm64 the OpenBLAS its wheel bundles. No network & no display when it runs. The
                                                  build on 32 bit arm needs a C & a C++ compiler, which Python 3.14's own build installs, ninja, & a route to
                                                  files.pythonhosted.org.
    1e Can it be sandboxed or isolated            Yes. It runs only inside trimesh's interpreter, under the trimesh profile, with no network & its memory
                                                  held. Its version command imports it outside the sandbox & reads nothing. On 32 bit arm its build runs as
                                                  root during setup, outside any sandbox, which is why everything it is built from is pinned or is the
                                                  distribution's. bisect.sh has not been run on it.
    1f Security options & hardened configuration  None of its own. Its exposure is what trimesh's readers hand it.
    1g Could another dependency do this better    No. trimesh requires it.
    1h Origin & supply chain risk                 PyPI's file host, by address & pinned hash, with --isolated, so the host's pip configuration cannot choose
                                                  another. PyPI holds a publish attestation for the two wheels & the source, from numpy/numpy-release's wheels
                                                  workflow, & for packaging, pyproject-metadata & meson-python, each from its own project's. It holds none for
                                                  Cython. ninja & the compilers come from the distribution's signed archive.
    1i Dependency traps for existing installs     On 32 bit arm the build runs NumPy's build code & the four packages it is built with as root during setup,
                                                  takes a long time on a small board, & leaves the four in this Python, where neither trimesh nor NumPy
                                                  imports them. pip writes f2py & numpy-config into /usr/local/bin, & there cython, cythonize & cygdb too,
                                                  none of which anything here runs. A host given another architecture's command installs nothing, because pip
                                                  refuses the wheel.
    2a System package versus a source build       PyPI's wheel. A source build gains nothing where there is one, & 32 bit arm has none.
    2b Build flags, libraries & features          PyPI's wheel, with the OpenBLAS it bundles. On 32 bit arm NumPy's own defaults: a release build that finds
                                                  no BLAS & uses the routines it carries, with its NEON code chosen as it starts. It would link a BLAS whose
                                                  development files the host already has.
    2c Minimum version & version edge cases       2.5.5, the pin. The manifest refuses anything older, & 2.6. trimesh needs 1.21 or later.
    2d Licensing implications of the build        BSD-3-Clause, compatible with GPLv3. What 32 bit arm builds it with is Apache-2.0, BSD or MIT, & is no part
                                                  of it.
    3a Distribution method                        pip, from PyPI, by the file's address, into the application's Python 3.14, & never bundled.
    3b Download source used                       files.pythonhosted.org, PyPI's file host, at the addresses the manifest pins, & on 32 bit arm the host's
                                                  package archive for ninja.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs the command the manifest gives the
                                                  host's architecture: python3.14 -m pip install --isolated --require-hashes --no-deps --force-reinstall with
                                                  the pinned address on x86_64 & arm64. On 32 bit arm it installs ninja-build, then the four pinned wheels,
                                                  then the pinned source with --no-build-isolation, so pip builds it with nothing else.
    3d Inspection of any bundled binary or code   Nothing is bundled. Both pinned wheels were read: 924 files each, 20 of them compiled & no .pth file, each
                                                  matching its RECORD hash. So were the four wheels 32 bit arm builds it with: none compiled, no .pth file, &
                                                  each file but their metadata the one in its own project's tag. The source is NumPy's v2.5.5 tag: 8,528 files
                                                  the same, & two written at release, its version & its metadata.
    3e Sanity check of the build system           NumPy's own release workflow builds the wheels PyPI serves. pip refuses a file whose SHA-256 differs from
                                                  the pin, as was seen for each of the five 32 bit arm fetches, & a source that differs is refused before any
                                                  of its code runs. The 32 bit arm command was run on an emulated armv7l with Ubuntu 24.04: it fetched the
                                                  five pinned files & ninja 1.11.1 & asked for nothing else, & trimesh read & wrote stl, ply & off correctly
                                                  with the NumPy it built. It was not run on a board, on armv6l or on Debian.
    3f Build script provided                      No. The manifest's BuildCommand installs the pinned wheel, & on 32 bit arm builds the pinned source.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `f8fd3ee579a08970` | CURRENT |
| 2 | 12/11/2026 | 01/01/2028 | `5dca934398a4a3fe` | CURRENT |
| 3 | 12/21/2026 | 01/01/2028 | `e078ff985bdcd4f5` | RETIRED 12/22/2026, replaced by approval 4 |
| 4 | 12/22/2026 | 01/01/2028 | `ff9d6a80f1d055ff` | CURRENT |
