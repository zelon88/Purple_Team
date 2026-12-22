# DR-pip-3.14

**ID:** DR-pip-3.14
**Dependency:** pip 3.14
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Installs NumPy & PyMeshLab into Python 3.14.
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
    Minimum version                               21.0
    License                                       MIT
    Source                                        https://pip.pypa.io
    Maximum version                               -
    Build                                         ea5ccd4d1ba1a554
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the newest pip PyPI serves when the application installs it, 26.2 or later, & used only to
                                                  install NumPy & PyMeshLab into Python 3.14 during setup. PyMeshLab is installed with --require-hashes &
                                                  --no-deps, & NumPy is not.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It installs two packages during setup & runs at no other time.
    1b Recent CVEs, issues or exploits            CVE-2026-6357, fixed in 26.1, & CVE-2026-13346, fixed in 26.2, are fixed in what an install takes today. The
                                                  pip that ensurepip brings is upgraded before it installs anything.
    1c Development activity & breakage risk       Active, with a release every few months.
    1d What it needs to function                  Python 3.14 & a route to PyPI, during setup alone.
    1e Can it be sandboxed or isolated            No. It runs during setup, as root & outside any sandbox, which is why what it installs is pinned where it
                                                  can be.
    1f Security options & hardened configuration  PyMeshLab is installed --isolated, --require-hashes, --no-deps & --force-reinstall. NumPy is installed by
                                                  name, unpinned.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 PyPI, through pip's own upgrade over TLS.
    1i Dependency traps for existing installs     pip runs as root during setup, so a package it builds from source runs that package's build code as root, &
                                                  on arm that includes NumPy.
    2a System package versus a source build       PyPI's, upgraded from the copy ensurepip brings.
    2b Build flags, libraries & features          None.
    2c Minimum version & version edge cases       The manifest's floor is 21.0, & 26.2 or later under this approval.
    2d Licensing implications of the build        MIT.
    3a Distribution method                        ensurepip, then pip's own upgrade from PyPI.
    3b Download source used                       pypi.org.
    3c How an installer obtains this version      python3.14 -m ensurepip --upgrade, then python3.14 -m pip install --upgrade pip, which --setup
                                                  --install-depends runs.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           PyPA's own release.
    3f Build script provided                      No.
```

## Approval 2

**Use:** Installs itself, NumPy & trimesh into Python 3.14.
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
    Minimum version                               21.0
    License                                       MIT
    Source                                        https://pip.pypa.io
    Maximum version                               -
    Build                                         ea5ccd4d1ba1a554
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/11/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as the newest pip PyPI serves when the application installs it, 26.3.1 on 12/11/2026, & 26.2 or
                                                  later, & used only to install itself, NumPy & trimesh into Python 3.14 during setup, from v4.4.6. trimesh is
                                                  installed with --isolated, --require-hashes, --no-deps & --force-reinstall, & NumPy & pip itself by name,
                                                  without --isolated. A fresh audit is due when it installs anything else.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It installs three packages during setup & runs at no other time, & nothing it handles was chosen by an
                                                  upload.
    1b Recent CVEs, issues or exploits            None open in what an install takes today. The newest, CVE-2026-13346, was fixed in 26.2, CVE-2026-8643 in
                                                  26.1.2, CVE-2026-6357 & CVE-2026-3219 in 26.1, & CVE-2026-1703 in 26.0. The pip that ensurepip brings is
                                                  upgraded before it installs anything.
    1c Development activity & breakage risk       Active: 26.2 on 07/29/2026, 26.3 on 11/02/2026 & 26.3.1 on 12/10/2026.
    1d What it needs to function                  Python 3.14 & a route to PyPI, during setup alone.
    1e Can it be sandboxed or isolated            No. It runs during setup, as root & outside any sandbox, from a folder private to root with HOME pointed at
                                                  it, which is why what it installs is pinned where it can be.
    1f Security options & hardened configuration  trimesh is installed --isolated, --require-hashes, --no-deps & --force-reinstall, so pip refuses any other
                                                  file & fetches nothing else. NumPy & pip itself are installed by name, unpinned & without --isolated.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 PyPI, through pip's own upgrade over TLS. The host's /etc/pip.conf applies to every install, & PIP_ variables
                                                  to all but trimesh's, which comes by its address & pinned hash whatever either says.
    1i Dependency traps for existing installs     pip runs as root during setup, so a package it builds from source runs that package's build code as root, & on
                                                  32 bit arm that includes NumPy. Its upgrade writes pip & pip3 into /usr/local/bin, which come before any of
                                                  the system's in root's usual path.
    2a System package versus a source build       PyPI's, upgraded from the copy ensurepip brings.
    2b Build flags, libraries & features          None.
    2c Minimum version & version edge cases       The manifest's floor is 21.0, & 26.2 or later under this approval.
    2d Licensing implications of the build        MIT.
    3a Distribution method                        ensurepip, then pip's own upgrade from PyPI.
    3b Download source used                       pypi.org.
    3c How an installer obtains this version      python3.14 -m ensurepip --upgrade, then python3.14 -m pip install --upgrade pip at the newest version pip
                                                  index versions lists, which --setup --install-depends runs.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           PyPA's own release.
    3f Build script provided                      No.
```

