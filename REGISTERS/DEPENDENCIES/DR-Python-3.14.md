# DR-Python-3.14

**ID:** DR-Python-3.14
**Dependency:** Python 3.14
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Runs PyMeshLab.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch B, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.5, `dbf0116`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRCloud3 | Model | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        python3.14
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               3.14
    License                                       PSF-2.0
    Source                                        https://www.python.org
    Maximum version                               3.15
    Build                                         67683979efcc3c48
    Build files                                   hrconvert2-python-build.sh d9dade9dcf6373b5
    Sandbox profile                               pymeshlab 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as CPython 3.14 built from python.org's source by Documentation/Build/hrconvert2-python-build.sh at
                                                  the newest 3.14 release python.org lists, & used only to run PyMeshLab under the pymeshlab sandbox profile.
                                                  Holds at 3.14.10 or later, the release that blocks the compromised eMudhra CA keys, so an installation built
                                                  earlier is outside it until its dependencies are updated. The source is fetched over TLS & checked against
                                                  nothing, & checking it with Sigstore or a pinned hash is proposed.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, as an interpreter that runs one program, PyMeshLab, & reads no upload itself.
    1b Recent CVEs, issues or exploits            3.14's 2026 releases fixed several, among them CVE-2026-19445 in 3.14.8, rated critical, in ssl's SNI
                                                  callback, & 3.14.10 blocked the compromised eMudhra CA keys. PyMeshLab drives neither path. The newest
                                                  release this audit found is 3.14.10, of 10/25/2026.
    1c Development activity & breakage risk       Active. 3.14 takes bugfix releases until October 2027, then security fixes until October 2030.
    1d What it needs to function                  A compiler & the build dependencies the script installs, then nothing but the files it runs. PyMeshLab runs
                                                  in it with no network.
    1e Can it be sandboxed or isolated            Yes. It runs PyMeshLab under the pymeshlab profile & nothing else, with -I, which ignores the environment &
                                                  the user's site folder. bisect.sh has not been run on it.
    1f Security options & hardened configuration  Built --enable-shared into /usr/local, & run with -I.
    1g Could another dependency do this better    No. PyMeshLab's wheels are built for 3.14.
    1h Origin & supply chain risk                 python.org, over TLS. 3.14 publishes no PGP signatures, & the script checks no Sigstore bundle or hash, so
                                                  the source is trusted on the certificate alone.
    1i Dependency traps for existing installs     Each install builds the newest 3.14 that day, so two installs can differ by patch level, & an old install
                                                  keeps its build until its dependencies are updated.
    2a System package versus a source build       A source build, because PyMeshLab's wheels need 3.14 & neither Ubuntu 24.04 nor Debian 12 carries it.
    2b Build flags, libraries & features          --enable-shared, so a compiled module can link against libpython, & the prefix /usr/local.
    2c Minimum version & version edge cases       3.14 & below 3.15, as the manifest says, & 3.14.10 or later under this approval.
    2d Licensing implications of the build        PSF-2.0, compatible with GPLv3.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       python.org/ftp/python.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs hrconvert2-python-build.sh at the
                                                  version python.org lists.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           CPython's own configure & make. The script does not verify the tarball first.
    3f Build script provided                      Yes. Documentation/Build/hrconvert2-python-build.sh.
