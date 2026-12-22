# DR-Assimp

**ID:** DR-Assimp
**Dependency:** Assimp
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts 3D models, as HRConvert2's own build.
**Approved:** 12/10/2026, by the Owner: WO-0003 batch B, [REL-HRProprietary-v5.1.4](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.4.md)
**Expires:** 01/01/2028
**Facts from:** HRConvert2 v4.4.8, `12e6fa1`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | JUDGED | – | 12/21/2026, on v5.1.7's candidate, tree `41313d3416e3`. It builds the approved build, by HRConvert2's own script & patches, & runs it from HRConvert2's Model pipeline, under a profile that never runs it without a sandbox. The distribution's package, which [NCR-0036](../../RECORDS/NCR/NCR-0036.md) named, is gone. |
| HRConvert2 | Model | AUDITED | – | – |
| HRCloud3 | Model | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        assimp
    Programs                                      -
    Install type                                  apt
    Package                                       assimp-utils
    Minimum version                               6.0.6
    License                                       BSD-3-Clause
    Source                                        https://github.com/assimp/assimp
    Maximum version                               -
    Build                                         009858bbeb7432fa
    Build files                                   0001-glTF-reject-external-URIs-that-leave-the-asset-direc.patch 215ec869e2b82b59
                                                  0002-glTF-free-LazyDict-objects-if-Read-throws-on-a-rejec.patch 65103781fb533ef8
                                                  0003-glTF-validate-the-offsets-packed-into-a-data-URI-out.patch b858c0bf7e52aec2
                                                  0004-glTF2-exporter-map-node-meshes-past-meshes-skipped-f.patch 80356a396c181b12
                                                  0005-glTF2-exporter-export-no-tangents-for-a-mesh-without.patch 725ace00ac0ca483
                                                  0006-glTF2-exporter-leave-out-faces-whose-size-differs-fr.patch 4242c90470882786
                                                  0007-X3D-exporter-stop-the-light-lookup-at-the-number-of-.patch 1ecfc85c4371e42f
                                                  0008-assimp_cmd-print-the-patch-level-in-the-version.patch 8e0d8d3a63a11a2b
                                                  0009-glTF2-importer-bound-a-skin-by-its-own-matrices-the-.patch 720afc8ee729adc1
                                                  0010-glTF2-exporter-leave-out-a-bone-or-a-weight-the-mesh.patch f3ea91a5a245e9cd
                                                  build-assimp.sh 11308592773451a4
    Sandbox profile                               assimp 076c14cc064ae044
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   12/10/2026
    Expires on                                    01/01/2028
    Audited by                                    Claude Opus 5.5 for Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Approved as HRConvert2's own build alone, 6.0.6, built by Documentation/Build/build-assimp.sh as that script
                                                  pins it, & run under the assimp sandbox profile. The distribution's package is not approved, so a tree whose
                                                  manifest still declares it, as canon's copy does until it takes HRConvert2's Model work, runs outside this
                                                  approval. A fresh audit is due when the build's pin, importers or patches change.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        Yes, as HRConvert2 builds it: a library of importers & exporters, of which the build carries only what its
                                                  pipeline uses.
    1b Recent CVEs, issues or exploits            Several advisories were published against Assimp's importers in 2026. The build carries three importers, &
                                                  the pipeline runs it under the assimp profile.
    1c Development activity & breakage risk       Active upstream. The build is pinned, & moves only by a change to its script.
    1d What it needs to function                  Nothing but the file it reads & a folder to write in. No network & no display.
    1e Can it be sandboxed or isolated            Yes, & it is never run without one: the assimp profile sets RequireSandbox & AddressSpaceLimit, so each
                                                  process is held to the Model type's memory. bisect.sh has not been run on it.
    1f Security options & hardened configuration  The hardening is the build's, which leaves out every importer the pipeline does not use, & the pipeline
                                                  refuses a build that reads more.
    1g Could another dependency do this better    Not alone. No other command line tool reads FBX & glTF 2.0 & writes as many formats.
    1h Origin & supply chain risk                 github.com/assimp/assimp, fetched by its full commit hash & checked against it before anything is built.
    1i Dependency traps for existing installs     An install from before HRConvert2 v4.3.2 used the distribution's package, which is never run again. The
                                                  Model pipeline is not offered until the own build exists, which needs a compiler, CMake & a route to GitHub.
    2a System package versus a source build       A source build, always. A distribution's package builds every importer, which is what the build exists to
                                                  leave out.
    2b Build flags, libraries & features          Those build-assimp.sh sets, with the importers it names on & the rest off.
    2c Minimum version & version edge cases       6.0.6, the manifest's floor & the build's pin.
    2d Licensing implications of the build        BSD-3-Clause, compatible with GPLv3.
    3a Distribution method                        Built from source on each host, & never bundled.
    3b Download source used                       github.com/assimp/assimp, by commit.
    3c How an installer obtains this version      The application's --setup --install-depends --subsystem="3D Models" runs build-assimp.sh.
    3d Inspection of any bundled binary or code   Nothing is bundled.
    3e Sanity check of the build system           The script refuses a commit other than the one it pins, & checks what it built before it installs it.
    3f Build script provided                      Yes. Documentation/Build/build-assimp.sh.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 12/10/2026 | 01/01/2028 | `32be864fc79bcbf6` | CURRENT |