## Approval 4

**Use:** Installs itself, NumPy & trimesh into Python 3.14, each from a pinned file.
**Approved:** 12/22/2026, by the Owner: [#98](https://github.com/zelon88/Purple_Team/pull/98), for [WO-0012](../../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) item 5
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.1.7's candidate 7, tree `761f859780bb`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               26.3.1
    License                                       MIT
    Source                                        https://pip.pypa.io
    Maximum version                               26.4
    Build                                         4e9f1d566bbb06f1
    Build files                                   -
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as pip 26.3.1 alone, the one wheel PyPI serves for every machine, installed by its address & pinned
                                                  SHA-256, 5a08f47025d7d2502ca1434017098ba9ad26ab253cbfde8065aa4accc0d22afb. Used only during setup, to
                                                  install itself, NumPy & trimesh into Python 3.14, each by its address & pinned SHA-256, with --isolated,
                                                  --require-hashes & --no-deps. On 32 bit arm, where NumPy has no wheel, it first installs the four NumPy is
                                                  built with, packaging, pyproject-metadata, meson-python & Cython, the same way, then builds NumPy from its
                                                  pinned source with --no-build-isolation. A fresh audit is due when a pin moves, or when it installs anything
                                                  else.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. It installs three packages during setup, & on 32 bit arm the four NumPy is built with, & runs at no
                                                  other time. Nothing it handles was chosen by an upload.
    1b Recent CVEs, issues or exploits            None open. PyPI's own record lists no advisory against 26.3.1 on 12/22/2026. The newest before it is
                                                  CVE-2026-133949: every pip before 26.2.2 trusts a root with compromised keys beneath it, & pip reads its own
                                                  bundle whatever the host trusts. 26.3.1's bundle, read here, has only the eMudhra root that was not
                                                  affected. The pip that installs it is the one ensurepip brings, 26.3 in Python 3.14.11, & the pinned hash
                                                  holds whichever pip that is.
    1c Development activity & breakage risk       Active: 26.2 on 07/29/2026, 26.3 on 11/02/2026 & 26.3.1 on 12/10/2026, the newest.
    1d What it needs to function                  Python 3.14 & a route to files.pythonhosted.org, during setup alone. It also asks pypi.org whether a newer
                                                  pip is out, & only prints the answer.
    1e Can it be sandboxed or isolated            No. It runs during setup, as root & outside any sandbox, from a folder private to root with HOME pointed at
                                                  it, which is why what it installs is pinned. On 32 bit arm NumPy's build runs the same way.
    1f Security options & hardened configuration  Every install is --isolated, --require-hashes & --no-deps, so pip refuses any other file, reads no setting
                                                  of the host's & installs nothing else. A wheel is --force-reinstall as well, but for the four that 32 bit
                                                  arm builds NumPy with, so one of those already there at its pinned version is kept.
    1g Could another dependency do this better    No.
    1h Origin & supply chain risk                 PyPI's file host, by address & pinned hash. PyPI holds a publish attestation for this wheel from pypa/pip's
                                                  release workflow.
    1i Dependency traps for existing installs     It writes pip & pip3 into /usr/local/bin, which come before any of the system's in root's usual path. On 32
                                                  bit arm NumPy's build code, & the four NumPy is built with, run as root during setup.
    2a System package versus a source build       PyPI's wheel, over the copy ensurepip brings.
    2b Build flags, libraries & features          None.
    2c Minimum version & version edge cases       26.3.1, the pin. The manifest refuses anything older, & 26.4.
    2d Licensing implications of the build        MIT.
    3a Distribution method                        ensurepip, then the pinned wheel from PyPI.
    3b Download source used                       files.pythonhosted.org, PyPI's file host, at the address the manifest pins.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs python3.14 -m ensurepip --upgrade,
                                                  then python3.14 -m pip install with the pinned address.
    3d Inspection of any bundled binary or code   Nothing is bundled. The pinned wheel was read: 513 files, none compiled & no .pth file, each matching its
                                                  RECORD hash.
    3e Sanity check of the build system           PyPA's own release workflow. pip refuses a file whose SHA-256 differs from the pin.
    3f Build script provided                      No. The manifest's BuildCommand installs the pinned wheel.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `139537dad7e47fcc` | CURRENT |
| 2 | 12/11/2026 | 01/01/2028 | `4bf4201c68d79956` | CURRENT |
| 3 | 12/21/2026 | 01/01/2028 | `c929784dfd13f3a1` | RETIRED 12/22/2026, replaced by approval 4 |
| 4 | 12/22/2026 | 01/01/2028 | `3228faf4377681b5` | CURRENT |