```

## Approval 2

**Use:** Runs trimesh, & pip during setup.
**Approved:** 12/11/2026, by the Owner: E2 of HRConvert2 v4.4.6, [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRConvert2 | Model | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        python3.14
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               3.14
    License                                       PSF-2.0
    Source                                        https://www.python.org
    Maximum version                               3.15
    Build                                         67683979efcc3c48
    Build files                                   hrconvert2-python-build.sh d9dade9dcf6373b5
    Sandbox profile                               trimesh 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/11/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as CPython 3.14 built from python.org's source by Documentation/Build/hrconvert2-python-build.sh at
                                                  the newest 3.14 release python.org lists, 3.14.11 on 12/11/2026, & used only to run trimesh under the trimesh
                                                  sandbox profile, with -I, & pip during setup, from v4.4.6. Holds at 3.14.10 or later, the release that blocks
                                                  the compromised eMudhra CA keys, so an installation built earlier is outside it until its dependencies are
                                                  updated. The source is fetched over TLS & checked against nothing, & checking it against the Sigstore bundle
                                                  python.org publishes is proposed. A fresh audit is due if anything but trimesh & pip runs in it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, as an interpreter that runs one fixed program, trimesh's, & pip during setup. Its own json, codecs & re
                                                  read upload content as trimesh's readers ask, where PyMeshLab's C++ readers did before v4.4.6.
    1b Recent CVEs, issues or exploits            3.14.10, of 10/25/2026, blocks the compromised eMudhra CA keys, which guards pip's downloads during setup.
                                                  3.14.11, of 12/08/2026 & the newest, fixes flaws in its libexpat, http.cookies, socket, the archive command
                                                  lines & a bytearray built from an iterator, among others. None is in what trimesh's readers run.
    1c Development activity & breakage risk       Active. 3.14 takes bugfix releases until October 2027, then security fixes until October 2030.
    1d What it needs to function                  A compiler & the build dependencies the script installs, then nothing but the files it runs. trimesh runs in
                                                  it with no network & no display.
    1e Can it be sandboxed or isolated            Yes for trimesh, which it runs under the trimesh profile with -I, which ignores the environment, the user's
                                                  site folder & the folder it stands in. pip runs in it during setup, outside any sandbox, as pip's record says.
                                                  bisect.sh has not been run on it.
    1f Security options & hardened configuration  Built --enable-shared into /usr/local, & run with -I.
    1g Could another dependency do this better    Not without cost. The system's Python is the distribution's, which packages may not be installed into, &
                                                  Debian 12's 3.11 is older than NumPy 2.5 accepts. A build of its own keeps trimesh & NumPy apart from the
                                                  host's packages.
    1h Origin & supply chain risk                 python.org, over TLS, fetched with wget. 3.14 publishes Sigstore bundles & no PGP signatures, & the script
                                                  checks neither a bundle nor a hash, so the source is trusted on the certificate alone.
    1i Dependency traps for existing installs     Each install builds the newest 3.14 that day, so two installs can differ by patch level, & an old install
                                                  keeps its build until its dependencies are updated. An install that ran PyMeshLab keeps it in this Python, &
                                                  nothing runs it.
    2a System package versus a source build       A source build, because neither Ubuntu 24.04 nor Debian 12 carries 3.14, & the system's Python is the
                                                  distribution's own.
    2b Build flags, libraries & features          --enable-shared & the prefix /usr/local, installed by make altinstall, which leaves every unversioned python
                                                  name as it was.
    2c Minimum version & version edge cases       3.14 & below 3.15, as the manifest says, & 3.14.10 or later under this approval.
    2d Licensing implications of the build        PSF-2.0, compatible with GPLv3.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       python.org/ftp/python.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs hrconvert2-python-build.sh at the
                                                  version python.org lists.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           CPython's own configure & make. The script does not verify the tarball first.
    3f Build script provided                      Yes. Documentation/Build/hrconvert2-python-build.sh.
```

## Approval 4

