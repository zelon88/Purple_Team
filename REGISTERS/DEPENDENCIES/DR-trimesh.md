# DR-trimesh

**ID:** DR-trimesh
**Dependency:** trimesh
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Reads & writes stl, ply & off models.
**Approved:** 12/11/2026, by the Owner: E1 of HRConvert2 v4.4.6, [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. Canon runs it for the first time, from the pinned wheel, by HRConvert2's Model pipeline & profile. The Python & the NumPy beneath it are pinned here, where 1i says of NumPy that it is not. |
| HRConvert2 | Model | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        -
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               5.2.4
    License                                       MIT
    Source                                        https://github.com/mikedh/trimesh
    Maximum version                               5.3
    Build                                         5f08a86a0038ab66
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
    Notes or Conditions                           Approved as the 5.2.4 wheel the manifest pins by SHA-256
                                                  7df0c41da5733bc55b701d2ad5a22f2100733c006d6a2a83177c39264d0d1b03, installed with --no-deps into Python 3.14, &
                                                  run only by the Model pipeline's fixed program with python3.14 -I, under the trimesh sandbox profile, which
                                                  never runs it without a sandbox & holds each process to the memory a Model conversion is allowed. Any other
                                                  release, a later 5.2 the manifest's window admits included, is outside this approval. Holds while Python 3.14
                                                  holds none of trimesh's optional packages: with Pillow it would decode the images a glb or a ply names, & with
                                                  DracoPy the Draco geometry a glb carries, & neither is audited. A fresh audit is due when the pin, that
                                                  program, the profile or the formats it is handed change.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes. A pure Python library on NumPy, with no compiled code, that reads the stl, ply & off an upload holds &
                                                  the glb Assimp writes from one, & writes stl, ply, off & glb. Its readers hold what a file claims to what it
                                                  holds, a binary stl's length & a binary ply's size to their headers & an off's faces to its points, & refuse
                                                  what fails. From 5.0 its resolver refuses a name outside the folder the model is in. It runs no program &
                                                  opens no socket for these four formats.
    1b Recent CVEs, issues or exploits            None. On 12/11/2026 OSV, which gathers GitHub's & PyPA's advisories, PyPI & Safety list none against trimesh.
                                                  The repository carries no SECURITY.md. It carries a fuzz harness for every loader, & neither its release
                                                  workflow nor OSS-Fuzz runs it.
    1c Development activity & breakage risk       Very active: 5.0.0 on 08/01/2026, then a release every few weeks to 5.2.4 on 12/10/2026, a hotfix for empty
                                                  meshes, mostly by one maintainer, Michael Dawson-Haggerty. 5.2.1 & 5.2.2 changed its glTF & PLY readers, which
                                                  is why this approval names one wheel. The pipeline calls trimesh.load with force, which trimesh keeps as a
                                                  deprecated wrapper of load_mesh with no plan to remove it. Its release tests load stl, ply, off & glb with
                                                  NumPy alone, as --no-deps leaves it, on Python 3.10 to 3.13 & not on 3.14.
    1d What it needs to function                  Python 3.10 or later & NumPy 1.21 or later, which its wheel names as its one requirement, & nothing else for
                                                  these formats. No display, no network & no program of its own. It reads the file it is handed & writes the one
                                                  it is told to, & reads a buffer a glb names only from the folder the glb is in.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one. The trimesh profile sets RequireSandbox & AddressSpaceLimit, so it runs as
                                                  the Engine's own account with no network, each process held to a Model conversion's memory, 2048 MiB by
                                                  default, & each command to 300 seconds by default. The input's folder is bound read only & holds the input
                                                  alone, so its resolver reaches nothing else. The profile adds nothing to the base sandbox but that ceiling, so
                                                  bisect.sh has nothing to take away, & it has not been run on it.
    1f Security options & hardened configuration  The pipeline's program is one fixed line run with python3.14 -I, so no PYTHON variable, user package or file
                                                  beside it is imported, & each path reaches it as an argument. --no-deps leaves its optional packages out, so a
                                                  text file that is not UTF-8 is refused rather than guessed, no image is decoded & no URL can be fetched, &
                                                  loading from a URL is off by default. Handing trimesh.load skip_materials=True would keep images unread even
                                                  where Pillow is present, & is proposed for the product team.
    1g Could another dependency do this better    For these formats, not more safely. Its readers are Python, where those of the PyMeshLab build it replaced are
                                                  C++, & Assimp's build leaves stl, ply & off out on purpose, so an upload still meets one reader.
    1h Origin & supply chain risk                 PyPI, by the wheel's address & pinned SHA-256, which pip checks before it installs anything. trimesh's own
                                                  release workflow on GitHub publishes it through PyPI's trusted publishing, & PyPI holds a publish attestation
                                                  for this SHA-256 naming mikedh/trimesh & release.yml. A push to main releases, through no protected
                                                  environment.
    1i Dependency traps for existing installs     An install that ran PyMeshLab keeps it in Python 3.14 beside trimesh, & nothing runs it. NumPy is installed by
                                                  name & unpinned, so --update-depends can move it under the pinned trimesh. pip writes a trimesh command into
                                                  /usr/local/bin, which nothing here runs. Until --setup --install-depends --subsystem="3D Models" has run after
                                                  the drop in, the Model pipeline converts only what Assimp reads & writes.
    2a System package versus a source build       PyPI's wheel. No distribution carries trimesh for Python 3.14, & the wheel holds the same files as the tag.
    2b Build flags, libraries & features          None. The wheel is py3-none-any, & --no-deps installs it without the optional packages its easy & recommend
                                                  extras name.
    2c Minimum version & version edge cases       5.2.4, the manifest's floor & the pin, below 5.3, which the manifest refuses. A later 5.2, which the window
                                                  admits & only a hand install could bring, is not covered. It needs Python 3.10 & NumPy 1.21 or later.
    2d Licensing implications of the build        MIT, compatible with GPLv3. HRConvert2 runs it as a separate program & does not redistribute it.
    3a Distribution method                        pip, from PyPI, by the wheel's address, into the application's Python 3.14, & never bundled.
    3b Download source used                       files.pythonhosted.org, PyPI's file host, at the address the manifest pins.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs python3.14 -m pip install --isolated
                                                  --require-hashes --no-deps --force-reinstall with the pinned address.
    3d Inspection of any bundled binary or code   Nothing is bundled. The pinned wheel was read whole: 144 files, 114 of them Python, none compiled & no .pth
                                                  file, each matching its RECORD hash, & its trimesh folder is tag 5.2.4's byte for byte. Its one console script
                                                  is trimesh.
    3e Sanity check of the build system           trimesh's release workflow builds it from the commit tagged 5.2.4, after its tests, & publishes it by trusted
                                                  publishing. pip refuses a file whose SHA-256 differs from the pin, which was seen with the pin changed by one
                                                  digit.
    3f Build script provided                      No. Nothing is built, & the manifest's BuildCommand installs the pinned wheel.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/11/2026 | 01/01/2028 | `3891f3bcc7334927` | CURRENT |