**Use:** Runs trimesh, & pip during setup, built from a pinned source.
**Approved:** 12/22/2026, by the Owner: [#98](https://github.com/zelon88/Purple_Team/pull/98), for [WO-0012](../../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) item 5
**Expires:** 01/01/2028
**Facts from:** HRProprietary v5.1.7's candidate 7, tree `761f859780bb`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | AUDITED | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        python3.14
    Programs                                      -
    Install type                                  source
    Package                                       -
    Minimum version                               3.14.11
    License                                       PSF-2.0
    Source                                        https://www.python.org
    Maximum version                               3.15
    Build                                         3454f26d100a8a31
    Build files                                   hrconvert2-python-build.sh bb2182e3027246c1
    Sandbox profile                               trimesh 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/22/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.6 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as CPython 3.14.11 alone, built from python.org's source by
                                                  Documentation/Build/hrconvert2-python-build.sh, which pins the version & the tarball's SHA-256,
                                                  f5ef0f2eee3292c1f4bc08318f5325fa1fbb050d1f1182ec44f261492281a1c4, & builds nothing else. Used only to run
                                                  trimesh under the trimesh sandbox profile, with -I, & pip during setup, & on 32 bit arm what pip builds
                                                  NumPy with. A newer 3.14 a host already holds, which the manifest's window admits & uses as it is, is
                                                  outside this approval. A fresh audit is due when the pin moves, or if anything else runs in it.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, as an interpreter that runs one fixed program, trimesh's, & pip during setup, with what pip builds. Its
                                                  own json, codecs & re read upload content as trimesh's readers ask.
    1b Recent CVEs, issues or exploits            None open that harms this use. 3.14.11, of 12/08/2026, is the newest release, & carries 3.14.10's block on
                                                  the compromised eMudhra CA keys. On 12/22/2026 the changelog lists three security fixes waiting for the next
                                                  release: CVE-2026-147483 in http.client, CVE-2026-19552 in ssl.get_server_certificate() & one in venv. pip's
                                                  downloads go through http.client, & the hashes the manifest pins hold whatever a server answers. Nothing
                                                  here runs the other two.
    1c Development activity & breakage risk       Active. 3.14 takes a bugfix release about every two months until October 2027, then security fixes until
                                                  October 2030. A pin means a fix reaches a user with the product's next release, & not on the day Python
                                                  ships it.
    1d What it needs to function                  A compiler & the build dependencies the script installs, then nothing but the files it runs. trimesh runs in
                                                  it with no network & no display.
    1e Can it be sandboxed or isolated            Yes for trimesh, which it runs under the trimesh profile with -I, which ignores the environment, the user's
                                                  site folder & the folder it stands in. pip runs in it during setup, outside any sandbox, as pip's record
                                                  says, & so does NumPy's build on 32 bit arm. bisect.sh has not been run on it.
    1f Security options & hardened configuration  Built --enable-shared into /usr/local, & run with -I.
    1g Could another dependency do this better    Not without cost. The system's Python is the distribution's, which packages may not be installed into, &
                                                  Debian 12's 3.11 is older than NumPy 2.5 accepts. A build of its own keeps trimesh & NumPy apart from the
                                                  host's packages.
    1h Origin & supply chain risk                 python.org, over TLS, & held to a SHA-256 pinned in the script, which matches the one the release's page
                                                  gives, read again for this audit. A tarball that differs is refused before anything is unpacked, as was
                                                  seen, & so is any other version. The Sigstore bundle python.org publishes beside it is not checked.
    1i Dependency traps for existing installs     An installed 3.14 older than the pin is reported & built again, & a newer one is used as it is. An install
                                                  that ran PyMeshLab keeps it in this Python, & nothing runs it. On 32 bit arm the four packages NumPy is
                                                  built with stay in it too, as NumPy's record says.
    2a System package versus a source build       A source build, because neither Ubuntu 24.04 nor Debian 12 carries 3.14, & the system's Python is the
                                                  distribution's own.
    2b Build flags, libraries & features          --enable-shared & the prefix /usr/local, installed by make altinstall, which leaves every unversioned python
                                                  name as it was.
    2c Minimum version & version edge cases       3.14.11, the pin. The manifest refuses anything older, & 3.15.
    2d Licensing implications of the build        PSF-2.0, compatible with GPLv3.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       python.org/ftp/python.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs hrconvert2-python-build.sh.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           CPython's own configure & make, once the tarball matches the pin. The script's three commands were run on
                                                  CPython's own v3.14.11 tag, on an emulated 32 bit arm with Ubuntu 24.04, & the Python they made ran pip,
                                                  NumPy & trimesh. The tarball itself was not fetched here.
    3f Build script provided                      Yes. Documentation/Build/hrconvert2-python-build.sh, which pins what it fetches from python.org.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `75a5b420a7f027b9` | CURRENT |
| 2 | 12/11/2026 | 01/01/2028 | `2280667d88a05dfb` | CURRENT |
| 3 | 12/21/2026 | 01/01/2028 | `c4d97779b759bee2` | RETIRED 12/22/2026, replaced by approval 4 |
| 4 | 12/22/2026 | 01/01/2028 | `805f3cd3d64140d3` | CURRENT |
